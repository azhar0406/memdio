"""Storage manager for memdio memories.

Architecture — everything in one SQLite database:
  - FLAC audio blobs (lossless compressed)
  - FTS5 full-text search (word-level matching)
  - sqlite-vector embeddings (semantic similarity, COSINE distance)
  - Contradiction detection (superseded memories)
  - Dual timestamps (document_date + event_date)
  - Memory relations (extends, updates)
  - Proper indexes on all query paths

No FAISS. No separate index files. One .db file per user.
"""

import io
import functools
import json
import logging
import os
import re
import sqlite3
import sys
import threading
import time
import uuid
from datetime import datetime, timedelta

import numpy as np

from memdio.core.validators import (
    validate_content,
    validate_memory_id,
    validate_query,
    validate_tags,
)

logger = logging.getLogger(__name__)

VECTOR_DIM = 384  # BAAI/bge-small-en-v1.5 output dimension
DEFAULT_EMBED_MODEL = "BAAI/bge-small-en-v1.5"
MODEL_DIMS = {
    "BAAI/bge-small-en-v1.5": 384,
    "BAAI/bge-large-en-v1.5": 1024,
    "mixedbread-ai/mxbai-embed-large-v1": 1024,
}

# Contradiction detection threshold — cosine similarity above this = likely same topic
SIMILARITY_THRESHOLD_CONTRADICTION = 0.85
# Relation detection — similarity in this range = extends
SIMILARITY_THRESHOLD_EXTENDS = 0.50

# Serializes schema initialization across StorageManager instances *within this
# process*. _init_db() runs on every __init__ and, when several instances are
# created concurrently on the same database (e.g. many API worker threads, or
# repeated first-use), independent connections race to switch to WAL and create
# tables. Without serialization SQLite raises "database is locked". This is
# process-local; cross-process schema DDL waits out the writer via the
# connection's busy_timeout, and the WAL-mode conversion itself is retried by
# _switch_to_wal below (the conversion ignores busy_timeout).
_INIT_LOCK = threading.Lock()

# Upper bound (seconds) for waiting out a competing writer during the
# first-run WAL-mode conversion. Matches the 30s busy_timeout the connection
# uses for every other statement.
_WAL_SWITCH_WAIT_S = 30.0
# Rows copied per transaction by the vec_side backfill (s77). Batches keep a
# first-open backfill resumable (a kill just leaves the rest for the next
# open) and let competing writers get a word in between transactions.
_VEC_SIDE_BATCH = 500


def _switch_to_wal(conn):
    """Switch a (possibly brand-new) database to WAL, retrying on lock.

    Converting a not-yet-WAL database needs a momentary exclusive lock, and
    SQLite reports "database is locked" *immediately* for the conversion when
    another connection holds a write transaction — busy_timeout is honoured
    for ordinary reads/writes/DDL but not for the journal-mode switch. Two
    processes creating the same fresh store at once (concurrent first use of
    the CLI) therefore used to fail for the loser with
    sqlite3.OperationalError("database is locked") while the winner was still
    building the schema — milliseconds away from its commit. Retrying for a
    bounded time closes that window; once any process has converted the file
    the PRAGMA is a no-op that cannot fail this way again, so behaviour for
    existing databases is unchanged.
    """
    deadline = time.monotonic() + _WAL_SWITCH_WAIT_S
    delay = 0.01
    while True:
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            return
        except sqlite3.OperationalError as exc:
            if "database is locked" not in str(exc).lower():
                raise
            if time.monotonic() >= deadline:
                raise
            time.sleep(delay)
            delay = min(delay * 2, 0.25)


def _locked(method):
    """Serialize a StorageManager method on a per-instance RLock.

    The API server caches one StorageManager (and therefore one SQLite
    connection) per user and serves many concurrent requests against it.
    This guarantees the shared connection is never used by two threads at
    once, which would otherwise surface as "database is locked". The lock is
    re-entrant so methods that call other public methods (e.g. remember ->
    store) do not deadlock.
    """

    @functools.wraps(method)
    def wrapper(self, *args, **kwargs):
        lock = getattr(self, "_lock", None)
        if lock is None:
            # Preserve support for StorageManager-like test doubles used with
            # unbound methods; real instances always initialize the RLock.
            return method(self, *args, **kwargs)
        with lock:
            try:
                return method(self, *args, **kwargs)
            except BaseException:
                # Never leave a failed write transaction holding SQLite locks.
                conn = self._conn
                if conn is not None and conn.in_transaction:
                    try:
                        conn.rollback()
                    except sqlite3.Error:
                        logger.exception("SQLite rollback failed")
                raise

    return wrapper


def _signal_to_flac_blob(signal: np.ndarray, sample_rate: int) -> bytes:
    """Encode signal as FLAC bytes in memory."""
    import soundfile as sf

    buf = io.BytesIO()
    sf.write(buf, signal, sample_rate, format="FLAC")
    return buf.getvalue()


def _flac_blob_to_signal(blob: bytes) -> tuple[np.ndarray, int]:
    """Decode FLAC bytes back to signal + sample_rate."""
    import soundfile as sf

    return sf.read(io.BytesIO(blob))


def _load_vector_extension(conn):
    """Load sqlite-vector extension if available."""
    try:
        import sqlite_vector
        ext_dir = os.path.join(os.path.dirname(sqlite_vector.__file__), "binaries", "vector")
        conn.enable_load_extension(True)
        conn.load_extension(ext_dir)
        return True
    except Exception as e:
        logger.debug("sqlite-vector not available: %s", e)
        return False


# --- Date extraction patterns ---

_MONTH_NAMES = {
    "january": 1, "february": 2, "march": 3, "april": 4,
    "may": 5, "june": 6, "july": 7, "august": 8,
    "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4,
    "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}

_RE_ABSOLUTE_DATE = re.compile(
    r'(?:(?P<month_name>' + '|'.join(_MONTH_NAMES.keys()) + r')\s+(?P<day>\d{1,2})(?:st|nd|rd|th)?,?\s*(?P<year>\d{4}))'
    r'|(?:(?P<y2>\d{4})[/-](?P<m2>\d{1,2})[/-](?P<d2>\d{1,2}))'
    r'|(?:(?P<m3>\d{1,2})/(?P<d3>\d{1,2})/(?P<y3>\d{4}))',
    re.IGNORECASE,
)

_RE_RELATIVE_DATE = re.compile(
    r'(?P<ref>yesterday|last\s+(?:week|month|year)'
    r'|(?:(?P<num>\d+|two|three|four|five|six|seven|eight|nine|ten)\s+'
    r'(?P<unit>days?|weeks?|months?|years?)\s+ago))',
    re.IGNORECASE,
)

_WORD_NUMS = {
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}


def _extract_event_date(content: str, document_date: str | None = None) -> str | None:
    """Extract the most prominent event date from content.

    Handles absolute dates (March 15, 2025) and relative dates (last month, 2 weeks ago)
    resolved against document_date.

    Returns ISO date string (YYYY-MM-DD) or None.
    """
    # Try absolute dates first
    m = _RE_ABSOLUTE_DATE.search(content)
    if m:
        try:
            if m.group("month_name"):
                month = _MONTH_NAMES[m.group("month_name").lower()]
                day = int(m.group("day"))
                year = int(m.group("year"))
            elif m.group("y2"):
                year, month, day = int(m.group("y2")), int(m.group("m2")), int(m.group("d2"))
            else:
                month, day, year = int(m.group("m3")), int(m.group("d3")), int(m.group("y3"))
            return datetime(year, month, day).strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            pass

    # Try relative dates (need document_date as anchor)
    if not document_date:
        return None

    # Parse document_date — handles "2023/05/30 (Tue) 19:30" and ISO formats
    anchor = None
    for fmt in ("%Y/%m/%d (%a) %H:%M", "%Y/%m/%d", "%Y-%m-%d", "%Y-%m-%dT%H:%M:%S"):
        try:
            anchor = datetime.strptime(document_date.split(" (")[0] if "(" in document_date else document_date.split("T")[0], fmt.split(" (")[0].split("T")[0])
            break
        except ValueError:
            continue
    if not anchor:
        # Try just the date portion
        date_part = document_date.split(" ")[0].split("(")[0].strip()
        for fmt in ("%Y/%m/%d", "%Y-%m-%d"):
            try:
                anchor = datetime.strptime(date_part, fmt)
                break
            except ValueError:
                continue
    if not anchor:
        return None

    m = _RE_RELATIVE_DATE.search(content)
    if m:
        ref = m.group("ref").lower().strip()
        if ref == "yesterday":
            return (anchor - timedelta(days=1)).strftime("%Y-%m-%d")
        elif "last week" in ref:
            return (anchor - timedelta(weeks=1)).strftime("%Y-%m-%d")
        elif "last month" in ref:
            month = anchor.month - 1 or 12
            year = anchor.year if anchor.month > 1 else anchor.year - 1
            return datetime(year, month, min(anchor.day, 28)).strftime("%Y-%m-%d")
        elif "last year" in ref:
            return datetime(anchor.year - 1, anchor.month, min(anchor.day, 28)).strftime("%Y-%m-%d")
        elif m.group("num") and m.group("unit"):
            num_str = m.group("num").lower()
            num = _WORD_NUMS.get(num_str, None)
            if num is None:
                try:
                    num = int(num_str)
                except ValueError:
                    return None
            unit = m.group("unit").lower().rstrip("s")
            if unit == "day":
                return (anchor - timedelta(days=num)).strftime("%Y-%m-%d")
            elif unit == "week":
                return (anchor - timedelta(weeks=num)).strftime("%Y-%m-%d")
            elif unit == "month":
                month = anchor.month - num
                year = anchor.year
                while month < 1:
                    month += 12
                    year -= 1
                return datetime(year, month, min(anchor.day, 28)).strftime("%Y-%m-%d")
            elif unit == "year":
                return datetime(anchor.year - num, anchor.month, min(anchor.day, 28)).strftime("%Y-%m-%d")

    return None


# Printed once (first run only) to stderr just before FastEmbed downloads the
# embedding model. Cold-start measurement (bench-results/cold-start-0.3.0.md,
# v0.3.0): the first semantic-search takes ~3.3 s, dominated by this ~67 MB
# download; warm runs are ~1.6 s. v0.3.1 only announces it — no speed-up code,
# no format change. Size measured in a clean venv (Task R, fastembed 0.10.0):
# 5 files, 67,179,163 bytes downloaded; FastEmbed cache on disk then holds
# 67,181,387 bytes of regular files (18 files + 6 symlinks; du -sb 67,226,806)
# — ~67.2 MB / 64.1 MiB.
_FIRST_RUN_MODEL_NOTICE = "memdio: downloading embedding model (~67 MB), first run only"


def _embed_model_is_cached(model_name: str) -> bool:
    """Best-effort: True when the FastEmbed model is already in the local cache.

    Used only to decide whether to print ``_FIRST_RUN_MODEL_NOTICE``, so any
    introspection problem is treated as "cached" (stay silent). Resolves the
    Hugging Face repo FastEmbed actually downloads from via its own model
    registry (``TextEmbedding.list_supported_models()``; e.g. model
    ``BAAI/bge-small-en-v1.5`` lives under
    ``models--Qdrant--bge-small-en-v1.5-onnx-Q``), then checks that repo's
    folder under FastEmbed's own cache dir (``define_cache_dir(None)``). A
    half-written cache counts as cached here even when fastembed itself still
    re-downloads — a missing notice is always the cheaper error.
    """
    try:
        from fastembed import TextEmbedding
        from fastembed.common.utils import define_cache_dir
        from huggingface_hub.file_download import repo_folder_name

        repo_id = None
        try:
            for entry in TextEmbedding.list_supported_models():
                if str(entry.get("model", "")).lower() == model_name.lower():
                    repo_id = (entry.get("sources") or {}).get("hf")
                    break
        except Exception:  # noqa: BLE001 - registry lookup failure: stay silent
            return True
        if not repo_id:
            # No registry match for the model name: cannot resolve the cache
            # folder, so rather than guessing (which would always report
            # "not cached" and print the download notice on every run), treat
            # it as cached and stay silent.
            return True

        cache_dir = define_cache_dir(None)
        folder = repo_folder_name(repo_id=repo_id, repo_type="model")
        return (cache_dir / folder).is_dir()
    except Exception:  # noqa: BLE001 - notice is best-effort, never break search
        return True


class StorageManager:
    """SQLite + FLAC + FTS5 + sqlite-vector — one DB, zero external files."""

    def __init__(self, base_path=None):
        # Serialize all access to the single shared connection so concurrent
        # API requests against one user's SQLite file never raise
        # "database is locked". Re-entrant (RLock) for chained method calls.
        self._lock = threading.RLock()
        global VECTOR_DIM
        if base_path is None:
            base_path = os.path.expanduser("~/memdio")
        self.base_path = base_path
        self.db_path = os.path.join(base_path, "index.db")
        self._embed_model_name = os.getenv("MEMDIO_EMBED_MODEL", DEFAULT_EMBED_MODEL)
        self._vector_dim = MODEL_DIMS.get(self._embed_model_name, MODEL_DIMS[DEFAULT_EMBED_MODEL])
        VECTOR_DIM = self._vector_dim

        os.makedirs(base_path, exist_ok=True)

        # Hold the process-wide init lock across connection creation, the
        # busy_timeout/WAL setup and schema creation. Concurrent StorageManager
        # instances on the same database (many API worker threads, or repeated
        # first-use) otherwise race to open the file and switch to WAL, and the
        # WAL-mode switch raises "database is locked". Once the first instance
        # switches the file to WAL and it persists, later instances opening the
        # same file inherit WAL without contention.
        with _INIT_LOCK:
            # check_same_thread=False lets uvicorn worker threads reuse this
            # shared connection; the per-instance RLock in _locked serializes its
            # actual use during request handling.
            self._conn = sqlite3.connect(self.db_path, timeout=30, check_same_thread=False)
            # Wait for a competing writer (up to 30s) instead of failing with
            # "database is locked". Set this before WAL initialization.
            self._conn.execute("PRAGMA busy_timeout=30000")
            _switch_to_wal(self._conn)
            self._conn.execute("PRAGMA synchronous=NORMAL")
            self._conn.execute("PRAGMA cache_size=-8000")
            self._conn.execute("PRAGMA mmap_size=67108864")
            self._conn.execute("PRAGMA foreign_keys=ON")

            self._embedder = None
            self._has_vector = _load_vector_extension(self._conn)
            self._has_side = False
            try:
                self._init_db()
                try:
                    self._backfill_vec_side()
                except sqlite3.Error as exc:
                    # A failed first-open backfill must not take the store
                    # down: an incomplete side table simply routes vector
                    # scans back to the main table (results stay correct).
                    logger.warning("vec_side backfill deferred: %s", exc)
                    self._has_side = False
            except BaseException:
                self._conn.close()
                self._conn = None
                raise

    def _init_db(self):
        c = self._conn.cursor()

        c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='memories'")
        table_exists = c.fetchone() is not None

        if table_exists:
            c.execute("PRAGMA table_info(memories)")
            columns = [row[1] for row in c.fetchall()]

            if "flac_blob" not in columns:
                c.execute("ALTER TABLE memories ADD COLUMN flac_blob BLOB")
                logger.info("Migrated: added flac_blob column")

            if "embedding" not in columns and self._has_vector:
                c.execute("ALTER TABLE memories ADD COLUMN embedding BLOB")
                logger.info("Migrated: added embedding column")

            # --- New columns for contradiction detection ---
            if "superseded_by" not in columns:
                c.execute("ALTER TABLE memories ADD COLUMN superseded_by TEXT")
                logger.info("Migrated: added superseded_by column")
            if "is_current" not in columns:
                c.execute("ALTER TABLE memories ADD COLUMN is_current INTEGER DEFAULT 1")
                logger.info("Migrated: added is_current column")

            # --- New columns for dual timestamps ---
            if "document_date" not in columns:
                c.execute("ALTER TABLE memories ADD COLUMN document_date TEXT")
                logger.info("Migrated: added document_date column")
            if "event_date" not in columns:
                c.execute("ALTER TABLE memories ADD COLUMN event_date TEXT")
                logger.info("Migrated: added event_date column")

            if "filename" in columns:
                new_cols = "id, content, tags, encoder_version, flac_blob, created_at"
                c.execute(f"""
                    CREATE TABLE IF NOT EXISTS memories_new (
                        id TEXT PRIMARY KEY,
                        content TEXT NOT NULL,
                        tags TEXT,
                        encoder_version INTEGER DEFAULT 2,
                        flac_blob BLOB,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        {",' embedding BLOB'" if self._has_vector else ""}
                    )
                """.replace("'", ""))
                c.execute(f"""
                    INSERT OR IGNORE INTO memories_new ({new_cols})
                    SELECT {new_cols} FROM memories
                """)
                c.execute("DROP TABLE memories")
                c.execute("ALTER TABLE memories_new RENAME TO memories")
                logger.info("Migrated: rebuilt table, dropped filename column")
        else:
            # IF NOT EXISTS: a fresh database can be initialized by several
            # StorageManager instances at once. Within one process this is
            # now serialized by the module-level _INIT_LOCK held across the
            # whole __init__, but cross-process init on a fresh DB is still
            # possible; a bare CREATE here would raise "table memories already
            # exists". Every other table/index below already uses IF NOT EXISTS,
            # so this one must too.
            c.execute(f"""
                CREATE TABLE IF NOT EXISTS memories (
                    id TEXT PRIMARY KEY,
                    content TEXT NOT NULL,
                    tags TEXT,
                    encoder_version INTEGER DEFAULT 2,
                    flac_blob BLOB,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    superseded_by TEXT,
                    is_current INTEGER DEFAULT 1,
                    document_date TEXT,
                    event_date TEXT
                    {",' embedding BLOB'" if self._has_vector else ""}
                )
            """.replace("'", ""))

        c.execute("CREATE INDEX IF NOT EXISTS idx_memories_created ON memories(created_at DESC)")
        c.execute("CREATE INDEX IF NOT EXISTS idx_memories_tags ON memories(tags)")
        c.execute("CREATE INDEX IF NOT EXISTS idx_memories_current ON memories(is_current)")
        c.execute("CREATE INDEX IF NOT EXISTS idx_memories_event_date ON memories(event_date)")

        # FTS5 for word-level search
        c.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS memories_fts USING fts5(
                id UNINDEXED, content, tags, content=memories, content_rowid=rowid
            )
        """)
        c.execute("INSERT OR IGNORE INTO memories_fts(memories_fts) VALUES('rebuild')")

        # Memory relations table
        c.execute("""
            CREATE TABLE IF NOT EXISTS memory_relations (
                source_id TEXT NOT NULL,
                target_id TEXT NOT NULL,
                relation_type TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (source_id, target_id),
                FOREIGN KEY (source_id) REFERENCES memories(id),
                FOREIGN KEY (target_id) REFERENCES memories(id)
            )
        """)
        c.execute("CREATE INDEX IF NOT EXISTS idx_relations_source ON memory_relations(source_id)")
        c.execute("CREATE INDEX IF NOT EXISTS idx_relations_target ON memory_relations(target_id)")

        # sqlite-vector init
        if self._has_vector:
            try:
                c.execute("PRAGMA table_info(memories)")
                cols = [row[1] for row in c.fetchall()]
                if "embedding" not in cols:
                    c.execute("ALTER TABLE memories ADD COLUMN embedding BLOB")
                self._conn.execute(
                    f"SELECT vector_init('memories', 'embedding', 'dimension={self._vector_dim},type=FLOAT32,distance=COSINE')"
                )
                logger.info("sqlite-vector initialized (dim=%d, COSINE)", self._vector_dim)
            except Exception as e:
                logger.warning("sqlite-vector init failed: %s", e)
                self._has_vector = False

        if self._has_vector:
            # Narrow (rowid, mem_id, embedding) vector side table: purely
            # additive — memories keeps its embedding column unchanged, so
            # older memdio builds and plans/work-storage-format-spec-s53.md
            # keep reading the store unchanged. vector_full_scan only works on
            # a table registered via vector_init on THIS connection, so
            # register vec_side here too (the registry row persists; the call
            # is per connection, exactly like the 'memories' one above). The
            # partial index on the main table keeps the completeness check of
            # _vector_scan_source index-only (no fat-row heap reads).
            #
            # s81 layout v2 (marker vec_side=2, vec_side has never been
            # released so the layout may still change): the side row carries
            # the memory id, so staleness — a side row whose rowid was reused
            # by a different memory, AV s80 finding F1 — is verifiable purely
            # through the memories(id) index without touching the fat rows.
            # A store on the s77 layout (marker 1, the AT layout including
            # the user's real store) or any vec_side without a mem_id column
            # is REBUILT ONCE here: the side table is dropped and backfilled
            # again from the trusted main table — batched, resumable,
            # idempotent, safe for two concurrent opens. Rolling back the
            # feature is unchanged: drop vec_side and the marker row (see
            # docs/history/migration-vec-side-s77.md).
            try:
                side_cols = [row[1] for row in c.execute("PRAGMA table_info(vec_side)")]
                if side_cols and "mem_id" not in side_cols:
                    c.execute("DROP TABLE vec_side")
                    logger.info("vec_side: pre-v2 layout detected, rebuilding once as layout v2")
                    side_cols = []
                c.execute(
                    "CREATE TABLE IF NOT EXISTS vec_side (rowid INTEGER PRIMARY KEY,"
                    " mem_id TEXT NOT NULL, embedding BLOB NOT NULL)"
                )
                c.execute(
                    "CREATE INDEX IF NOT EXISTS idx_memories_has_embedding ON memories((1)) WHERE embedding IS NOT NULL"
                )
                self._conn.execute(
                    f"SELECT vector_init('vec_side', 'embedding', 'dimension={self._vector_dim},type=FLOAT32,distance=COSINE')"
                )
                self._probe_cache = None
                self._probe_changes = -1
                self._probe_data_version = -1
                self._has_side = True
                logger.info("vec_side ready (narrow vector scan source, used once complete)")
            except Exception as e:
                logger.warning("vec_side init failed, vector scans keep using memories: %s", e)
                self._has_side = False

        self._conn.commit()

    def _get_embedder(self):
        """Lazy-load FastEmbed ONNX model — no PyTorch, 284MB RAM."""
        if self._embedder is None:
            try:
                from fastembed import TextEmbedding

                if not _embed_model_is_cached(self._embed_model_name):
                    print(_FIRST_RUN_MODEL_NOTICE, file=sys.stderr, flush=True)
                self._embedder = TextEmbedding(self._embed_model_name)
                logger.info("Loaded embedding model: %s (ONNX)", self._embed_model_name)
            except Exception as e:
                self._has_vector = False
                logger.warning("Embedding model unavailable, disabling semantic features: %s", e)
                raise RuntimeError("embedding model unavailable") from e
        return self._embedder
    def _embed(self, text: str) -> list[float]:
        model = self._get_embedder()
        vec = list(model.embed([text]))[0]
        return vec.tolist()

    def _side_write(self, sql, params=()):
        """Run one vec_side maintenance statement, degrading gracefully.

        A hand-dropped side table (the documented rollback path) must not
        break store()/delete(): when vec_side has disappeared we disable it
        and every vector scan keeps using the main table — results stay
        correct either way.
        """
        if not self._has_side:
            return False
        try:
            self._conn.execute(sql, params)
            return True
        except sqlite3.OperationalError as exc:
            if "vec_side" not in str(exc).lower():
                raise
            logger.warning("vec_side unavailable, falling back to main-table scans: %s", exc)
            self._has_side = False
            return False

    def _vector_scan_source(self):
        """Table vector scans read: vec_side only while verifiably sound.

        Sound (s81) = the side-table row count matches the main count AND
        every side row holds a right-sized vector AND no side row is stale
        (its mem_id no longer names the memory living at that rowid). One
        LEFT JOIN pass over the narrow table plus an index-only main count
        verifies all three in a single statement, and the verdict is then
        MEMOIZED for this handle: scans reuse it for free until this
        connection writes again or ANY other connection commits to the
        database file (the cache is keyed on conn.total_changes AND
        PRAGMA data_version, which SQLite bumps on every commit, so an
        external writer between scans can never leave a stale verdict),
        keeping the steady-state scan at its s77 speed while every fresh handle
        and every post-write check stays just as strict as the live probe.
        An external rowid reuse between checks cannot poison a result:
        _vector_scan's join guard drops any side row whose mem_id no
        longer matches the memory at its rowid, and the next open's
        _backfill_vec_side sweep repairs the table. Missing side rows (a
        store opened mid-backfill, a row written by an older memdio, a
        kill between transactions), orphan side rows and wrong-length
        side vectors (AV finding 2) all fail the same single pass; any
        violation falls back to scanning the main fat table for that
        query, so results stay correct and no row is ever silently
        dropped from a fast scan; the next open's _backfill_vec_side
        re-syncs and the fast path returns. The pass itself is cheap: the
        main count is index-only thanks to idx_memories_has_embedding,
        the join touches nothing but the narrow table and the
        memories(id) UNIQUE index — no fat row is ever decoded.
        """
        if not (self._has_vector and self._has_side):
            return "memories"
        try:
            data_version = self._conn.execute("PRAGMA data_version").fetchone()[0]
            if (
                self._probe_cache is not None
                and self._conn.total_changes == self._probe_changes
                and data_version == self._probe_data_version
            ):
                return self._probe_cache
            row = self._conn.execute(
                "SELECT (SELECT COUNT(*) FROM memories WHERE embedding IS NOT NULL),"
                " COUNT(*),"
                " SUM(CASE WHEN s.embedding IS NULL"
                "            OR LENGTH(s.embedding) <> ?"
                "            OR m.id IS NULL"
                "       THEN 1 ELSE 0 END)"
                " FROM vec_side s"
                " LEFT JOIN memories m"
                "   ON m.rowid = s.rowid AND m.id = s.mem_id",
                (self._vector_dim * 4,),
            ).fetchone()
        except sqlite3.OperationalError as exc:
            logger.info("vec_side unusable for this scan (%s); scanning memories", exc)
            return "memories"
        verdict = "vec_side" if (row[0] == row[1] and (row[2] or 0) == 0) else "memories"
        self._probe_cache = verdict
        self._probe_changes = self._conn.total_changes
        self._probe_data_version = data_version
        return verdict

    def _backfill_vec_side(self, max_batches=None):
        """Idempotent open-time repair, with a one-time layout upgrade (s77, s81).

        Layout v2 carries the memory id next to each side vector, so
        staleness — a side row whose rowid was reused by a different memory
        (AV s80 finding F1) — is checkable through the memories(id) index
        without reading a single fat row.

        Order of the pass (runs at every open):
        1. If the 'vec_side' marker in memdio_meta is not '2' (old marker
           '1' from the AT layout, or no marker at all), empty the side
           table ONCE; it is re-filled from the trusted main table below.
        2. Sweep side rows that are stale or invalid: mem_id no longer names
           the memory living at that rowid (covers reused rowids and rows
           whose main row was deleted externally), or the side vector is
           NULL / wrong-length (AV finding 2). Purely narrow-table +
           memories-index work — the fat embedding column is never scanned.
        3. Copy every main row with an embedding that has no side row yet
           (INSERT OR REPLACE re-copies the swept rowids from the main row).
           Each batch is its own transaction, so the pass is resumable: a
           kill mid-way just leaves the rest for the next open. Concurrent
           first opens are safe: every statement is idempotent DDL/DML,
           competing writers are waited out by the connection's 30 s
           busy_timeout, and the WAL-mode conversion uses the s74 retry loop.
        4. A violation surviving sweep + re-copy can only mean the MAIN
           row's own embedding is wrong, so repair is impossible: turn the
           fast path off for this store with a one-line warning instead of
           silently dropping the row from fast scans.
        5. The marker becomes '2' only after a verified-complete pass. It is
           informational only — _vector_scan_source re-checks live and
           correctness never depends on the marker.
        """
        if not (self._has_vector and self._has_side):
            return
        self._conn.execute("CREATE TABLE IF NOT EXISTS memdio_meta (key TEXT PRIMARY KEY, value TEXT)")
        marker = self._conn.execute(
            "SELECT value FROM memdio_meta WHERE key='vec_side'"
        ).fetchone()
        if marker is None or marker[0] != "2":
            self._conn.execute("DELETE FROM vec_side")  # one-time rebuild of an old/absent layout
            self._conn.commit()
        byte_len = self._vector_dim * 4
        # Stale (mem_id mismatch, incl. reused rowids), orphan and invalid
        # side rows all fail the NOT EXISTS / length checks; the copy loop
        # below re-inserts every swept rowid from the main table.
        self._conn.execute(
            "DELETE FROM vec_side WHERE embedding IS NULL"
            "   OR LENGTH(embedding) <> ?"
            "   OR NOT EXISTS (SELECT 1 FROM memories m"
            "                  WHERE m.id = vec_side.mem_id AND m.rowid = vec_side.rowid)",
            (byte_len,),
        )
        self._conn.commit()
        copied = 0
        batches = 0
        while True:
            cur = self._conn.execute(
                "INSERT OR REPLACE INTO vec_side(rowid, mem_id, embedding)"
                " SELECT m.rowid, m.id, m.embedding FROM memories m"
                " WHERE m.embedding IS NOT NULL"
                "   AND m.rowid NOT IN (SELECT rowid FROM vec_side)"
                " LIMIT ?",
                (_VEC_SIDE_BATCH,),
            )
            self._conn.commit()
            if cur.rowcount > 0:
                copied += cur.rowcount
            batches += 1
            if cur.rowcount <= 0:
                break
            if max_batches is not None and batches >= max_batches:
                logger.info("vec_side backfill paused after %d batch(es), %d row(s) copied", batches, copied)
                return
        violations = self._conn.execute(
            "SELECT COUNT(*) FROM vec_side WHERE LENGTH(embedding) <> ?",
            (byte_len,),
        ).fetchone()[0]
        if violations:
            self._has_side = False
            logger.warning(
                "vec_side: %d side vector(s) match no valid main embedding;"
                " vector fast path off for this store", violations)
            return
        if self._vector_scan_source() == "vec_side":
            self._conn.execute("INSERT OR REPLACE INTO memdio_meta(key, value) VALUES ('vec_side', '2')")
            logger.info("vec_side backfill complete: %d row(s) copied, marker 2 set", copied)
        else:
            logger.info("vec_side backfill pass finished; side table still incomplete (concurrent writer?)")
        self._conn.commit()

    def _vector_scan(self, embedding: list[float], fetch: int, exclude_id: str | None = None) -> list[dict]:
        """One vector_full_scan: top ``fetch`` rows by distance, scan order.

        Reads the narrow vec_side table while _vector_scan_source reports it
        complete (falling back to the memories table otherwise) and joins
        the scan's rowids back to memories, so the result rows are identical
        either way. Self (``exclude_id``) is dropped and cosine distance is
        converted to similarity. Row dicts have the same shape as
        _find_similar results, which is a plain threshold+limit filter over
        this list.
        """
        if not self._has_vector:
            return []

        query_vec = json.dumps(embedding)
        src = self._vector_scan_source()
        # Defense in depth: when the fast path is used, a side row whose
        # mem_id no longer names the memory at its rowid (external rowid
        # reuse between opens) is excluded instead of scoring that memory
        # with someone else's vector; the next open's repair sweep fixes it.
        guard = "AND m.id = (SELECT mem_id FROM vec_side WHERE rowid = v.rowid)" if src == "vec_side" else ""
        rows = self._conn.execute(
            f"""SELECT m.id, m.content, m.created_at, v.distance
                FROM (SELECT rowid, distance FROM vector_full_scan('{src}', 'embedding', ?, ?)) v
                JOIN memories m ON m.rowid = v.rowid {guard}
                WHERE m.is_current = 1
                ORDER BY v.distance""",
            (query_vec, fetch),  # fetch extra to account for filtering
        ).fetchall()

        out = []
        for r in rows:
            if r[0] == exclude_id:
                continue
            out.append({
                "id": r[0], "content": r[1], "created_at": r[2],
                "similarity": 1.0 - r[3],
            })
        return out

    @staticmethod
    def _band_matches(candidates: list[dict], threshold: float, limit: int) -> list[dict]:
        """First ``limit`` candidates in scan order with similarity >= threshold."""
        results = []
        for mem in candidates:
            if mem["similarity"] >= threshold:
                results.append(mem)
                if len(results) >= limit:
                    break
        return results

    def _find_similar(self, embedding: list[float], threshold: float, limit: int = 5, exclude_id: str | None = None) -> list[dict]:
        """Find memories with cosine similarity above threshold."""
        return self._band_matches(
            self._vector_scan(embedding, fetch=limit + 5, exclude_id=exclude_id),
            threshold, limit,
        )

    def _apply_contradictions(self, new_id: str, new_content: str, similar: list[dict]):
        for mem in similar:
            # High similarity but different content = update/contradiction
            if mem["content"].strip() != new_content.strip():
                self._conn.execute(
                    "UPDATE memories SET is_current = 0, superseded_by = ? WHERE id = ?",
                    (new_id, mem["id"]),
                )
                # Create 'updates' relation
                self._conn.execute(
                    "INSERT OR IGNORE INTO memory_relations (source_id, target_id, relation_type) VALUES (?, ?, 'updates')",
                    (new_id, mem["id"]),
                )
                logger.info("Memory %s supersedes %s", new_id, mem["id"])

    def _apply_extends(self, new_id: str, similar: list[dict]):
        for mem in similar:
            if mem["similarity"] < SIMILARITY_THRESHOLD_CONTRADICTION:
                # Moderate similarity = extends (not contradiction)
                self._conn.execute(
                    "INSERT OR IGNORE INTO memory_relations (source_id, target_id, relation_type) VALUES (?, ?, 'extends')",
                    (new_id, mem["id"]),
                )

    def _detect_contradictions(self, new_id: str, new_embedding: list[float], new_content: str):
        """Mark old memories as superseded if new memory contradicts them."""
        # Skip very short content — too generic to meaningfully contradict
        if len(new_content.strip()) < 50:
            return

        self._apply_contradictions(new_id, new_content, self._find_similar(
            new_embedding, SIMILARITY_THRESHOLD_CONTRADICTION, limit=3, exclude_id=new_id,
        ))

    def _detect_relations(self, new_id: str, new_embedding: list[float]):
        """Detect 'extends' relations with moderately similar memories."""
        self._apply_extends(new_id, self._find_similar(
            new_embedding, SIMILARITY_THRESHOLD_EXTENDS, limit=3, exclude_id=new_id,
        ))

    def _detect_relations_and_contradictions(self, new_id: str, new_embedding: list[float], new_content: str):
        """Both detections off ONE vector scan (s67 proposal #4).

        The two original scans were the same query with the same window (top
        3 + 5 rows, distance-ordered), so filtering this single scan's rows by
        similarity band yields identical candidates and identical writes:
        contradictions = first 3 rows with similarity >= CONTRADICTION,
        extends = first 3 rows with similarity >= EXTENDS (rows >= CONTRADICTION
        are still skipped at write time, exactly as before). Short texts (<50
        chars) skip only the contradiction band, as before.
        """
        candidates = self._vector_scan(
            new_embedding, fetch=3 + 5, exclude_id=new_id,  # same window each _find_similar used
        )
        # Skip very short content — too generic to meaningfully contradict
        if len(new_content.strip()) >= 50:
            self._apply_contradictions(new_id, new_content, self._band_matches(
                candidates, SIMILARITY_THRESHOLD_CONTRADICTION, 3,
            ))
        self._apply_extends(new_id, self._band_matches(
            candidates, SIMILARITY_THRESHOLD_EXTENDS, 3,
        ))

    @_locked
    def close(self):
        if self._conn:
            self._conn.close()
            self._conn = None

    @_locked
    def store(self, content, tags=None, encoder_version=3, document_date=None, event_date=None, detect=True):
        """Store content as FLAC audio blob + embedding + relations.

        Encoder v3 (multi-channel OFDM) is the only supported version for new memories.
        v1/v2 are deprecated — existing memories still decode but new stores use v3.
        """
        content = validate_content(content)
        tags = validate_tags(tags)

        if encoder_version != 3:
            logger.warning("Encoder v%d is deprecated, using v3 (multi-channel)", encoder_version)
            encoder_version = 3

        from memdio.core.multichannel import MultiChannelEncoder
        encoder = MultiChannelEncoder()

        signal = encoder.encode(content)
        flac_blob = _signal_to_flac_blob(signal, encoder.sample_rate)
        mem_id = str(uuid.uuid4())

        # Extract event_date from content if not provided
        if event_date is None and document_date:
            event_date = _extract_event_date(content, document_date)

        # Always compute embedding if vector extension available
        embedding = None
        if self._has_vector:
            try:
                embedding = self._embed(content)
            except RuntimeError:
                embedding = None
            if embedding is not None:
                self._conn.execute(
                    "INSERT INTO memories (id, content, tags, encoder_version, flac_blob, embedding, document_date, event_date) "
                    "VALUES (?,?,?,?,?,vector_as_f32(?),?,?)",
                    (mem_id, content, tags, encoder_version, flac_blob, json.dumps(embedding), document_date, event_date),
                )
            else:
                self._conn.execute(
                    "INSERT INTO memories (id, content, tags, encoder_version, flac_blob, document_date, event_date) "
                    "VALUES (?,?,?,?,?,?,?)",
                    (mem_id, content, tags, encoder_version, flac_blob, document_date, event_date),
                )
        else:
            self._conn.execute(
                "INSERT INTO memories (id, content, tags, encoder_version, flac_blob, document_date, event_date) "
                "VALUES (?,?,?,?,?,?,?)",
                (mem_id, content, tags, encoder_version, flac_blob, document_date, event_date),
            )

        # Sync FTS
        rowid = self._conn.execute("SELECT rowid FROM memories WHERE id=?", (mem_id,)).fetchone()[0]
        # s77: the vec_side row goes into the SAME transaction as the main
        # row (single commit below), so the side table can never observe a
        # half-written memory. The copy reads back the exact bytes just
        # written by vector_as_f32, keeping both tables bit-identical.
        # s81: mem_id travels with the vector so a reused rowid is checkable.
        if embedding is not None:
            self._side_write(
                "INSERT OR REPLACE INTO vec_side(rowid, mem_id, embedding)"
                " SELECT rowid, id, embedding FROM memories WHERE id = ?",
                (mem_id,),
            )
        self._conn.execute(
            "INSERT INTO memories_fts(rowid, id, content, tags) VALUES (?,?,?,?)",
            (rowid, mem_id, content, tags),
        )
        self._conn.commit()

        # Detect contradictions and relations (after commit so the new memory is visible).
        # Skippable for bulk ingestion, where per-store O(n) scans become O(n^2).
        if detect and embedding is not None:
            self._detect_relations_and_contradictions(mem_id, embedding, content)
            self._conn.commit()

        logger.info("Stored memory %s (%d bytes text, %d bytes FLAC)", mem_id, len(content), len(flac_blob))
        return mem_id

    @_locked
    def retrieve(self, mem_id):
        """Retrieve and decode by PRIMARY KEY — O(1)."""
        mem_id = validate_memory_id(mem_id)

        row = self._conn.execute(
            "SELECT flac_blob, encoder_version FROM memories WHERE id=?", (mem_id,),
        ).fetchone()

        if not row:
            raise KeyError(f"Memory {mem_id} not found")

        flac_blob, enc_ver = row[0], row[1] or 2

        if flac_blob is None:
            raise KeyError(f"Memory {mem_id} has no audio data")

        signal, sample_rate = _flac_blob_to_signal(flac_blob)

        if enc_ver == 3:
            from memdio.core.multichannel import MultiChannelEncoder
            encoder = MultiChannelEncoder(sample_rate=sample_rate)
        elif enc_ver == 2:
            from memdio.core.encoder import BinaryEncoder
            encoder = BinaryEncoder(sample_rate=sample_rate)
        else:
            from memdio.core.encoder import SimpleEncoder
            encoder = SimpleEncoder(sample_rate)

        return encoder.decode(signal)

    @_locked
    def search(self, query, include_superseded=False):
        """FTS5 word search — matches any word from the query in content AND tags."""
        query = validate_query(query)
        words = query.strip().split()
        if not words:
            return []
        fts_query = " OR ".join(f'"{w}"' for w in words)

        cols = "m.id, m.content, m.created_at, m.tags, m.event_date, m.document_date"
        if include_superseded:
            sql = f"SELECT {cols} FROM memories_fts f JOIN memories m ON f.id = m.id WHERE memories_fts MATCH ? ORDER BY rank LIMIT 100"
        else:
            sql = f"SELECT {cols} FROM memories_fts f JOIN memories m ON f.id = m.id WHERE memories_fts MATCH ? AND m.is_current = 1 ORDER BY rank LIMIT 100"

        rows = self._conn.execute(sql, (fts_query,)).fetchall()
        return [{"id": r[0], "content": r[1], "created_at": r[2], "tags": r[3],
                 "event_date": r[4], "document_date": r[5]} for r in rows]

    @_locked
    def search_by_tag(self, tag):
        """Search memories by exact tag match. Uses idx_memories_tags index."""
        tag = validate_query(tag).strip().lower()
        rows = self._conn.execute(
            "SELECT id, content, created_at, tags FROM memories WHERE LOWER(tags) LIKE ? AND is_current = 1 ORDER BY created_at DESC LIMIT 100",
            (f"%{tag}%",),
        ).fetchall()
        return [{"id": r[0], "content": r[1], "created_at": r[2], "tags": r[3]} for r in rows]

    @_locked
    def temporal_search(self, start_date: str, end_date: str, top_k: int = 10) -> list[dict]:
        """Search memories by event_date range (YYYY-MM-DD)."""
        rows = self._conn.execute(
            "SELECT id, content, created_at, tags, event_date, document_date "
            "FROM memories WHERE event_date BETWEEN ? AND ? AND is_current = 1 "
            "ORDER BY event_date DESC LIMIT ?",
            (start_date, end_date, top_k),
        ).fetchall()
        return [
            {"id": r[0], "content": r[1], "created_at": r[2], "tags": r[3],
             "event_date": r[4], "document_date": r[5]}
            for r in rows
        ]

    @_locked
    def get_related_memories(self, memory_ids: list[str], max_depth: int = 1) -> list[dict]:
        """Get memories related to the given IDs (one-hop graph expansion)."""
        if not memory_ids:
            return []

        placeholders = ",".join("?" * len(memory_ids))

        # Find related memories in both directions
        rows = self._conn.execute(
            f"""SELECT DISTINCT m.id, m.content, m.created_at, m.tags, r.relation_type
                FROM memory_relations r
                JOIN memories m ON (m.id = r.target_id OR m.id = r.source_id)
                WHERE (r.source_id IN ({placeholders}) OR r.target_id IN ({placeholders}))
                AND m.id NOT IN ({placeholders})
                AND m.is_current = 1""",
            memory_ids * 3,
        ).fetchall()

        return [
            {"id": r[0], "content": r[1], "created_at": r[2], "tags": r[3],
             "relation_type": r[4], "is_related": True}
            for r in rows
        ]

    @_locked
    def list_all(self, limit=100, offset=0):
        """List with pagination — uses idx_memories_created."""
        rows = self._conn.execute(
            "SELECT id, content, created_at FROM memories WHERE is_current = 1 ORDER BY created_at DESC LIMIT ? OFFSET ?",
            (limit, offset),
        ).fetchall()
        return [{"id": r[0], "content": r[1], "created_at": r[2]} for r in rows]

    @_locked
    def delete(self, mem_id):
        """Delete by PRIMARY KEY — O(1)."""
        mem_id = validate_memory_id(mem_id)
        row = self._conn.execute("SELECT rowid FROM memories WHERE id=?", (mem_id,)).fetchone()
        if not row:
            logger.info("Memory %s already deleted or not found", mem_id)
            return False
        # s77: drop the side row in the same transaction, else an orphan
        # would skew the completeness check and silently disable the fast
        # scan path until the next open's sweep.
        self._side_write("DELETE FROM vec_side WHERE rowid = ?", (row[0],))
        self._conn.execute(
            "INSERT INTO memories_fts(memories_fts, rowid, id, content, tags) VALUES('delete', ?, ?, (SELECT content FROM memories WHERE id=?), (SELECT tags FROM memories WHERE id=?))",
            (row[0], mem_id, mem_id, mem_id),
        )
        # Clean up relations
        self._conn.execute("DELETE FROM memory_relations WHERE source_id = ? OR target_id = ?", (mem_id, mem_id))
        self._conn.execute("DELETE FROM memories WHERE id=?", (mem_id,))
        self._conn.commit()
        logger.info("Deleted memory %s", mem_id)
        return True

    @_locked
    def get_info(self, mem_id):
        """Get metadata by PRIMARY KEY — O(1)."""
        mem_id = validate_memory_id(mem_id)
        row = self._conn.execute(
            "SELECT id, LENGTH(content), created_at, tags, encoder_version, LENGTH(flac_blob), "
            "is_current, superseded_by, document_date, event_date FROM memories WHERE id=?",
            (mem_id,),
        ).fetchone()
        if not row:
            raise KeyError(f"Memory {mem_id} not found")

        return {
            "id": row[0],
            "content_length": row[1],
            "created_at": row[2],
            "tags": row[3],
            "encoder_version": row[4] or 2,
            "flac_bytes": row[5] or 0,
            "storage": "flac_blob",
            "is_current": bool(row[6]),
            "superseded_by": row[7],
            "document_date": row[8],
            "event_date": row[9],
        }

    @_locked
    def export_flac(self, mem_id, output_path=None):
        """Export a memory as a FLAC file."""
        mem_id = validate_memory_id(mem_id)
        row = self._conn.execute("SELECT flac_blob FROM memories WHERE id=?", (mem_id,)).fetchone()
        if not row or not row[0]:
            raise KeyError(f"Memory {mem_id} not found")

        if output_path is None:
            os.makedirs(os.path.join(self.base_path, "exports"), exist_ok=True)
            output_path = os.path.join(self.base_path, "exports", f"{mem_id}.flac")

        with open(output_path, "wb") as f:
            f.write(row[0])
        return output_path

    @_locked
    def export_wav(self, mem_id, output_path=None):
        """Export a memory as a WAV file."""
        import soundfile as sf

        mem_id = validate_memory_id(mem_id)
        row = self._conn.execute("SELECT flac_blob FROM memories WHERE id=?", (mem_id,)).fetchone()
        if not row or not row[0]:
            raise KeyError(f"Memory {mem_id} not found")

        signal, sample_rate = _flac_blob_to_signal(row[0])

        if output_path is None:
            os.makedirs(os.path.join(self.base_path, "exports"), exist_ok=True)
            output_path = os.path.join(self.base_path, "exports", f"{mem_id}.wav")

        sf.write(output_path, signal, sample_rate, format="WAV", subtype="FLOAT")
        return output_path

    @_locked
    def semantic_search(self, query: str, top_k: int = 5, include_superseded: bool = False) -> list[dict]:
        """Semantic search using sqlite-vector (no FAISS, no sync bugs)."""
        query = validate_query(query)

        if not self._has_vector:
            raise RuntimeError("sqlite-vector extension not available")

        # Embed query
        try:
            query_vec = json.dumps(self._embed(query))
        except RuntimeError as e:
            raise RuntimeError("sqlite-vector extension not available") from e

        # Backfill/re-embed: rows without embeddings OR stale embeddings from old model
        meta_table = self._conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='memdio_meta'"
        ).fetchone()
        current_model = self._embed_model_name
        needs_reembed = False

        if not meta_table:
            self._conn.execute("CREATE TABLE IF NOT EXISTS memdio_meta (key TEXT PRIMARY KEY, value TEXT)")
            self._conn.execute("INSERT INTO memdio_meta VALUES ('embed_model', ?)", (current_model,))
            self._conn.commit()
            needs_reembed = True
        else:
            row = self._conn.execute("SELECT value FROM memdio_meta WHERE key='embed_model'").fetchone()
            if not row or row[0] != current_model:
                self._conn.execute("INSERT OR REPLACE INTO memdio_meta VALUES ('embed_model', ?)", (current_model,))
                self._conn.commit()
                needs_reembed = True

        if needs_reembed:
            rows_without = self._conn.execute("SELECT id, content FROM memories").fetchall()
        else:
            rows_without = self._conn.execute(
                "SELECT id, content FROM memories WHERE embedding IS NULL"
            ).fetchall()
        if rows_without:
            for row_id, row_content in rows_without:
                vec = self._embed(row_content)
                self._conn.execute(
                    "UPDATE memories SET embedding = vector_as_f32(?) WHERE id = ?",
                    (json.dumps(vec), row_id),
                )
                # s77: a re-embedded row must update the side table too, or
                # the fast path would serve stale vectors from the previous
                # model. Same transaction as the UPDATE above.
                self._side_write(
                    "INSERT OR REPLACE INTO vec_side(rowid, mem_id, embedding)"
                    " SELECT rowid, id, embedding FROM memories WHERE id = ?",
                    (row_id,),
                )
            self._conn.commit()
            logger.info("Backfilled %d embeddings", len(rows_without))

        # Vector similarity search
        current_filter = "" if include_superseded else "AND m.is_current = 1"
        src = self._vector_scan_source()
        # Same defense in depth as _vector_scan: a side row whose mem_id no
        # longer names the memory at its rowid is excluded, never used to
        # score that memory with the previous rowid owner's vector.
        guard = "AND m.id = (SELECT mem_id FROM vec_side WHERE rowid = v.rowid)" if src == "vec_side" else ""
        rows = self._conn.execute(
            f"""SELECT m.id, m.content, m.created_at, v.distance, m.event_date, m.document_date
                FROM (SELECT rowid, distance FROM vector_full_scan('{src}', 'embedding', ?, ?)) v
                JOIN memories m ON m.rowid = v.rowid
                WHERE 1=1 {guard} {current_filter}
                ORDER BY v.distance""",
            (query_vec, top_k + 10),  # fetch extra for filtering
        ).fetchall()

        results = []
        for r in rows:
            results.append({"id": r[0], "content": r[1], "created_at": r[2], "score": 1.0 - r[3],
                            "event_date": r[4], "document_date": r[5]})
            if len(results) >= top_k:
                break

        return results

    @_locked
    def remember(self, content, llm=None, tags=None, document_date=None):
        """Store a memory, plus its extracted atomic facts when an LLM is provided.

        ``llm`` is a ``Callable[[str], str]`` (prompt -> completion). When given,
        the raw content is stored (tags='session') AND distilled into discrete
        fact-memories (tags='fact'), which is what makes counting/temporal recall
        work. Without ``llm`` this is a plain ``store``. Returns the raw memory id.
        """
        from memdio.core.facts import extract_facts

        raw_tags = tags if tags is not None else ("session" if llm else None)
        mem_id = self.store(content, tags=raw_tags, document_date=document_date)
        if llm is not None:
            for fact in extract_facts(llm, content, document_date):
                self.store(fact, tags="fact", document_date=document_date, detect=False)
        return mem_id

    @_locked
    def recall(self, query, top_k=10, route=True):
        """Query-routed hybrid retrieval (the 72.9%-on-LongMemEval strategy).

        Aggregation/temporal queries are answered from discrete facts; detail
        queries use the full raw+fact hybrid. Results are fused across FTS5 +
        semantic search with Reciprocal Rank Fusion. Returns memory dicts.
        """
        from memdio.core.facts import classify_query
        from memdio.core.rerank import reciprocal_rank_fusion

        fact_only = route and classify_query(query) in ("aggregation", "temporal")
        if os.getenv("MEMDIO_RETRIEVAL_V4") == "1":
            from memdio.core.retrieval_v4 import protected_search

            return protected_search(self, query, top_k, fact_only=fact_only)
        fetch = top_k * 3 if fact_only else top_k

        def keep(r):
            return not fact_only or (r.get("tags") or "") == "fact"

        results, fts_ids, sem_ids = {}, [], []
        fts_raised = sem_raised = False

        def _retrieve(fn, label):
            """Run one retrieval leg: log every failure, retry once on lock."""
            nonlocal fts_raised, sem_raised
            try:
                fn()
            except sqlite3.OperationalError as exc:
                if "database is locked" in str(exc):
                    logger.warning(
                        "%s retrieval: database is locked, retrying once", label
                    )
                    try:
                        fn()
                    except Exception:
                        logger.exception("%s retrieval failed on retry", label)
                        if label == "fts":
                            fts_raised = True
                        else:
                            sem_raised = True
                        return
                else:
                    logger.exception("%s retrieval failed", label)
                    if label == "fts":
                        fts_raised = True
                    else:
                        sem_raised = True
                    return
            except Exception:
                logger.exception("%s retrieval failed", label)
                if label == "fts":
                    fts_raised = True
                else:
                    sem_raised = True
                return

        def _fts():
            for r in [x for x in self.search(query) if keep(x)][:fetch]:
                results[r["id"]] = r
                fts_ids.append(r["id"])

        def _sem():
            for r in self.semantic_search(query, top_k=fetch):
                if not keep(r):
                    continue
                sem_ids.append(r["id"])
                results.setdefault(r["id"], r)

        _retrieve(_fts, "fts")
        _retrieve(_sem, "semantic")

        # Never turn a total retrieval failure into a silent empty 200: if both
        # legs raised and nothing was recovered, surface a 500 instead.
        if fts_raised and sem_raised and not results:
            raise RuntimeError(
                "recall(): both FTS and semantic retrieval failed and returned no results"
            )

        # Memories stored without extraction have no fact-tagged records. If
        # the routed search finds no facts, retain useful raw evidence instead
        # of returning an empty result. The retry cannot route a second time.
        if fact_only and not results:
            return self.recall(query, top_k=top_k, route=False)

        fused = [d for d, _ in reciprocal_rank_fusion([fts_ids, sem_ids])]
        final_k = 30 if fact_only else top_k
        return [results[d] for d in fused if d in results][:final_k]

    @_locked
    def stats(self):
        """Aggregate stats — single query."""
        row = self._conn.execute(
            "SELECT COUNT(*), COALESCE(SUM(LENGTH(content)),0), COALESCE(SUM(LENGTH(flac_blob)),0) FROM memories"
        ).fetchone()
        superseded = self._conn.execute("SELECT COUNT(*) FROM memories WHERE is_current = 0").fetchone()[0]
        relations = self._conn.execute("SELECT COUNT(*) FROM memory_relations").fetchone()[0]
        return {
            "total_memories": row[0],
            "total_content_bytes": row[1],
            "total_flac_bytes": row[2],
            "superseded_memories": superseded,
            "total_relations": relations,
        }
