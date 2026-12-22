# Review: P5-C13 script draft (session 23)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c13-script-draft-s23.md` against
`plans/phase5-ci-capture-recipe.md` and `plans/phase5-exit-criteria.md` criterion 13.
The draft correctly identifies the required inputs (run id, URL, full SHA, event,
conclusion, 16 unique job names), but the shell/jq draft is not executable and does
not validate step conclusions. Fragments were spot-tested with jq 1.6/bashi locally.

## Required changes / blockers

1. **Broken jq for latest-run selection.**
   `.runs[] | sort_by(.created_at) | reverse | select(...) | first` fails
   (`jq: error: Cannot index number with string "created_at"`, rc 5) because
   `sort_by` runs per run object. Fix:
   `[.runs[] | select(.status=="completed")] | sort_by(.created_at, .id) | reverse | first`.
   Also, the fallback to `.runs[0]` when no successful run exists defeats the
   recipe's fail-closed selection: it then records a failed run instead of exiting
   non-zero (recipe step 2 exits 1 when `conclusion != success`).
2. **Broken / placeholder jq for the jobs extraction.**
   `.jobs[] | select(.id == $id) // empty ? . else []` is a syntax error
   (`jq: 1 compile error`); it compares a job id against a run id; and the next
   block (`jq -n --arg url "$LATEST_HALLOW" ... --arg html_url "$LATEST_HALLOW" ...`)
   ends in a literal `...` placeholder. `LATEST_HALLOW` is populated from
   `head_branch`, so it is not the run URL or html_url.
3. **Invalid bash.** `echo "Rate limit low ... ${RATE | jq -r '.core.reset_time'}"`
   is a bad substitution (`bash: bad substitution`) and aborts under
   `set -euo pipefail`. Use `$(echo "$RATE" | jq -r ...)`.
4. **Evidence JSON cannot be produced as written.** The heredoc embeds comment
   text (`"selection": "$sel",   # pass-selected-run-json variable`), which is not
   valid JSON, and leaves `$sel` undefined. `$EXPECTED_SET_STR` is built with
   `awk '{print $1}'` then `sed`, which yields only the OS column, not the 16 names.
   `tool_versions` interpolates raw command output unquoted. The run object comes
   from a jq filter over `runs.json`, but the `RUN_URL` string is later passed to
   `eval`.
5. **Step 5's final assertion is wrong.** `.validation.all_jobs_success == true`
   is compared against the count `ALL_JOBS_SUCCESS`, and
   `expected_matrix` is compared to a hand-written `("..." ...)` concatenation.
   A test of the comparison form returned false/rc 1 against a matching value
   because `expected_matrix` would be an array while the right side is a string.
6. **Step conclusions are never validated.** Criterion 13's proof needs the
   `Parity pytest` step success in all 16 cells and the red-leg step in its
   designated cell (ubuntu-latest, py3.11, rust=0). The draft never reads
   `jobs[].steps[]` (`name`/`conclusion`), so a green job whose pytest step was
   skipped (`skipped` still leaves a failed-step-less job only if the job
   succeeded) cannot be distinguished, and no red-leg cell check exists. Add:
   every job's `Parity pytest` step conclusion == success, and the
   `Native-required gate (red leg)` step success in exactly the ubuntu/py3.11/rust=0 job
   (HEAD `parity.yml:89,100` names).
7. **Run fields are not actually validated.** `head_branch`, `event`, full 40-char
   `head_sha`, and `html_url` are extracted but never asserted; only the
   conclusion reaches the `validation` block. Assert each explicitly (branch ==
   `phase5-parity`, event in {push, pull_request, workflow_dispatch}, SHA matches
   `^[0-9a-f]{40}$`).
8. **The recipe forbids jq.** `plans/phase5-ci-capture-recipe.md:14` pins
   "No `gh` CLI, no `jq`, no auth token. Only `curl` and `python3`". A jq-based
   draft contradicts the approved recipe unless the operator approves a change;
   otherwise rewrite the checks in python3 (json/re/itertools) as the recipe does.

## Advisory (non-blocking)

- The rate-limit probe reads `.core.*` from `/rate_limit`; the recipe uses
  `.resources.core`. The live payload keeps both, but `.resources.core` is the
  documented path.

## What is correct

- Correctly targets repo/workflow/branch, the 16-cell matrix
  (2 OS × 4 Python × 2 Rust), and the evidence path
  `phase5-results/c13-parity-ci-run.json`.
- Correct job-name pattern and exact-set comparison idea (set equality catches
  duplicate/dropped cells).
- Correct `_meta` intent (commands, tool versions, host OS, UTC timestamp).

Read-only review: only this file was written; no git-mutating command was run.
