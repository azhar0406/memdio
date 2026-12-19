# Task: fix memdio API SQLite "database is locked" concurrency + stale process

**User request (Session 33, urgent):** Fix the memdio database locked issue. Kill the process holding the lock, restart the service, and add protection so the API server runs only one instance at a time while serving multiple concurrent API connections safely.

## Scope
- Work in `/home/node/work/memdio` only; do not touch Phase 5/6 gate evidence, plans unrelated to this task, or protected remotes.
- Implement the patch in the existing memdio codebase — the current Python implementation (`memdio/`) and/or existing Rust implementation (`memdio-rs/`, `memdio_rs/`) where that API/database layer actually lives. Do not create a standalone toy/wrapper patch: the change must be wired into the existing implementation. If both stacks expose this API/storage behavior, implement equivalent protection in both or report the exact scope and why.
- Investigate the live API service process and SQLite database lock condition first. Record process ids, command lines, listening ports/sockets, DB path, and lock/journal/WAL files before any kill.
- Kill only the stale/duplicate memdio API process that holds the database lock or violates single-instance ownership. Do not kill unrelated processes, CAO supervisor/worker terminals, or benchmark processes.
- Restart the API service correctly as a single instance after the fix.
- Implement cross-process single-instance startup protection for the API server (so a second API server process cannot run concurrently) AND make multiple concurrent API connections/requests safe against SQLite locking (proper connection handling/timeouts/busy handling; WAL where appropriate; avoid long-held write locks). Keep existing API behavior and tests intact.
- Do not use destructive DB deletion; preserve user data. If corruption/migration is suspected, report rather than delete data.
- Update only the source files needed plus a concise implementation report; no README/plans churn.

## Acceptance checks / verification
1. Targeted tests for concurrent API access and single-instance lock behavior pass.
2. Regression test suite passes (`python3 -m pytest -q` or project-equivalent documented command).
3. Live verification: start restarted service once; concurrently issue multiple API requests; confirm no `database is locked` errors and all succeed; attempt starting a second API server instance and confirm it refuses/ exits cleanly with a clear message instead of opening the DB concurrently.
4. Record before/after process evidence, exact commands, test output paths, and changed files in `plans/work-db-lock-fix-s33-report.md`.

**Output files:** source changes + `plans/work-db-lock-fix-s33-report.md`.
**Acceptance:** tests pass; live concurrent requests succeed; second instance blocked; process restarted; report has commands/evidence. Report done with summary, changed paths, and verification command output, or blocked with exact blocker.
