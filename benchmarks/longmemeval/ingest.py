"""Ingest LongMemEval haystack sessions into memdio StorageManager."""

import hashlib
import json
import os
import shutil
import tempfile
from concurrent.futures import ThreadPoolExecutor

from memdio.core.storage import StorageManager
from memdio.core.preference import (
    dedupe,
    enabled as preference_profile_enabled,
    extract_preferences,
    profile_path,
    save_profile,
)
from benchmarks.longmemeval.extract import v4_bundle_enabled


def format_session(session: list[dict], session_date: str | None = None) -> str:
    """Format a session's turns into a single text block for storage."""
    lines = []
    if session_date:
        lines.append(f"[Date: {session_date}]")
    for turn in session:
        role = turn.get("role", "unknown")
        content = turn.get("content", "")
        lines.append(f"{role}: {content}")
    return "\n".join(lines)


def ingest_question(
    question: dict, base_dir: str | None = None, extractor=None
) -> tuple[StorageManager, str, bool, str | None]:
    """Ingest all haystack sessions for a single question into an isolated StorageManager.

    If ``extractor`` (a callable ``(session_text, date, session_ordinal) -> list[str]``
    of atomic facts) is provided, each session is distilled into discrete fact-memories
    instead of the raw session dump. Extraction runs in parallel across sessions
    (LLM-bound).

    Returns ``(storage_manager, db_path, created_base, sidecar_path)`` so the caller
    can clean up. ``created_base`` is True when we created the temp base dir (caller
    must allow removal); ``sidecar_path`` is the V4 provenance sidecar file on the
    success path, or ``None`` when the bundle is off or there is nothing to provenance.
    """
    # Track whether we *created* the temp base dir (vs. a caller-supplied one)
    # so we only ever remove a directory we own. This is a real ownership flag,
    # not a path-prefix heuristic.
    created_base = base_dir is None
    if base_dir is None:
        base_dir = tempfile.mkdtemp(prefix="memdio_bench_")

    qid = question["question_id"]
    db_dir = os.path.join(base_dir, qid)

    sessions = question.get("haystack_sessions", [])
    dates = question.get("haystack_dates", [])

    storage = None
    try:
        storage = StorageManager(base_path=db_dir)
        if extractor is None:
            collect_profile = preference_profile_enabled()
            profile: list[dict] = []
            for i, session in enumerate(sessions):
                date = dates[i] if i < len(dates) else None
                text = format_session(session, session_date=date)
                if text.strip():
                    storage.store(text, document_date=date)
                    if collect_profile:
                        profile.extend(extract_preferences(text, date=date, source=i))
            if collect_profile:
                save_profile(profile_path(db_dir), dedupe(profile))
            sidecar_path = save_sidecar(storage, sessions, db_dir, dates)
            return storage, db_dir, created_base, sidecar_path

        # Hybrid mode: store the raw session (for detail questions) AND its
        # distilled atomic facts (for aggregation/temporal questions). Extraction
        # runs in parallel.
        def _extract(i_session):
            i, session = i_session
            date = dates[i] if i < len(dates) else None
            text = format_session(session, session_date=date)
            if not text.strip():
                return date, "", []
            return date, text, extractor(text, date, i)

        with ThreadPoolExecutor(max_workers=8) as pool:
            per_session = list(pool.map(_extract, enumerate(sessions)))

        for date, text, facts in per_session:
            if text.strip():
                storage.store(text, tags="session", document_date=date, detect=False)
            for fact in facts:
                content = f"[{date}] {fact}" if date else fact
                storage.store(content, tags="fact", document_date=date, detect=False)

        if preference_profile_enabled():
            profile = []
            for i, (date, text, _facts) in enumerate(per_session):
                if text.strip():
                    profile.extend(extract_preferences(text, date=date, source=i))
            save_profile(profile_path(db_dir), dedupe(profile))

        sidecar_path = save_sidecar(storage, sessions, db_dir, dates)
        return storage, db_dir, created_base, sidecar_path
    except Exception:
        # A partial ingest must not leak an open DB handle or temp directory,
        # especially when an extraction failure aborts a paid benchmark run.
        # except Exception (not BaseException): KeyboardInterrupt/SystemExit from a
        # paid run should propagate; every real storage/extraction failure mode is
        # a subclass of Exception. The cleanup below guarantees no leak on either
        # the qid subdir or the auto-created base dir.
        try:
            if storage is not None:
                storage.close()
        finally:
            cleanup_bench_dirs(db_dir, created_base)
        raise


def cleanup_question_db(db_dir: str):
    """Remove temporary database directory."""
    if os.path.exists(db_dir):
        shutil.rmtree(db_dir, ignore_errors=True)


def cleanup_bench_dirs(db_dir: str, created_base: bool) -> None:
    """Clean a question's isolated temp DB and its auto-created base dir.

    Removes ``db_dir`` (the per-question ``qid`` subdir) and, when
    ``created_base`` is true (we created the ``memdio_bench_*`` parent in
    ``ingest_question``), removes the parent base dir too once it is empty. A
    caller-supplied ``base_dir`` (``created_base`` is False) is never removed.
    This is the single success/failure cleanup entry point for the runner, so
    the empty-temp-root leak (MINOR #3) cannot be reintroduced on one path.
    """
    cleanup_question_db(db_dir)
    if created_base:
        base_dir = os.path.dirname(db_dir)
        try:
            if os.listdir(base_dir):
                return
            os.rmdir(base_dir)
        except OSError:
            pass


def _memory_rows(storage):
    """Yield (id, content, tags) for every current memory in the given StorageManager.

    Queries the SQLite connection directly (``memories`` table). Tag is ``None`` when
    unset. ``id`` and ``content`` are returned so the caller can hash them, but the
    sidecar stores only the hash, never the raw content.
    """
    conn = getattr(storage, "_conn", None)
    if conn is None:
        return []
    rows = conn.execute(
        "SELECT id, content, tags FROM memories WHERE is_current = 1"
    ).fetchall()
    return [(row[0], row[1], row[2]) for row in rows]


def build_sidecar(storage, sessions, dates=None):
    """Build the V4 provenance sidecar for one ingested question.

    Maps each stored memory id -> {tags, source_ordinal, content_hash} where
    ``source_ordinal`` is the index of the source ``haystack_session`` and
    ``content_hash`` is sha256 of the stored content. Raw content is never included,
    so the sidecar carries provenance only. Memory ids without a matching source
    session (e.g. derived fact records) record ``source_ordinal: None``.

    ``dates`` is the parallel list of ``haystack_dates`` (same length as ``sessions``);
    it is required to reproduce the exact stored text hash, so it is threaded from
    ``ingest_question`` rather than looked up from a closure.
    """
    dates = dates or []
    rows = _memory_rows(storage)
    # Map stored content hash -> source ordinal. Sessions are stored as
    # format_session(session, session_date=date), so hash the formatted text with
    # the real date to match the stored content exactly. Fact records may duplicate
    # a session's text, so we index by hash (sha256) to resolve the ordinal.
    session_hashes = []
    for ordinal, session in enumerate(sessions or []):
        if not isinstance(session, list):
            continue
        date = dates[ordinal] if ordinal < len(dates) else None
        text = format_session(session, session_date=date)
        if text.strip():
            session_hashes.append(
                (ordinal, hashlib.sha256(text.encode("utf-8")).hexdigest())
            )
    sidecar = []
    for mem_id, content, tags in rows:
        content_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
        ordinal = None
        for idx, h in session_hashes:
            if h == content_hash:
                ordinal = idx
                break
        sidecar.append({
            "id": mem_id,
            "tags": tags,
            "source_ordinal": ordinal,
            "content_hash": content_hash,
        })
    return sidecar


def save_sidecar(storage, sessions, db_dir, dates=None):
    """Write the V4 provenance sidecar next to the question's DB and return its path.

    Returns ``None`` when the V4 bundle is not active, when the storage has no
    retrievable memories (nothing to provenance), or when writing fails. Writing the
    sidecar is gated on ``MEMDIO_EXTRACT_V4`` (the coordinated bundle toggle) so that
    with every V4 flag unset the control path is byte-identical to a run that never
    had a sidecar — this preserves the gate-off-parity acceptance criterion.
    """
    if not v4_bundle_enabled():
        return None
    sidecar = build_sidecar(storage, sessions, dates)
    if not sidecar:
        return None
    path = os.path.join(db_dir, "_v4_sidecar.json")
    try:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(sidecar, handle, indent=2, sort_keys=True)
    except OSError:
        # A sidecar is diagnostic only; never fail ingestion on a write error.
        return None
    return path

