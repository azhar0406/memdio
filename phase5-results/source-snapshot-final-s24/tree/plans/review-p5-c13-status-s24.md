# Review — Phase 5 C13 CI status recheck, session 24

**Verdict: CHANGES_REQUESTED.** The GitHub run/job facts and identifiers are accurate and independently reproducible, but the assigned criterion-13 disposition is missing from the report. The command transcript also omits the setup needed to rerun it in a clean scratch directory.

## Required changes

1. **Add an explicit, evidence-based criterion 13 conclusion.** `plans/work-p5-c13-status-s24.md` ends after API notes without saying `BLOCKED`, evaluating the exit criterion, or checking its required evidence files. State that criterion 13 remains **BLOCKED / NOT GREEN**: the latest `parity.yml` run `49016910869` at remote head `8a16badee49ac874dcc51eecb162cc4f638e57c5` has conclusion `failure`, with all 16 matrix jobs failing step 9 (`Golden vector check`). Confirm and record the status of `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/<run-id>/matrix-jobs.json` (both evidence locations are absent at review time). Do not generate a green-c13 evidence JSON from this failed run. Promotion requires a later completed successful branch run, all exact 16 unique matrix jobs successful, and validated captured evidence. Keep the existing caveat that the old `rust.yml` success does not validate the differing local HEAD.

2. **Make the exact command transcript self-contained and fail-closed.** Before the first `curl -o /tmp/opencode/p5c13/...`, include `mkdir -p /tmp/opencode/p5c13` (or record the actual setup command used); otherwise the shown commands fail in a clean environment. Preserve the HTTP-status checks and reject non-200/API-error responses before deriving conclusions. Keep the raw responses with the report or record enough immutable response metadata/hashes to audit the quoted tables after `/tmp` is cleaned.

## Independently verified

Fresh unauthenticated GitHub API reads reproduced the remote branch SHA, all three run IDs/SHAs/conclusions/timestamps, every listed job ID/name/conclusion, 16/16 parity failures at step 9, 3/3 CI failures at step 5 (`Ruff`), and 12 successful Rust jobs with no failed steps. Job counts equal `total_count`. No workflow was triggered and no Git state or source file was modified.

Memory search worked, but `memdio decode d5a418a2-698f-416b-96ca-74881e475bf9` failed with a CRC mismatch; the review continued from the repository and fresh API evidence.
