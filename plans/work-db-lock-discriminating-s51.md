# s51-DB — making the DB-lock regression test discriminating (task s51-DB)

Repo writes: strengthened `tests/test_cli_concurrent_encode_s50.py` + this note. No
commits/push/tag/merge. Branch `phase6-archive` (HEAD `424dad4`; it advanced under me via
parallel doc commits — irrelevant: runs exercised working-tree code). All times UTC.

## 1. Parent worktree (pre-fix checkout)

- Command: `git worktree add --detach /home/node/tmp/opencode/wt-4be66d1-parent 4be66d1^`
  (exact: `git worktree add --detach <path> 4be66d1^`) → rc 0 at 11:35:14Z.
- `git -C <wt> rev-parse --short HEAD` → **4ea6a5b** (full `4ea6a5b3fb5c…`), i.e. 4be66d1^.
- Leak guard verified BEFORE any run: from the worktree, `env PYTHONPATH=$WT .venv/bin/python`
  printed `memdio file: <wt>/memdio/__init__.py`, `has _INIT_LOCK: False`,
  `busy_timeout marker: False` → parent code executes; the repo/editable HEAD binary cannot
  leak in. The test itself enforces this structurally: every child runs
  `sys.executable -m memdio.cli.main` with `cwd=ROOT` and `PYTHONPATH=ROOT` where
  `ROOT = Path(__file__).parents[1]` — the checkout CONTAINING the test; pre-fill imports
  `StorageManager` the same way.

## 2. Strengthened test (tests/test_cli_concurrent_encode_s50.py)

- Pre-fills ONE shared DB (`$HOME/memdio/index.db` via HOME override, OUTSIDE repo) with
  2000 memories (task band 2000-4000; 4 staggered pre-fill workers × 500, checkout's own
  `StorageManager.store`).
- 16 parallel workers × 20 sequential CLI `encode` calls = **320 encodes** on that one DB,
  16 KiB payloads; asserts every encode rc 0, success line + distinct ID, zero
  case-insensitive "locked", no duplicate IDs.
- Discriminator added after the first iteration proved non-deterministic (see §3a): a
  stdlib-sqlite3 lock-holder thread repeatedly runs `BEGIN IMMEDIATE` → sleep
  **12 s** → `ROLLBACK` → 3 s gap. 12 s exceeds the pre-fix busy window
  (`memdio/core/storage.py:210` pre-fix: `sqlite3.connect(self.db_path, timeout=10)`) but is
  within the fix's 30 s (`memdio/core/storage.py:270-273` HEAD: `timeout=30` +
  `PRAGMA busy_timeout=30000`) → parent MUST error, HEAD must wait it out. Env knobs:
  MEMDIO_S51_TMP/PREFILL/WORKERS/CALLS/PAYLOAD_BYTES/HOLD_S/GAP_S.

## 3. Results

### 3a. 16×20 WITHOUT the holder (first iteration) — not discriminating
- HEAD: run1 rc 0 70.55s (11:38:35→11:39:46Z), run2 rc 0 72.72s, run3 rc 0 77.06s (→11:42:36Z).
- Parent: run1 rc 0 67.41s, run2 rc 0 74.16s, run3 rc **1** 43.20s (11:43:45→11:46:51Z) —
  run3 failed only via a first-use init race (`sqlite3.OperationalError: table memories
  already exists`, parent storage.py:276). 2/3 passes → non-deterministic, so the holder was
  added.

### 3b. 16×20 WITH the 12 s holder — DISCRIMINATING
| side | run | window (UTC) | rc | result |
|---|---|---|---|---|
| parent 4ea6a5b | 1 | 12:01:36→12:03:52 | **1** | `1 failed in 135.66s`; 3× "database is locked" |
| parent 4ea6a5b | 2 | 12:03:52→12:06:16 | **1** | `1 failed in 142.76s`; 3× "database is locked" |
| parent 4ea6a5b | 3 | 12:06:16→12:08:24 | **1** | `1 failed in 127.12s`; 3× "database is locked" |
| HEAD (working tree) | 1 | 12:09:36→12:12:14 | **0** | `1 passed in 157.72s`; 0 locked |
| HEAD (working tree) | 2 | 12:12:14→12:15:02 | **0** | `1 passed in 167.83s`; 0 locked |
| HEAD (working tree) | 3 | 12:15:02→12:17:52 | **0** | `1 passed in 169.62s`; 0 locked |

Parent failures are real: worker FAIL lines carry `Error encoding memory: database is
locked`. Verdict: **the strengthened test is discriminating** — 3/3 FAIL at 4be66d1^,
3/3 PASS at HEAD/fix. No repo code change was needed (HEAD already contains 4be66d1; the
observed HEAD pass is explained by the timeout=30/busy_timeout=30000/rollback machinery
the test's 12 s window is calibrated against).

## 4. Production-DB copy test (read-only copy of the original) — DEVELOPER-OBSERVED, NOT INDEPENDENTLY ESTABLISHED (RC1)

Per RC1 (`plans/review-db-lock-discriminating-s51.md:17-38`): **no retained production-copy
evidence exists** — no command transcript, no exit-status file, no timing log, no stat
transcript, and the scratch copy dir `/home/node/tmp/opencode/s51prod/` was deleted after the
test. EVERY value in this section is the developer's in-session observation, NOT
reviewer-verified and not independently reproducible.

- Pre-copy stat (developer-observed): original 393048064 bytes, mtime 11:16:11.83Z;
  `cp --reflink=auto` of the main DB file (no `-wal` present at copy time — checkpointed away
  by concurrent sessions), matching destination size.
- 8 parallel stale-installed-CLI callers, `timeout 60` each, 12:20:05→12:21:05Z (developer-
  observed): all 8 rc=124 at ~60.05 s, 0-byte outputs, zero "locked" strings; a single warm
  caller also rc=124 at 60.0 s.
- Same copy, fixed repo CLI (developer-observed): rc 0 in 0.39 s (12:21:24Z); stale installed
  CLI under `timeout 150`: rc 0 in 66.2 s (→12:22:31Z).
- "Original untouched": the pre/post stat identity (393048064 B / 11:16:11.83Z) was observed
  only inside the developer's own shell session and recorded only in this note — **not
  independently established**. Re-stat at this revision (12:37:04Z): **393334784 B / mtime
  12:34:36.77Z**; the reviewer's own inspection (12:28–12:31Z) saw 393056256 B /
  12:28:23.12Z. The original has since drifted via concurrent-session writes; the historical
  pre/post identity cannot be confirmed from the current file. Nothing indicates the
  developer wrote to the original (tests wrote only the copy), but the claim stands bounded
  as developer-observed.
- Metadata-only hygiene: no DB contents were ever printed or logged (memory IDs and byte
  sizes only).
- Bounded interpretation (unchanged): the reported rc=124 pattern is consistent with a
  wrapper timeout of a slow (≥60 s) stale-CLI call and distinguishes it from a fast
  "database is locked" error — but it identifies no lock holder and proves no >30 s holds.
  No rerun against the original production DB was performed for this revision.

## 5. Hygiene

Worktree removed: `git worktree remove`-style cleanup verified below; `git worktree list` now
lists only `/home/node/work/memdio`; worktree dir gone. Temp copy deleted
(`rm -rf …/s51prod`) — production-copy evidence therefore has **no retained logs** (RC1;
see §4). Rev 2 (12:37–12:39Z): RC1 of `plans/review-db-lock-discriminating-s51.md` applied —
all production-copy values and the "original untouched" claim labelled developer-observed,
not independently established; no rerun against the original DB.
`git status` shows only `M tests/test_cli_concurrent_encode_s50.py` + this new note as my
changes (other `M`/`??` entries pre-exist from parallel sessions; status.md,
memdio-issues.md, s45/s34/s27 files untouched by me). `git diff --check` rc 0. No commits,
pushes, tags, merges or branch deletions; no U2–U5/U9/U10 commands. Scratch confined to
`/home/node/tmp/opencode/` (s51-run/, s51time*, removed dirs). Logs of the 6 discriminating
runs: `/home/node/tmp/opencode/s51-run/{parV3-*,headV3-*}/log.txt` + the two summary files.
