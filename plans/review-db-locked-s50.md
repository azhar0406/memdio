# Review: s50-DB concurrent-encode / database-lock verification

## Verdict: CHANGES_REQUESTED

The fix ancestry, current implementation, test mechanics, and independent 3/3
pass are verified. However, the report's full/partial verdict overstates what
the new test proves, and the production rc=124 claim lacks a retained exit-code
record. Two report corrections are required; the test itself need not change.

Review UTC: 2026-12-21T11:03:03Z–11:06:39Z. HEAD:
`c12c480a6d94d9db0ca15907d8b0e0e641e58d30` (`c12c480`). The reviewer created
only this review file in the repo; all test/source snapshots and pytest
basetemps were under `/home/node/tmp/opencode`. No commit, push, tag, merge,
deletion, or U2–U5/U9/U10 command was performed.

## RC1 — Qualify the regression/full-fix claim to match its evidence

The new test is a valid **smoke/regression check for successful concurrent CLI
writes**, but it is not a discriminating regression test for 4be66d1. The report
already concedes this at lines 66–67, yet lines 71–80 use the 3/3 result to call
4be66d1 a “full fix” for all documented failure modes. That conclusion is too
broad for this task's evidence:

- The test exercises only eight fresh-DB CLI encodes. It does not exercise the
  API singleton conflict, concurrent API requests, or shared-connection worker
  threads; those are covered by separate 4be66d1 tests, not rerun by this task.
- Independent isolated execution of the same eight-process scenario against
  `4be66d1^` also **passed**. A scratch archive of the parent showed only
  `sqlite3.connect(..., timeout=10)` followed by WAL, with no `_INIT_LOCK`; an
  isolated launcher imported that parent copy (`has_INIT_LOCK=False`). The
  eight-process parent test returned **rc 0, `1 passed in 0.76s`** at
  11:06:23–11:06:24Z. Thus passing at HEAD does not distinguish fixed from
  pre-fix behavior.

Required wording: call this a non-discriminating concurrent-encode smoke test,
not proof of the full fix. Bound “full” to the previously reviewed s33 code/test
and live evidence (`plans/work-db-lock-fix-s33-report.md` and
`plans/review-work-db-lock-fix-s33.md`), while retaining the accurate statement
that no additional repo code change is indicated by this smoke test. Do not
claim this task independently re-proved all API/thread failure modes.

## RC2 — Retain or accurately qualify the production rc=124 evidence

Report lines 62–65 assert a 392 MB production encode timed out under
`timeout 60` with **rc=124** at 10:53:37Z. Read-only inspection found
`/root/memdio/index.db` is **392601600 bytes**, and
`/home/node/tmp/opencode/s50-prod.txt` is a zero-byte file created at
10:53:37.148194519Z. Those facts corroborate the DB size, timestamp, and empty
output, but **no retained file records the wrapper command or rc=124**.

Required fix: point to a retained status/exit-code log if one exists, or label
rc=124 as the developer's observed but not independently reproducible result.
Do not present that unlogged exit code as independently established. Keep the
bounded interpretation: a 60-second wrapper timeout does not identify the lock
holder or prove writers held locks for more than 30 seconds. The reviewer did
not write to the production DB to reproduce it.

## Independently verified acceptable evidence

### 1. Fix ancestry and implementation — PASS

- `git merge-base --is-ancestor 4be66d1 HEAD` returned **rc 0**.
- `git show --stat --oneline 4be66d1` identified
  `4be66d198436cb884c91bfa7048c0fb8a6a0c79d`, 15 files, **+578/−18**, including
  storage +115/−18, API singleton guard, CLI serve wiring, and the four cited
  test files. Author time is 09:20:42Z; committer time is 09:36:37Z.
- `git diff --stat 4be66d1 HEAD -- memdio/core/storage.py memdio/api/lock.py
  memdio/api/server.py memdio/cli/main.py` is empty: the relevant implementation
  is unchanged from the fix commit.
- Current `storage.py:50-57` defines process-local `_INIT_LOCK`; lines 60–91
  implement the per-instance RLock decorator and rollback-on-exception. Lines
  266–274 hold the init lock across connection creation and set
  `sqlite3.connect(..., timeout=30, check_same_thread=False)` and
  `PRAGMA busy_timeout=30000` **before** `PRAGMA journal_mode=WAL`.
- `rg -n '@_locked' memdio/core/storage.py` returned the exact 12 locations
  listed in the report. Current API code has the storage-cache lock and
  `SingleInstance` serve guard. The s33 final review is APPROVED and records
  492 passed/3 skipped plus live concurrent HTTP and second-instance evidence.

### 2. Test structure and independent runs — PASS as a smoke test

`tests/test_cli_concurrent_encode_s50.py` constructs all eight `Popen` objects
before waiting, so the processes are genuinely concurrent. Every process gets
the same `HOME=<tmp_path>/home`, argv `encode <distinct text> --tags s50`, and
therefore the same `~/memdio/index.db` (`storage.py:249-252`). It asserts each
rc=0, case-insensitive absence of `locked`, a success line, eight distinct IDs,
and DB existence. The `.venv` editable `.pth` points to this repo and
`.venv/bin/memdio` uses the repo interpreter, so the normal invocation tests
repo code. The assertions are deterministic; the race itself is necessarily
timing-dependent and, per RC1, not discriminating.

Initial attempts with `python` returned **rc 127** (`python: command not found`),
and three `.venv` pytest attempts returned **rc 1 at fixture setup** because the
reviewer supplied a nonexistent parent for `--basetemp`. These were invocation
errors, not test failures. After creating the scratch parent, the exact valid
command was run three times with bytecode/cache disabled:

```text
TMPDIR=/home/node/tmp/opencode PYTHONDONTWRITEBYTECODE=1 PYTHONWARNINGS=ignore \
  .venv/bin/python -m pytest -q -p no:cacheprovider \
  tests/test_cli_concurrent_encode_s50.py --basetemp=<existing-scratch>/runN
```

- Run 1, 11:04:24–11:04:25Z: **rc 0 — `1 passed in 0.55s`**.
- Run 2, 11:04:25–11:04:26Z: **rc 0 — `1 passed in 0.52s`**.
- Run 3, 11:04:26–11:04:27Z: **rc 0 — `1 passed in 0.57s`**.

The developer's retained logs also end in 0.62/0.58/0.57-second passes. Repo
status after all runs showed no new cache/bytecode artifacts.

### 3. Operational caveats and scope — substantially verified

- `/root/.local/bin/memdio` resolves to `/root/.cao-memdio/bin/memdio`; dist
  metadata is memdio 0.2.0. Deployed `storage.py:210` has
  `sqlite3.connect(..., timeout=10)` and no busy-timeout/init/RLock pattern.
  Both deployed storage.py and cli/main.py differ from repo (`diff -q` rc 1).
  The installed files are dated 2026-12-16, before the 2026-12-19 fix; the
  report's parenthetical “install 09:01Z” is not supported by current mtimes,
  but its actual stale-deploy conclusion is independently proven.
- The cold-race scratch records support the report's caveat that the stale
  binary can also pass: the `s50db` scratch set has 8/8 rc0 and `s50db2` has 24/24 rc0 with no
  locked output. This reinforces RC1 rather than contradicting the stale-deploy
  finding.
- The report is 88 lines/6362 B and the test 59 lines/2084 B. `git status
  --short` attributes only those two new paths to the developer; pre-existing
  `status.md`, `memdio-issues.md`, s45/s34/s27/tmp entries were untouched.
  `git diff --check HEAD` returned **rc 0** before and after review. No U-item
  or protected operation was run by this reviewer.

Approval is blocked only on RC1/RC2 report wording/evidence. No test or source
edit is requested.

## r2 addendum — Verdict: APPROVED

The r1 CHANGES_REQUESTED verdict and RC1/RC2 evidence above are preserved as
history. Both required report corrections are resolved; no further change is
required. No test or source edit was needed.

Re-review UTC: 2026-12-21T11:13:01Z–11:13:25Z. HEAD remained
`c12c480a6d94d9db0ca15907d8b0e0e641e58d30`. The revised report is
**108 lines/7973 B**, mtime 11:11:03.228244400Z (within the 150-line limit).
Only this review file was appended by the reviewer; no U-command, commit, push,
tag, merge, deletion, or other repository edit was performed.

### RC1 — resolved

- Report lines 27–34 now expressly call the test a **non-discriminating
  concurrent-encode smoke test**, disclose the independent `4be66d1^` parent
  pass (`1 passed in 0.76s`), and state that a HEAD pass does not distinguish
  fixed from pre-fix behavior. This matches the reviewer's isolated parent run.
- Lines 57–63 now say the HEAD pass is consistent with, but not attributable
  to, the fix pattern. Lines 79–82 place fix confidence on s33-reviewed code/
  tests/live evidence rather than the smoke pass or production timeout.
- The verdict at lines 84–100 is bounded to the previously reviewed s33
  evidence, expressly says this task did not re-prove API/thread failure modes,
  and retains the defensible conclusion that the smoke test indicates no
  additional repo code change. It no longer uses the 3/3 smoke result as proof
  of all documented failure modes.

### RC2 — resolved

Report lines 71–78 now label the production rc=124 as developer-observed and
**not independently established**. They accurately distinguish the corroborated
context (392601600-byte DB and zero-byte timestamped output file) from the
unlogged wrapper command/exit code. Lines 77–78 expressly state that a 60-second
wrapper timeout identifies neither the lock holder nor writers holding locks
for over 30 seconds. Lines 95–98 preserve that limitation in the final verdict.
No new production reproduction or unsupported causal claim was introduced.

### Preservation, identity, and hygiene

The accurate ancestry/implementation section, eight-process same-HOME test
mechanics, original 3/3 results, stale-deploy caveat, and hygiene statements
remain present. Independent `git merge-base --is-ancestor 4be66d1 HEAD` again
returned **rc 0**, and `git diff --stat 4be66d1 HEAD` over the four relevant
implementation files remained empty.

`md5sum tests/test_cli_concurrent_encode_s50.py` returned
`cba2a662778f9a591e80c4c05f159c45`, exactly the r1-reviewed hash. The test is
still 59 lines/2084 B with mtime 10:57:57.605206939Z, proving it was untouched.
`git status --short` shows the revised report, this review file, the unchanged
new test, and only the established pre-existing `status.md`/`memdio-issues.md`
and s45/s34/s27/tmp entries. No excluded file was changed by the developer.
`git diff --check HEAD` returned **rc 0** before and after this addendum.

This approval covers the corrected s50 report and unchanged smoke test only;
it does not authorize deployment/reinstall or any protected operation.
