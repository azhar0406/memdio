"""Ingest LongMemEval haystack sessions into memdio StorageManager."""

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
) -> tuple[StorageManager, str]:
    """Ingest all haystack sessions for a single question into an isolated StorageManager.

    If ``extractor`` (a callable ``(session_text, date) -> list[str]`` of atomic facts)
    is provided, each session is distilled into discrete fact-memories instead of the
    raw session dump. Extraction runs in parallel across sessions (LLM-bound).

    Returns (storage_manager, db_path) so caller can clean up.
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
            return storage, db_dir, created_base

        # Hybrid mode: store the raw session (for detail questions) AND its
        # distilled atomic facts (for aggregation/temporal questions). Extraction
        # runs in parallel.
        def _extract(i_session):
            i, session = i_session
            date = dates[i] if i < len(dates) else None
            text = format_session(session, session_date=date)
            if not text.strip():
                return date, "", []
            return date, text, extractor(text, date)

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

        return storage, db_dir, created_base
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

