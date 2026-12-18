# WORK — P5-C13 latest workflow-run status check (s26)

**Task:** query the GitHub Actions API read-only for the latest Parity, Rust and CI run status;
record one summary.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no git mutation; no test, build or benchmark was run. No workflow was re-run,
cancelled, approved or otherwise changed.

**Method:** public GitHub REST API, **GET requests only**, unauthenticated (no token, no secret,
nothing read from `.env` or the environment); `gh` is not installed on this host, so `curl` and
Python `urllib` were used with an `Accept: application/vnd.github+json` header. Scratch API output
was confined to `/tmp/opencode/c13-workflows.json` (outside the repo).

**Query time:** 2026-12-17T13:16:07Z UTC · repo `azhar0406/memdio` · branch `phase5-parity` ·
local HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Unauthenticated rate limit at
the last call: **29 / 60** requests remaining. Public statuses may change after this capture.

## Summary — latest run per workflow

| Workflow | Workflow ID | Runs total | Latest run # | Run ID | Status | Conclusion | Created / Updated (UTC) | Head SHA | URL |
|---|---:|---:|---:|---:|---|---|---|---|---|
| **Parity** | 451454227 | 31 | 31 | 50034004995 | **queued** | none (not yet concluded) | 10:41:32Z / 10:41:32Z | `e1b9066412d4` | <https://github.com/azhar0406/memdio/actions/runs/50034004995> |
| **Rust** | 448439663 | 64 | 64 | 50034005302 | **queued** | none (not yet concluded) | 10:41:32Z / 10:41:32Z | `e1b9066412d4` | <https://github.com/azhar0406/memdio/actions/runs/50034005302> |
| **CI** | 307448051 | 109 | 109 | 50034005090 | **completed** | **failure** | 10:41:32Z / 10:42:18Z | `e1b9066412d4` | <https://github.com/azhar0406/memdio/actions/runs/50034005090> |

All three latest runs were triggered by `push` on branch `phase5-parity` at the same commit
`e1b9066412d4` (local HEAD `e1b9066`) on 2026-12-17T10:41:32Z. The single-run endpoint
(`/actions/runs/{id}`) was re-queried for each latest run and confirmed the statuses above
(Parity/Rust `queued`, CI `completed`/`failure`).

## Detail on the completed results

- **CI latest (run 50034005090):** 3 jobs — `test (3.11)`, `test (3.12)`, `test (3.13)` — all
  `completed` with conclusion `failure`; no passing job in this run.
- **Parity:** the latest run has not concluded. Its most recent *completed* run is #2
  (ID 50010370782, SHA `dfdef82edec0`, created 08:28:19Z, updated 12:36:36Z), conclusion
  **failure**; 16 jobs, of which four macOS cells (py3.11/3.12/3.14 rust=0, py3.14 rust=1) ended
  `cancelled`.
- **Rust:** the latest run has not concluded. Its most recent *completed* run is #41
  (ID 50014301802, SHA `c53a224015aa`, created 08:51:36Z, updated 11:18:26Z), conclusion
  **failure**; 12 jobs, of which `build wheel (maturin, macos-latest, Python 3.11)` was
  `cancelled`.

## Observations (time-scoped)

- At query time the Parity and Rust latest runs had been **queued for ~2h35m** with no conclusion.
  The queue is slow rather than stalled: the last completed Parity run was created 08:28Z but
  updated 12:36Z, and the last completed Rust run 08:51Z → 11:18Z — both eventually concluded as
  failures. A queued status therefore must not be read as a pass.
- No workflow reports a **success** conclusion for commit `e1b9066412d4` at this capture: CI
  failed, and Parity/Rust have not started. This is a status observation only; it does not
  diagnose the failures or assess any criterion's acceptance.
- This check replaces no CI-side verification: criterion 13 (CI parity matrix green) remains
  CI-produced and was not re-executed here.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-run-check-s26.md` | created (this report) |
