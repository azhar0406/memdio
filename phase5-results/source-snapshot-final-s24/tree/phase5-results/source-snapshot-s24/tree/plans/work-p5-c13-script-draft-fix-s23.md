# Work fix report: Phase 5 C13 script draft correction S23

**Date:** 2026-12-17 UTC  
**Task:** Address all required changes in `plans/review-p5-c13-script-draft-s23.md` by editing `plans/work-p5-c13-script-draft-s23.md` only (plus this report). No live network calls, no source edits, and no git-mutating commands were performed.

## Changes made to `plans/work-p5-c13-script-draft-s23.md`

1. **Removed jq and all invalid jq fragments.** The script now uses only `curl` and `python3` stdlib (`json`, `re`, `itertools`, `platform`, `subprocess`, `datetime`), matching `plans/phase5-ci-capture-recipe.md:14`. Deleted the broken `sort_by` filter, failed-run fallback, invalid jobs jq expression, literal `...`, and unused `LATEST_HALLOW` placeholder.
2. **Fail-closed latest-completed-run selection.** Python selects completed runs sorted by `(created_at, id)` descending, then requires `status == completed`, `head_branch == phase5-parity`, `conclusion == success`, full 40-character lowercase `head_sha`, allowed `event`, and valid `html_url`. There is no fallback to a failed or older run; any mismatch exits non-zero before evidence is written.
3. **Fixed rate-limit handling.** Uses `.resources.core` from `/rate_limit` and prints the reset timestamp via a proper Python datetime conversion; removed the invalid `${RATE | ...}` bash substitution.
4. **Fixed evidence JSON generation.** Removed all shell heredoc interpolation/comments; Python builds the object with `json.dump` (valid JSON, quoted tool versions, proper list for `expected_matrix`, no undefined `$sel`), records the three exact GET commands, and writes only a candidate file.
5. **Added step-conclusion checks.** Validates `jobs[].steps[]` so all 16 jobs have exactly one `Parity pytest` step with `conclusion == success`, and `Native-required gate (red leg)` has `success` only in `ubuntu-latest py3.11 rust=0` (absent or `skipped` elsewhere). The same checks are repeated when re-reading saved evidence.
6. **Validated run identity fields explicitly.** Asserts and records `head_branch`, allowed `event` (`push`, `pull_request`, `workflow_dispatch`), 40-character `head_sha`, and `html_url`; all validation flags are computed from the actual payload rather than hard-coded.
7. **Fixed final assertion and publish path.** Step 6 re-reads the candidate JSON and asserts all required booleans are literally `True`, `job_count == 16`, `len(jobs) == 16`, `expected_matrix` equals the pinned 16-cell list, run/selection identities match, and saved jobs/steps pass. Only after that does `mv` publish `phase5-results/c13-parity-ci-run.json`; failures leave no final evidence file.
8. **Removed remaining placeholder syntax.** No `<selected_run_id>`, `...`, `$sel`, `eval`, or divider substitutions remain in the script.

## Validation performed (offline only)

- Extracted the fenced bash block to `/tmp/opencode/c13-capture.sh`; `bash -n /tmp/opencode/c13-capture.sh` exited 0.
- Extracted script code block contains **0** `jq` occurrences, **0** `eval` occurrences, **0** `LATEST_HALLOW`, and **0** lines ending in `...`.
- Offline stub-curl test with a synthetic all-success 16-job fixture produced candidate and final evidence in `/tmp/opencode/c13-test-script/phase5-results/`; all validation booleans were `true`, `jobs len=16`, `expected_matrix len=16`, and `red_leg_success_jobs == ["ubuntu-latest py3.11 rust=0"]`.
- Offline negative test with newest completed run `conclusion=failure` exited 1 (`FAIL: latest completed run conclusion=failure ... no fallback`) and left no output file.
- Offline negative test with one job's `Parity pytest` conclusion set to `skipped` exited 1 and left no output file.
- No live GitHub API calls were made; no evidence file was created in the repository; only `plans/work-p5-c13-script-draft-s23.md` and this report were written (plus temporary files under `/tmp/opencode/`).
