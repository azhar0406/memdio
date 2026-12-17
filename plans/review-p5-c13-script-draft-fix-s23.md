# Review: P5-C13 script draft fix (session 23)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c13-script-draft-fix-s23.md` and the updated
`plans/work-p5-c13-script-draft-s23.md` against all blockers in
`plans/review-p5-c13-script-draft-s23.md` and `plans/phase5-ci-capture-recipe.md`.
The fenced bash block was extracted and statically verified.

## Blocker resolution

1. **Removed jq and broken fragments:** the extracted script has 0 `jq`, 0 `eval`,
   0 `...` ellipsis, 0 `LATEST_HALLOW` occurrences. Uses only `curl` + python3
   stdlib (json, re, itertools, platform, subprocess, datetime), matching recipe L14.
2. **Fail-closed latest-run selection:** Python selects completed runs by
   `(created_at, id)` descending; requires `status==completed`,
   `head_branch==phase5-parity`, `conclusion==success`; no fallback to a failed
   or older run. Mismatch exits 1 before evidence is written.
3. **Rate-limit handling:** reads `.resources.core` (the documented path), prints
   reset time via Python datetime; the invalid `${RATE | jq}` bash substitution is gone.
4. **Evidence JSON:** built with `json.dump` (no shell heredoc interpolation);
   `tool_versions` are strings; `expected_matrix` is a list; no undefined `$sel`.
   Written as a candidate file first.
5. **Step-conclusion checks (the missing requirement):** validates
   `jobs[].steps[]` so every job has exactly one `Parity pytest` with
   `conclusion==success`; `Native-required gate (red leg)` must be `success` only
   in `ubuntu-latest py3.11 rust=0` and absent or `skipped` in all other 15 jobs.
   Both checks are repeated when re-reading the saved evidence (step 6).
6. **Run identity:** `head_branch`, `event` (in {push, pull_request,
   workflow_dispatch}), 40-char `head_sha`, and `html_url` are asserted from the
   payload, not hard-coded.
7. **Publish gate:** step 6 re-reads the candidate, asserts all required
   booleans are literally `True`, `job_count==16`, `len(jobs)==16`,
   `expected_matrix` equals the pinned 16-cell list, run/selection identity match.
   Only after all pass does `mv` publish the final file; failures leave no evidence.

## Static verification

- `bash -n` on the extracted script: exit 0.
- Grep counts: jq=0, eval=0, ellipsis=0; `Parity pytest`=4, `Native-required`=12,
  `resources` core=1, `json.dump`=2.

The script now conforms to the approved recipe's toolchain constraint and closes
every blocker the review identified.

Read-only review: only this file was written.
