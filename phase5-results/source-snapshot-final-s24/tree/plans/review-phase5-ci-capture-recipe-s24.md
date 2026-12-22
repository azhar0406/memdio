# Review - Phase 5 CI capture recipe S24

**Verdict: CHANGES_REQUESTED**
**Reviewed:** `plans/phase5-ci-capture-recipe.md` (untracked draft) against `.github/workflows/parity.yml` (218 lines) and the evidence conventions in `plans/phase5-ci-evidence-plan.md` / `plans/phase5-exit-criteria.md:17`.
**Mode:** read-only; no benchmarks; no repo files changed. Live API GETs (rate_limit, runs, jobs) were made to verify the recipe against real data.

## Verified (matches live sources)

- Job-name format: `name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}` (parity.yml:29); recipe's regex and expected 16-cell set match matrix os/python/rust at L35-37. Live jobs for run 49016910869: 16/16 names exactly match, none malformed, no missing/extra.
- Runs endpoint: `GET .../workflows/parity.yml/runs?branch=phase5-parity` returned total_count 1, single completed run 49016910869 conclusion=failure - matches the recipe's "not run now" note.
- Repo `azhar0406/memdio` matches `git remote -v` origin. Rate-limit is 60/hr unauthenticated (preflight valid).
- Evidence filename `phase5-results/c13-parity-ci-run.json` matches `phase5-ci-evidence-plan.md:36,66` and `phase6-release-checklist.md:77`.
- Workflow job id is `parity` (one job, 16 matrix instances); artifact names `junit-<os>-py<ver>-rust<n>` and `parity-failure-...` (parity.yml:204,214).

## Required changes

1. **Evidence retention contradicts the evidence plan.** Recipe claims parity.yml "must establish" 90-day retention and `phase5-results/ci/<run-id>/` naming (`phase5-ci-evidence-plan.md` §3/§4.3), but parity.yml:208,218 set `retention-days: 7`. Recipe must state the actual 7-day retention as a capture constraint (artifacts may be gone before capture) and flag the 90-day gap as open, not imply it already exists.
2. **The recipe never captures the CI artifacts/logs it maps to.** It only records run + jobs JSON. Evidence plan expects artifact-only `ci/<run-id>/*.log`. Add a step (or explicit "out of scope, owner X") for downloading `junit-*`/`parity-failure-*` artifacts into a non-overwriting `phase5-results/ci/<run-id>/` - otherwise criterion-13 evidence is incomplete.
3. **Header/metadata requirement not met by the JSON shape.** `phase5-ci-evidence-plan.md` requires each evidence file begin with exact command, tool version, host OS, UTC timestamp. The recipe puts these in `_meta`, not a header, and the rerun checklist (`work-p5-rerun-checklist-s23.md:162`) says never put a plain-text header before JSON - use a sidecar. Recipe must specify the sidecar (`.txt`) explicitly and reference it.
4. **`tool_versions` uses `sh("curl --version | head -1")` and `python3 --version` via shell** (Step 5) - with `set -euo pipefail` a missing binary aborts silently after partial writes. Capture versions in Step 0 preflight and fail with a clear message.
5. **`matrix_names_ok: True` is hard-coded** in Step 5 evidence (`validation.matrix_names_ok = True`) rather than derived from Step 4's result. Recompute it in Step 5 (or pass Step 4's exit) so the written JSON cannot claim PASS if Step 4 logic changes.
6. **Step 2 pagination check is weak for runs**: `total_count > len(runs)` only fires when >100; a newer still-running run beyond page 1 would be missed. Minor - note the per_page=100 bound explicitly.

## Not blocking

- Step 0 `datetime.utcfromtimestamp` is deprecated on 3.12+ (warning only).
- `ls phase5-results/ci` absent today - consistent with change 2.

## Conclusion

Recipe is accurate on job/step names, the 16-cell matrix, endpoints, and the evidence filename. It is not yet complete for criterion 13: retention mismatch (7 vs claimed 90 days), missing artifact/log capture, and JSON metadata not in the required header/sidecar form. Changes 1-3 are required before approval.
