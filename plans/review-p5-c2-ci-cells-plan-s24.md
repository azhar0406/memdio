# Review — Phase 5 criterion 13 CI cells plan, session 24

**Verdict: CHANGES_REQUESTED.** The 16-cell matrix and expected evidence names match `parity.yml`, and both evidence paths are currently absent. However, the capture procedure cannot run to completion as written and its final validation does not independently establish the matrix result.

## Required changes

1. **Fix the capture script's blocking shell/Python errors.**
   - Create `/tmp/opencode/c13` before the first `curl -o` writes there.
   - Step 1 (`plans/work-p5-c2-ci-cells-plan-s24.md:40`) runs the JSON response as a Python program. Replace it with JSON parsing that checks `resources.core.remaining` and aborts below the required threshold.
   - Step 7 creates only `phase5-results/ci`, then copies into the nonexistent `phase5-results/ci/$RUN_ID/`; create that run-specific directory before `cp`.
   - Step 8 places the evidence filename after the here-doc terminator, so it is not an argument and `sys.argv[1]` raises `IndexError`. Invoke `python3 - phase5-results/c13-parity-ci-run.json <<'PY' ... PY` (or pass the path normally without stdin script syntax).

2. **Make the evidence validation recompute, rather than assert, the result.** Step 6 hardcodes `validation.matrix_names_ok = True`; Step 8 then trusts that constant and does not compare names with the expected 16-cell set, verify unique names, or check job status/conclusion consistently. Derive all validation fields from the captured jobs, and make final verification independently require the exact 16 names, one successful completed job per cell, the selected run's success, and agreement between primary and raw JSON. Keep the existing Step 5 fail-closed checks, but do not use a hardcoded boolean as evidence.

3. **Correct provenance and unsupported status/retention statements.** `generated_by` names `plans/phase5-ci-capture-recipe.md`, not this procedure; record the actual recipe and command versions used. The claimed latest failed run `49016910869` needs a dated, reproducible API capture or should be labeled unverified/stale. Local files under `phase5-results/` do not acquire a 90-day retention policy from GitHub Actions artifact settings; distinguish workflow artifact retention from repository evidence retention. The next-step commit must remain subject to the repository's user-authorized Git/publishing rules.

## Verified portion

The workflow defines exactly `ubuntu-latest`/`macos-latest` × Python 3.11–3.14 × Rust 0/1 and the job-name pattern used in the plan. `phase5-results/c13-parity-ci-run.json` and `phase5-results/ci/` are absent at review time. No remote workflow was triggered and no source or Git state was modified.
