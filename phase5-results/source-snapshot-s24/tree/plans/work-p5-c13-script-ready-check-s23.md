# P5-C13 Script Ready-Check Report (session 23)

**Date:** 2026-12-17 · **Mode:** READ-ONLY verification.
**Purpose:** Verify that the fix draft `plans/work-p5-c13-script-draft-fix-s23.md` addresses all blockers identified in `plans/review-p5-c13-script-draft-s23.md`.

---

## 1. Fix Draft Verification
- **Check for `plans/work-p5-c13-script-draft-fix-s23.md`:** **NOT FOUND.**
- **Result:** The promised fix draft is absent from the repository.

## 2. Pending Blockers Analysis
Because no fix draft was provided, the following critical blockers from `plans/review-p5-c13-script-draft-s23.md` remain unresolved:

### P0: Execution Failures & Syntax Errors
- **JQ Selection Logic:** Broken `sort_by` / `reverse` / `first` chain for latest run.
- **Job Extraction:** Syntax errors in `jq` filters and literal `...` placeholders in script.
- **Bash Syntax:** Invalid variable substitution `${RATE | jq ...}` which aborts under `set -euo pipefail`.
- **JSON Validity:** Evidence JSON draft contains inline comments and undefined variables, making it invalid.

### P1: Logic & Criterion Compliance
- **Type Mismatch:** Comparing an array (`expected_matrix`) to a string concatenation in Step 5.
- **Missing Proof (Criterion 13):** 
  - No validation of `Parity pytest` step conclusions in the 16 cells.
  - No validation of the "red leg" (`rust=0`) success in the specific ubuntu-latest/py3.11 cell.
- **Field Validation:** `head_branch`, `event`, `head_sha` are extracted but not asserted.
- **Recipe Violation:** Script uses `jq` despite the `plans/phase5-ci-capture-recipe.md` prohibition ("No `gh` CLI, no `jq`... rewrite the checks in python3").

---

## 3. Final Conclusion

**Verdict: NOT READY**

The script is not ready for execution. No fix draft was provided to address the 8 major blockers identified during the review. The current draft is non-executable, violates the approved capture recipe, and fails to provide the proof required by Criterion 13.

**Required Action:** 
1. Author `plans/work-p5-c13-script-draft-fix-s23.md`.
2. Rewrite the `jq` logic in `python3` as required by the recipe.
3. Implement explicit validation for the 16-cell matrix conclusions and the red-leg gate.
