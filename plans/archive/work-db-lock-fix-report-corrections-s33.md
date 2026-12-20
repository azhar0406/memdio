# Task: correct the DB-lock fix report (review CHANGES_REQUESTED)

Reviewer `a8530a6b` reviewed the DB-lock fix (`plans/review-work-db-lock-fix-s33.md`): implementation behavior is approved, but the report `plans/work-db-lock-fix-s33-report.md` needs two corrections. No source-code change is needed unless these corrections expose a new defect.

Required:
1. **Redact the verification credential.** Remove the raw `memdio_...` API key from `plans/work-db-lock-fix-s33-report.md` (currently around line 116). Replace it with a redacted placeholder (e.g. `memdio_<redacted> -> alice`). Never repeat its value in the report, logs, or your reply. Also revoke/neutralize that verification credential if it remains usable: remove that test key entry from `/tmp/mdlive5/data/api_keys.json` (or delete the disposable `/tmp/mdlive5` verification data if it holds only test data), confirm no test service using it still runs, and record what you did without printing the key.
2. **Replace stale verification claims.** The report still cites the old `407 passed / 11 failed` tally/exclusions and live PID 7364/port 8151. Update it to the final results:
   - Final regression: `PATH="$PWD/.venv/bin:$PATH" TMPDIR=/home/node/tmp/opencode/memdio-db-lock-s33/tmp .venv/bin/python -m pytest -q tests` -> **492 passed, 2 skipped**; log `/home/node/tmp/opencode/memdio-db-lock-s33/logs/source-regression-final-3.log`.
   - Final live service: PID 28277 on 127.0.0.1:8000, `/health` ok; concurrent evidence 16/16 HTTP-200 writes and 16/16 HTTP-200 reads; second real CLI invocation exited 3 and did not open port 8001; cite `/home/node/tmp/opencode/memdio-db-lock-s33/logs/live-final-evidence.log`, `live-concurrent-final-2.log`, `live-second-final-2.log`.
   - Remove or clearly mark as superseded any stale tally/PID/port text so the report describes the final tree and service.

Acceptance:
- `plans/work-db-lock-fix-s33-report.md` contains no raw API key (`rg -n 'memdio_[A-Za-z0-9_-]{16,}' plans/work-db-lock-fix-s33-report.md` returns 0 matches) and no stale "407 passed / 11 failed", PID 7364, or port 8151 claims for the final state.
- Report includes the final 492 passed/2 skipped command+log and the final live PID 28277/port 8000 evidence.
- Credential neutralization stated in the report (what was revoked/removed, no secret value).
- Reply with done/blocked and the changed file path; do not print the key value.
