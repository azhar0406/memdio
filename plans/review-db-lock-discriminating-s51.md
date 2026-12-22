# Review: s51-DB discriminating concurrent-encode regression

## Verdict: CHANGES_REQUESTED

The strengthened test and its six retained parent/HEAD results are credible and
technically discriminating. The production-copy section, however, has no
retained command/exit-code/timing evidence, and its “original untouched” claim
cannot be established from the current DB because other sessions have since
written it. Correct the production evidence/qualification before approval.

Review UTC: 2026-12-21T12:28:22Z–12:31:12Z. HEAD:
`424dad4cc483e543cb7c7ad56091b0328e58104c`. The reviewer created only this
review file in the repo; inspection and any scratch analysis were confined to
`/home/node/tmp/opencode`. No commit, push, tag, merge, deletion, production-DB
write, or U2–U5/U9/U10 command was performed.

## RC1 — Retain production-copy evidence or bound the claims

`plans/work-db-lock-discriminating-s51.md:61-78` reports exact production-copy
results: eight stale-CLI callers all rc=124 at ~60.05 s, a warm caller rc=124,
repo CLI rc 0 in 0.39 s, and stale CLI rc 0 in 66.2 s. Unlike the six regression
runs, no production-copy logs, summary, command record, or exit-status files
were retained. A complete scratch-file census found no files in the stated
12:20–12:22Z window; `/home/node/tmp/opencode/s51prod` is absent. The report's
final sentence points only to the six regression logs.

The current original DB is **393056256 bytes**, mtime **12:28:23.124465648Z**,
not the reported pre/post 393048064 bytes at 11:16:11.83Z. This does not show
that the developer modified it—concurrent sessions are active—but it means the
reviewer cannot independently confirm the historical pre/post identity from the
current file. No retained stat transcript was found either.

Required fix: retain and cite metadata-only production evidence (commands,
start/end/rc, byte counts, original pre/post stat, and copy removal), or label
all these values and the “original untouched” statement as developer-observed,
not independently established. Keep the interpretation bounded: the reported
results distinguish wrapper timeout/slowness from a fast locked error, but do
not identify a lock holder or prove >30 s writer holds. No DB contents need be
logged. Do not rerun against the original production DB for this fix.

## Independently verified acceptable evidence

### 1. Strengthened test design — PASS

`tests/test_cli_concurrent_encode_s50.py` is 171 lines; its diff is +162/−50.
It defaults to **2000** prefill rows via four staggered 500-row workers, then
**16 parallel worker processes × 20 sequential CLI encodes = 320** on one
`$HOME/memdio/index.db`, with 16 KiB payloads. The prefill and worker children
all use `sys.executable`; CLI children use `-m memdio.cli.main`, `cwd=ROOT`, and
`PYTHONPATH=ROOT`, where `ROOT=Path(__file__).resolve().parents[1]`. The worker
also inserts ROOT into `sys.path` for prefill imports. This structurally binds
execution to the checkout containing the test rather than an installed CLI.

The stdlib-sqlite3 holder uses `BEGIN IMMEDIATE`, waits 12 seconds, rolls back,
and repeats after a 3-second gap. Twelve seconds exceeds the parent's 10-second
connect timeout and is below the fixed 30-second timeout/busy handler. The
holder is stopped and joined in `finally`; rollback exceptions are contained.
This is a sound bounded discriminator for the busy-window behavior, not a claim
to test every possible SQLite concurrency failure.

There are no skip/xfail guards. Every prefill process must rc 0; every worker
must rc 0; combined output must not contain case-insensitive `locked`; each
worker must emit exactly 20 success IDs; total IDs must equal 320 and all must
be unique; the DB must exist and be nonempty. Worker-side failures also force
exit 1. An AST census found eight assertions and no pytest skip/xfail. The only
`except ... pass` is holder rollback cleanup, not test-result suppression.

### 2. Parent/HEAD evidence and cleanup — PASS

`git rev-parse 4be66d1^` returns
`4ea6a5b3fb5c39067fa6a5a473b9deb5246ef1d1`, matching the report. Retained
summaries and per-run logs under `/home/node/tmp/opencode/s51-run` independently
corroborate:

- Parent V3 runs 1/2/3: **rc 1**, 135.66/142.76/127.12 s, each with exactly
  three `database is locked` worker failures. Log paths identify the removed
  parent worktree test at line 160.
- HEAD V3 runs 1/2/3: **rc 0**, 157.72/167.83/169.62 s, each `1 passed` and no
  locked error. Timestamps match the report's 12:09:36–12:17:52Z window.
- Earlier no-holder logs corroborate non-determinism: parent 67.41 s PASS,
  74.16 s PASS, then 43.20 s FAIL; HEAD 72.72/77.06 s PASS. This supports the
  holder's addition rather than hiding weaker results.

The reviewer accepted the exact retained logs/rcs as the permitted minimum and
did not spend another multi-minute full run. `git worktree list` lists only
`/home/node/work/memdio`; `/home/node/tmp/opencode/wt-4be66d1-parent` is absent.
No extra worktree or branch artifact remains. The production copy directory is
also absent, consistent with its reported removal.

### 3. Scope and hygiene — PASS apart from RC1 evidence

`git status --short` attributes exactly modified
`tests/test_cli_concurrent_encode_s50.py` and new
`plans/work-db-lock-discriminating-s51.md` to the developer. Pre-existing
`status.md`, `memdio-issues.md`, s45/s34/s27/tmp entries remain separate and
were not edited by this reviewer. The report is 89 lines/5887 B and the test
6990 B. `git diff --check HEAD` returned **rc 0** before and after review. No
U-item, push, tag, merge, or branch operation was performed by this reviewer.

Approval is blocked only on the production-copy evidence/qualification in RC1;
the discriminating regression test itself requires no change.

## r2 addendum — s51-DB-H1 RC1 recheck

### Verdict: APPROVED

RC1 is fully resolved by the qualification-only revision of
`plans/work-db-lock-discriminating-s51.md`; no further changes are required.
The r1 findings above are retained as history. The previously accepted
regression-test design and six retained parent/HEAD logs remain unchanged.

Recheck UTC: 2026-12-21T12:40:15Z–12:40:35Z. HEAD remains
`424dad4cc483e543cb7c7ad56091b0328e58104c`.

- The work note is now 105 lines/7137 B. Section 4 is explicitly headed
  **DEVELOPER-OBSERVED, NOT INDEPENDENTLY ESTABLISHED** and states that no
  production-copy command transcript, exit-status file, timing log, or stat
  transcript was retained. It further states that every value in that section
  is developer-observed, not reviewer-verified, and not independently
  reproducible.
- The pre/post original-file identity and “original untouched” statement are
  expressly bounded as developer-observed and not independently established.
  The note records subsequent concurrent-session drift and does not present
  the current DB as proof of the historical state. The reviewer's metadata-only
  re-stat at 12:40:35Z found 393334784 B with mtime 12:40:08.956499304Z; the
  changing mtime is consistent with continuing external writes and is not
  evidence against the developer.
- The interpretation remains bounded: rc=124/slowness is distinguished from a
  fast locked error, while no lock holder or >30 s hold is claimed as proven.
  The note explicitly says no original-production-DB rerun was performed for
  this revision. `/home/node/tmp/opencode/s51prod` remains absent.
- `tests/test_cli_concurrent_encode_s50.py` remains 171 lines/6990 B with mtime
  11:50:10.147356310Z and SHA-256
  `096fd917b93aafc918270959069e3f133b121a6ddd81052665e0175618c311b1`;
  the developer's H1 revision did not alter it.
- `git worktree list` lists only `/home/node/work/memdio`.
  `git diff --check HEAD` returned rc 0. Repository status still separates the
  developer's test/work-note changes from pre-existing parallel-session files.
  This reviewer changed only this review file by appending the r2 addendum;
  no source, test, production DB, commit, push, tag, merge, deletion, or
  U2–U5/U9/U10 operation was performed.
