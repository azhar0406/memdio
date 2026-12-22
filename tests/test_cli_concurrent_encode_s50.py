# -*- coding: utf-8 -*-
"""Discriminating DB-lock regression: parallel ``memdio encode`` under load.

Task s51-DB. Strengthens the s50 smoke test into a discriminating regression
for fix 4be66d1. What the fix changed that this test targets (cite:
memdio/core/storage.py:266-274 on HEAD):
  - sqlite3.connect(..., timeout=30) + PRAGMA busy_timeout=30000 set BEFORE
    the WAL init, vs. pre-fix timeout=10 and no busy_timeout (parent tree:
    storage.py:210 connect(timeout=10)).
  - _INIT_LOCK + per-instance RLock with rollback-on-exception.

Mechanics:
  1. pre-fill ONE shared DB with MEMDIO_S51_PREFILL memories (default 2000,
     inside the task's 2000-4000 band) via staggered pre-fill workers, using
     the code of the checkout CONTAINING this test;
  2. spawn a stdlib-sqlite3 lock holder that repeatedly holds a write txn
     (BEGIN IMMEDIATE, sleep MEMDIO_S51_HOLD_S=12 s, ROLLBACK,
     MEMDIO_S51_GAP_S=2 s gap) — longer than the pre-fix 10 s busy timeout,
     shorter than the fixed 30 s;
  3. launch MEMDIO_S51_WORKERS (default 16) parallel workers, each running
     MEMDIO_S51_CALLS (default 20) sequential CLI ``encode`` calls against
     that SAME DB (320 encodes total);
  4. assert EVERY encode exits 0 with a distinct memory ID and nothing
     mentions "locked" (case-insensitive). Pre-fix code must fail here
     (12 s hold > 10 s timeout -> "database is locked"); fixed code waits
     out the hold and passes.

Code-selection guard: all children run ``sys.executable -m memdio.cli.main``
with cwd=ROOT and PYTHONPATH=ROOT (ROOT = checkout containing this test), so
the checkout under test executes; a stale installed/editable PATH binary can
never leak in. The pre-fill imports StorageManager from ROOT the same way.

Env knobs: MEMDIO_S51_TMP (base dir OUTSIDE the repo, e.g. pytest basetemp),
MEMDIO_S51_PREFILL, MEMDIO_S51_WORKERS, MEMDIO_S51_CALLS,
MEMDIO_S51_PAYLOAD_BYTES (default 16384), MEMDIO_S51_HOLD_S,
MEMDIO_S51_GAP_S.
"""
import os
import sqlite3
import subprocess
import sys
import textwrap
import threading
import time
import pathlib

import pytest

# Opt-in: the harness needs a scratch dir OUTSIDE the repo. Without it the
# test used to KeyError mid-test; skip cleanly at module level instead.
if not os.environ.get("MEMDIO_S51_TMP"):
    pytest.skip(
        "opt-in DB-lock regression: set MEMDIO_S51_TMP=<scratch dir outside "
        "the repo> to run (slow, ~150s; see module docstring)",
        allow_module_level=True,
    )

# ~160 s wall clock (pre-fill + 320 parallel CLI encodes + a 12 s lock hold).
# Opt-in: CI deselects with `-m "not slow"` (see .github/workflows/ci.yml).
pytestmark = pytest.mark.slow

ROOT = str(pathlib.Path(__file__).resolve().parents[1])
PREFILL = int(os.environ.get("MEMDIO_S51_PREFILL", "2000"))
WORKERS = int(os.environ.get("MEMDIO_S51_WORKERS", "16"))
CALLS = int(os.environ.get("MEMDIO_S51_CALLS", "20"))
PAYLOAD = int(os.environ.get("MEMDIO_S51_PAYLOAD_BYTES", "16384"))
HOLD_S = float(os.environ.get("MEMDIO_S51_HOLD_S", "12"))
GAP_S = float(os.environ.get("MEMDIO_S51_GAP_S", "3"))
PREFILL_WORKERS = 4
PREFILL_STAGGER_S = 2.0

_PREFILL_SRC = textwrap.dedent(
    """
    import sys
    sys.path.insert(0, sys.argv[3])
    from memdio.core.storage import StorageManager
    sm = StorageManager()
    n = int(sys.argv[1]); base = int(sys.argv[2])
    for i in range(n):
        sm.store("s51 prefill filler shard-%d row-%d %s" % (base, i, "p" * 128), "s51-prefill")
    print("prefilled %d rows (shard %d)" % (n, base))
    """
).strip()

_WORKER_SRC = textwrap.dedent(
    """
    import os, subprocess, sys
    calls = int(sys.argv[1]); payload = "s51 concurrent load " + ("p" * int(sys.argv[3]))
    env = dict(os.environ); env["PYTHONPATH"] = sys.argv[4]
    ids = []; fails = []
    for i in range(calls):
        r = subprocess.run([sys.executable, "-m", "memdio.cli.main", "encode",
                            payload + " row-%d" % i, "--tags", "s51"],
                           capture_output=True, text=True, cwd=sys.argv[4], env=env)
        out = (r.stdout or "") + (r.stderr or "")
        if r.returncode != 0 or "locked" in out.lower() or "Memory stored with ID:" not in out:
            fails.append((i, r.returncode, out[:300].replace(chr(10), " ")))
        else:
            ids.append(out.split("Memory stored with ID:")[-1].strip().splitlines()[0])
    for f in fails:
        print("FAIL", *f)
    for mid in ids:
        print("OK", mid)
    sys.exit(0 if (not fails and len(ids) == calls) else 1)
    """
).strip()


def _env(home):
    e = dict(os.environ)
    e["HOME"] = str(home)
    e["PYTHONPATH"] = ROOT
    return e


def _spawn(home, code, args):
    return subprocess.Popen(
        [sys.executable, "-c", code] + [str(a) for a in args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        cwd=ROOT, env=_env(home),
    )


def _holder(db_path, stop):
    """Hold a write txn in 12 s windows (stdlib sqlite3, no memdio code)."""
    conn = sqlite3.connect(db_path, timeout=5)
    try:
        while not stop.is_set():
            try:
                conn.execute("BEGIN IMMEDIATE")
            except sqlite3.OperationalError:
                stop.wait(GAP_S)  # transient busy; retry next cycle
                continue
            stop.wait(HOLD_S)
            try:
                conn.execute("ROLLBACK")
            except sqlite3.OperationalError:
                pass
            stop.wait(GAP_S)
    finally:
        conn.close()


def test_concurrent_encodes_on_prefilled_db():
    base = pathlib.Path(os.environ["MEMDIO_S51_TMP"])
    home = base / "home"
    home.mkdir(parents=True, exist_ok=True)

    # -- 1. pre-fill the ONE shared DB (code of the checkout under test) -----
    per = PREFILL // PREFILL_WORKERS
    assert per * PREFILL_WORKERS == PREFILL, "PREFILL must divide by PREFILL_WORKERS"
    procs = []
    for w in range(PREFILL_WORKERS):  # stagger starts -> no init race in prefill
        procs.append(_spawn(home, _PREFILL_SRC, (per, w, ROOT)))
        if w + 1 < PREFILL_WORKERS:
            time.sleep(PREFILL_STAGGER_S)
    for w, p in enumerate(procs):
        out, err = p.communicate(timeout=1800)
        assert p.returncode == 0, f"prefill worker {w} rc={p.returncode}: {(err or out)[-400:]}"

    # -- 2. lock holder: 12 s write-txn windows ------------------------------
    db = home / "memdio" / "index.db"
    stop = threading.Event()
    holder = threading.Thread(target=_holder, args=(str(db), stop), daemon=True)
    holder.start()
    try:
        # -- 3. WORKERS parallel x CALLS sequential CLI encodes --------------
        procs = [_spawn(home, _WORKER_SRC, (CALLS, w, PAYLOAD, ROOT)) for w in range(WORKERS)]

        # -- 4. assertions ---------------------------------------------------
        ids = []
        for w, p in enumerate(procs):
            out, err = p.communicate(timeout=3600)
            combined = (out or "") + (err or "")
            assert p.returncode == 0, f"worker {w} rc={p.returncode}: {combined[-1500:]}"
            assert "locked" not in combined.lower(), f"worker {w} saw locked: {combined[-600:]}"
            got = [ln[3:] for ln in out.splitlines() if ln.startswith("OK ")]
            assert len(got) == CALLS, f"worker {w}: {len(got)}/{CALLS} success IDs"
            ids.extend(got)
    finally:
        stop.set()
        holder.join(timeout=HOLD_S + GAP_S + 5)

    assert len(ids) == WORKERS * CALLS
    assert len(set(ids)) == len(ids), "duplicate memory IDs under concurrency"
    assert db.exists() and db.stat().st_size > 0
