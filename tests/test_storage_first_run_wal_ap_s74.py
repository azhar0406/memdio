# -*- coding: utf-8 -*-
"""First-run WAL-switch race regression tests (task AP / s74).

Root cause of the flaky ``test_concurrent_cli_encodes_fast_exit`` CI failure:
converting a brand-new database to WAL needs a momentary exclusive lock, and
SQLite raises ``OperationalError: database is locked`` *immediately* when
another connection holds a write transaction — ``busy_timeout`` is honoured
for ordinary statements but not for the journal-mode conversion. Several CLI
processes creating the same fresh store at once therefore raced: the loser of
the conversion died with rc=1 ("Error encoding memory: database is locked")
while the winner was still a few milliseconds from committing its schema.
The fix retries the conversion for up to ``_WAL_SWITCH_WAIT_S`` seconds.
"""
import sqlite3
import threading
import time

from memdio.core import storage as storage_mod
from memdio.core.storage import StorageManager


def _competing_first_run_writer(db_path, release_after):
    """A connection that mimics the *other* first-run process.

    Creates the file, then holds an open write transaction — exactly the
    state a competing StorageManager is in while it builds the schema —
    and commits it ``release_after`` seconds later (or never, when None).
    """
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.execute("CREATE TABLE _ap_s74_scratch(x)")
    conn.commit()
    conn.execute("BEGIN IMMEDIATE")
    conn.execute("CREATE TABLE _ap_s74_other(x)")
    timer = None
    if release_after is not None:
        def _release():
            conn.execute("COMMIT")
            conn.close()
        timer = threading.Timer(release_after, _release)
        timer.start()
    return conn, timer


def test_first_run_wal_switch_waits_for_competing_writer(tmp_path):
    """Deterministic reproduction of the race: the WAL conversion fails
    *immediately* while the competing connection holds its write
    transaction (proven before the fix — no timing luck involved), so the
    init must succeed only because it retries after the competitor commits.
    """
    base = tmp_path / "memdio"
    base.mkdir()
    db = base / "index.db"
    conn, timer = _competing_first_run_writer(str(db), release_after=0.3)
    try:
        t0 = time.monotonic()
        sm = StorageManager(base_path=str(base))  # pre-fix: raises locked
        assert timer is not None
        timer.join(5)
        elapsed = time.monotonic() - t0
        assert sm._conn.execute("PRAGMA journal_mode").fetchone()[0].lower() == "wal"
        mem_id = sm.store("ap s74 first run wal race", "ap-s74")
        assert sm.retrieve(mem_id) == "ap s74 first run wal race"
        assert sm._conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        sm.close()
        # The retry actually waited for the competitor instead of failing.
        assert 0.2 < elapsed < 5
    finally:
        if timer is not None:
            timer.cancel()
        try:
            conn.execute("ROLLBACK")
            conn.close()
        except sqlite3.ProgrammingError:
            pass  # already released by the timer


def test_first_run_wal_switch_gives_up_after_bounded_wait(tmp_path, monkeypatch):
    """A writer that never commits still surfaces 'database is locked'
    after the bounded retry window — the error is preserved, not masked."""
    monkeypatch.setattr(storage_mod, "_WAL_SWITCH_WAIT_S", 1.0)
    base = tmp_path / "memdio"
    base.mkdir()
    db = base / "index.db"
    conn, _ = _competing_first_run_writer(str(db), release_after=None)
    try:
        t0 = time.monotonic()
        try:
            StorageManager(base_path=str(base))
            raise AssertionError("expected OperationalError")
        except sqlite3.OperationalError as exc:
            assert "database is locked" in str(exc).lower()
        assert 1.0 <= time.monotonic() - t0 < 10
    finally:
        conn.execute("ROLLBACK")
        conn.close()


def test_wal_switch_no_contention_is_immediate(tmp_path):
    """The uncontended first run does not gain any retry cost."""
    base = tmp_path / "memdio"
    t0 = time.monotonic()
    sm = StorageManager(base_path=str(base))
    assert time.monotonic() - t0 < 5  # no sleep-based backoff taken
    assert sm._conn.execute("PRAGMA journal_mode").fetchone()[0].lower() == "wal"
    sm.close()
