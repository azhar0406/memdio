# Independent review — memdio API database-locked fix (s33)

**Goal:** Review the uncommitted DB-lock fix in the existing working tree and write `plans/review-work-db-lock-fix-s33.md` with verdict `APPROVED` or `CHANGES_REQUESTED`, exact findings, commands/results, and gaps. Read-only: do not edit source/tests; only write the review file (and temp files under `/home/node/tmp/opencode/memdio-db-lock-s33/review/` if needed).

**Changed files to review (existing implementation patch):**
- `memdio/api/lock.py` (new), `memdio/api/server.py`, `memdio/core/storage.py`, `memdio/cli/main.py`
- tests changes: `tests/test_api_lock.py` (new), `tests/test_api.py`, `tests/test_storage.py`, `tests/test_cli.py`

**Inputs/context:**
- Task briefs: `plans/work-db-lock-fix-s33.md`, `plans/work-db-lock-fix-finish-s33.md`
- Worker verification logs: `/home/node/tmp/opencode/memdio-db-lock-s33/logs/` (`live-before.log`, `live-concurrency.log`, `live-second-instance.log`, `live-second-status.log`, `live-health.log`, `live-after.log`, `live-service.log`, `live-concurrent-repeat.log`, `source-regression.log`, `full-regression.log`, `targeted-fixed.log`, etc.) — read as needed; does not replace live verification.
- No developer report was written at `plans/work-db-lock-fix-s33-report.md`; note this gap explicitly.

**Required verification:**
1. Inspect diff against HEAD and assess root cause/correctness of SQLite lock fix: single shared connection safety under FastAPI/threaded concurrent requests, busy timeout/WAL/retry, initialization race (`table memories already exists`), connection lifecycle, no data loss/destructive DB deletion. Confirm patch is in existing Python implementation, not standalone wrapper; check whether Rust implementation shares this API/storage path and record scope.
2. Verify single-instance API server startup protection is cross-process (second instance refuses/exits cleanly; stale lock handling correct; first instance remains serving). Run actual tests/commands in a temp DB dir under `/home/node/tmp/opencode/memdio-db-lock-s33/review/`.
3. Verify multiple concurrent API connections/requests (e.g. concurrent /health and memory/API writes/reads, or targeted test) succeed without `database is locked` or duplicate-table errors.
4. Run targeted tests `tests/test_api_lock.py tests/test_api.py tests/test_storage.py tests/test_cli.py`; record command/output/result.
5. Investigate the full-regression failures from `source-regression.log`:
   - `tests/test_retrieval_v4.py::test_both_entry_points_use_experimental_policy`
   - `tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build` (cargo/target-lexicon build failure)
   Determine whether each is caused by this patch, pre-existing, or environment/toolchain/network; mark verdict CHANGES_REQUESTED if caused by patch, otherwise document as unrelated/blocked with evidence. Do not make code edits.
6. Verify service restart requirement: inspect current processes/ports; record whether the worker started/restarted the memdio API service and whether a process remains running; if no service remains, state that clearly and whether requirement is met (fix + single-instance verification) or an operational gap.
7. Record changed paths, commands, outputs, hashes/line refs, and explicit APPROVED/CHANGES_REQUESTED.

**Output:** only `plans/review-work-db-lock-fix-s33.md`; report done with verdict/path or blocked with exact predicate.
