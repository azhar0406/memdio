# AP s74 — flaky `test_concurrent_cli_encodes_fast_exit`: real cause found and fixed

Date: 2026-12-24. Local commit only, nothing pushed. Worker: AP. All artifacts
under `/home/node/tmp/opencode/ap-s74/` (outside the repo).

## Symptom (CI, attempt 1; passed on retry)

`tests/test_cli_fast_exit_ak_s70.py::test_concurrent_cli_encodes_fast_exit`
failed with `worker 0 rc=1`; stderr showed only the harmless runpy
`RuntimeWarning: 'memdio.cli.main' found in sys.modules after import of
package 'memdio.cli'` (pre-existing: `memdio/cli/__init__.py` does
`from memdio.cli.main import app`, so `python -m memdio.cli.main` always
emits it). The test printed only `err[-500:]` in its assertion, so the real
error was hidden — see "Why hidden" below.

## Environment

Local repro server: Python 3.11.2, SQLite 3.40.1, 8 cores. CI: Python
3.13.18 on an Ubicloud runner. The race mechanism is interpreter- and
SQLite-version-independent (proved by probes below on 3.11.2/3.40.1).

## Reproduction attempts (all captured rc + stdout + stderr per worker)

| Phase | Scenario | Iters | CPU pinning / load | Failures |
|---|---|---|---|---|
| A | 4-way CLI encode, fresh HOME (repro4.py) | 240 (PAR 4) | none | 0 |
| B | the pytest test itself (looprun.sh) | 200 (PAR 6) | none | 0 |
| B2 | the pytest test itself | 100 (PAR 2) | `taskset -c 0,1` + 10 nice'd busy loops | 0 |
| A2 | 4-way CLI encode | 120 (PAR 3) | `taskset -c 0,1` + load | 0 |
| A3 | 8-way CLI encode (reproN.py) | 100 (PAR 2) | `taskset -c 0,1` + load | 0 |
| pre-AK | 4-way CLI encode against clone of `22f317a` | 120 (PAR 4) | none | 0 |
| barrier HEAD | 4 spawned procs barrier-aligned at `StorageManager()` on fresh DB | 400 | none (oversubscribed) | **4 rounds: `OperationalError: database is locked`** |
| barrier pre-AK | same, clone of `22f317a` | 600 | none | **16 rounds: `OperationalError: database is locked`** |

The 4-way/8-way CLI scenarios never failed in 760+120 plain runs — the CI
window is the few ms the first process holds its schema write txn before
committing, and CLI import jitter (typer/fastembed, ~0.5–0.9 s, differing per
process) almost always staggers the SQLite-init moments. Aligning the four
processes at the exact init point (`barrier_repro.py`: child processes spin on
a flag file, parent releases all at once) exposes the race at ~1–3% per round
on both HEAD and pre-AK.

## Deterministic probes (`probe_race.py`, `probe2.py`)

While a *competing connection holds an open write transaction* (exactly the
state of the first-run winner while it runs its schema DDL — the schema is
created inside one transaction that commits at the end of `_init_db`):

| Statement (as StorageManager.__init__ runs them) | Behaviour |
|---|---|
| `PRAGMA journal_mode=WAL` (fresh, not-yet-WAL file) | **raises `database is locked` immediately (0.000 s)** — `busy_timeout` is NOT honoured for the journal-mode conversion |
| `CREATE TABLE IF NOT EXISTS …` | waits (honours `busy_timeout`), succeeds once the competitor commits |
| `CREATE VIRTUAL TABLE IF NOT EXISTS … fts5` | waits, succeeds after commit |
| plain `INSERT` | waits, succeeds after commit |
| `PRAGMA journal_mode=WAL` retried after the competitor commits | succeeds immediately |
| `journal_mode=WAL` vs an open **read** txn | waits 30 s (timeout expiry), then raises |

Direct traceback (pre-fix code, deterministic when a competitor holds the
write txn):

```
File "…/memdio/core/storage.py", line 326, in __init__
    self._conn.execute("PRAGMA journal_mode=WAL")   # pragma line
sqlite3.OperationalError: database is locked
```

(The raise line is `PRAGMA journal_mode=WAL` at line 326 of HEAD `storage.py`;
the competing transaction is another process's uncommitted schema DDL.)

## Why the test only saw `rc=1` + the RuntimeWarning

`encode()` catches **every** exception from `_get_storage()` (which builds
the `StorageManager`), prints `f"Error encoding memory: {e}"` via
`typer.echo` — i.e. **stdout** — and `raise typer.Exit(code=1)`. So a loser of
the WAL race exits 1 with the real message (`Error encoding memory: database
is locked`) on **stdout**, while stderr holds only the runpy warning. The old
assertion printed only stderr, hence the uninformative CI report.

## Fast exit (AK) is NOT involved — pre-AK comparison

* Commit used: `22f317a6e296b936f90b1be11e8ea0d8f8a9320c` (= `c654f8e^`,
  commit before the AK fast-exit commit `c654f8e`; clean clone at
  `/home/node/tmp/opencode/ap-s74/pre-ak`).
* The whole `StorageManager.__init__` block (`_INIT_LOCK`,
  `PRAGMA busy_timeout=30000`, `PRAGMA journal_mode=WAL`, schema creation) is
  **byte-identical** between `22f317a` and HEAD pre-fix (`diff` → identical).
* The barrier experiment on the pre-AK clone fails with the *same*
  `OperationalError: database is locked` — 16 failed rounds/600 — i.e. the
  race exists exactly the same way without fast exit (AK only changed exit
  teardown, not init). CLI scenario on pre-AK: 120 runs, 0 fails, same as
  HEAD (the same narrow window, same jitter).

## Root cause (category a: first-run initialisation race)

`StorageManager.__init__` converts the (brand-new) database to WAL with
`PRAGMA journal_mode=WAL`. SQLite requires a momentary exclusive lock for the
conversion and reports `SQLITE_BUSY` **immediately** when another connection
holds a write transaction — `busy_timeout` does not apply to the conversion.
With a fresh store and N concurrent first-run processes, any process whose
pragma lands while the winner's schema transaction is still open dies with
`database is locked` → CLI rc=1. The existing `_INIT_LOCK` only serialises
*within* one process, and the old code comment's assumption ("busy_timeout
covers the CLI's best effort") is exactly what the probes disprove for the
journal-mode switch. It is not a fast-exit bug (b): fast exit runs only at
teardown, and the error is raised during construction, on both pre-AK and
HEAD.

## Fix (minimal, product)

`memdio/core/storage.py` (+40/−3): new `_switch_to_wal(conn)` helper +
`_WAL_SWITCH_WAIT_S = 30.0` constant; `__init__` now calls
`_switch_to_wal(self._conn)` instead of the bare pragma. The helper retries
the conversion on `database is locked` with 10 ms → 250 ms capped backoff,
bounded at 30 s (same budget as the connection's `busy_timeout`); any other
error re-raises immediately; after the deadline the same
`sqlite3.OperationalError("database is locked")` is re-raised (error
preserved, not masked). Once any process has converted the file the pragma is
a no-op, so behaviour for existing (WAL) databases — every non-first-run
invocation — is unchanged; `memdio/cli/main.py` untouched.

## Regression test (deterministic, no timing luck)

`tests/test_storage_first_run_wal_ap_s74.py` (new, 105 lines, 3 tests):

1. `test_first_run_wal_switch_waits_for_competing_writer` — a plain
   connection holds `BEGIN IMMEDIATE` + uncommitted DDL on the fresh DB file
   (the proven-immediate-fail state), releases via `threading.Timer` after
   0.3 s; `StorageManager()` must now succeed, DB ends WAL + integrity ok,
   `store()`/`retrieve()` work. **Red pre-fix (fails instantly with
   `database is locked`), green post-fix.**
2. `test_first_run_wal_switch_gives_up_after_bounded_wait` — competitor never
   commits; with `_WAL_SWITCH_WAIT_S` monkeypatched to 1 s the same
   `OperationalError("database is locked")` still surfaces.
3. `test_wal_switch_no_contention_is_immediate` — uncontended first run pays
   no retry cost.

Red/green evidence: with the fix reverted, `2 failed, 1 passed` (both race
tests fail on the pre-fix code); with the fix, `12 passed` (new file + full
`test_cli_fast_exit_ak_s70.py`).

Also hardened the flaky test itself (so a future failure self-reports): the
two assertions in `test_concurrent_cli_encodes_fast_exit` now include rc,
**stdout** and warning-stripped stderr (`+8/−2` in
`tests/test_cli_fast_exit_ak_s70.py`). The test still runs the true
concurrent-first-run scenario (it is not pre-seeded — the product fix makes
that scenario legal).

CHANGELOG: one `Unreleased` line (product behaviour change: concurrent
first-run no longer dies with `database is locked`).

## Post-fix verification (all confirmed, logs in /home/node/tmp/opencode/ap-s74/)

* Barrier experiment, fixed tree, 400 rounds: `BARRIER-SUMMARY rounds=400
  fail_rounds=0` (pre-fix: 4/400 HEAD, 16/600 pre-AK — same binary layout,
  `barrier_fixed.out` vs `barrier_preak.out`).
* Fixed scenario (the pytest test itself, fresh HOME, PAR 6): **200/200 ok**
  (`pytest-fixed`); plus unpinned 4-way repro 120/120 and pinned
  (`taskset -c 0,1`) + 10 nice'd busy-load repro 120/120, pytest 100/100,
  8-way 100/100 — **0 failures in 640 post-fix runs**.
* Fresh-clone full suite after the last edit (`git clone` of this commit,
  detach 5dfa5a4, `python3 -m pytest -q -m "not slow"`):
  **3469 passed, 133 skipped, 0 failed in 70.23 s** — the expected ~3466
  plus exactly the 3 new s74 tests.
* zizmor: not run (no workflow files touched).
* Commit (local only): `5dfa5a4` — `git show --stat` lists exactly the five
  allowed files (see below); working tree otherwise untouched
  (`memdio-issues.md`/`status.md` were pre-modified and are NOT part of it).

## Files changed (git show --stat)

```
CHANGELOG.md                               |  1 +
memdio/core/storage.py                     | 43 +++++++++++++++++++--- (40+/3-)
tests/test_cli_fast_exit_ak_s70.py         | 10 ++++-- (8+/2-)
tests/test_storage_first_run_wal_ap_s74.py | 105 ++++++++++++++++++++++++++++++
plans/work-flaky-concurrent-fastexit-ap-s74.md (this note, 177 lines)
```

The final AP s74 commit is the single commit titled `fix(storage):
retry first-run WAL-mode switch; fix flaky concurrent CLI encode (AP s74)`
on this branch (`git log -1 --format=%H` at completion time; the exact hash
is also in the task report — it intentionally is not pinned inside this
note, because amending this very note would change it). Its stat:
