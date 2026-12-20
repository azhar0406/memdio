# Task: finish the memdio API database-locked fix and record verification

**Context:** The in-progress DB lock fix already changed existing Python implementation files (`memdio/api/lock.py`, `memdio/api/server.py`, `memdio/core/storage.py`, `memdio/cli/main.py`) and added tests (`tests/test_api_lock.py`, updates to `tests/test_api.py`, `tests/test_storage.py`, `tests/test_cli.py`). The last targeted pytest run showed a failure and manual concurrency log showed `sqlite3.OperationalError: table memories already exists`. No report exists and live API process/restart verification is not recorded.

**Goal:** Finish/fix the existing patch in place (Python; also verify whether the Rust implementation shares this API/storage path and disclose scope; read `/home/node/work/memdio/rust-ai-tooling.md` first if touching Rust). Do not create a standalone wrapper.

**Requirements:**
1. Reproduce and fix the remaining failures in the targeted tests and concurrent API access; ensure SQLite connection/locking behavior safely supports multiple concurrent API connections with no `database is locked` and no duplicate table-init race (`memories already exists`).
2. Ensure single-instance API server startup protection works cross-process (second server instance exits/refuses cleanly; first stays running), and provide safe connection handling/WAL/busy handling for concurrent requests.
3. Live operations: inspect running processes/ports/DB-lock owners; kill only stale/duplicate memdio API process(es) holding the lock (never unrelated processes/CAO workers); restart the memdio API service as a single instance after the fix. Record before/after PIDs, commands, listening port/health check; if no API service is running in this environment, state that clearly and still show the single-instance start/refusal verification using the actual CLI/server entrypoint.
4. Run targeted tests (`tests/test_api_lock.py`, `tests/test_api.py`, `tests/test_storage.py`, `tests/test_cli.py`) and broader regression tests that are practical; record results paths and summary. Do not leave a hung pytest process.
5. Write `plans/work-db-lock-fix-s33-report.md` with changed existing files, root cause, restart/live verification evidence, test results, and limitations.

**Acceptance:** targeted tests pass; concurrent API requests succeed without `database is locked`/duplicate-table errors; second API server instance refuses cleanly; service restarted (or explained if absent); report includes commands/results/hashes and changed paths. Report done/blocked with exact detail.
