# REVIEW - work-p5-c6-approval-status-fix-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Prior review state:** `review-work-p5-c6-approval-status-s26.md` is CHANGES_REQUESTED; the original `work-p5-c6-approval-status-s26.md` has mtime 14:14:26Z. Exact.
- **Criterion facts:** criterion 6 is at `phase5-exit-criteria.md:10` and is local-only; `INDEX.md:16` still marks the 16-cell matrix PENDING; only `c6-loader-pipeline-parity-s24.txt` exists under `c6*`; `work-p5-c6-matrix-s26.md` reports 0/16. Exact.
- **Evidence identity:** 1,895 B / `f157e654...c08c0` / blob `cbcc1814...`, tracked-clean. Exact.
- **Exit verifier now reviewed:** `review-work-p5-c6-exit-verify-s26.md` exists (15:57:11Z) with APPROVED, so the 14:14Z "no matching review" statement is indeed outdated. Exact.
- **Cited verdicts and mtimes:** testcount-verify CHANGES (14:25:32Z), matrix CHANGES (15:31:48Z), evidence-exist APPROVED (15:36:36Z), files CHANGES (14:13:04Z), loader-parity-s25 APPROVED, s24 evidence APPROVED, s23 APPROVED. Exact.
- **Stale-length detail:** `tests/test_loader_pipeline_parity.py` is 485 lines, and `work-p5-c6-testcount-s26.md:113,134` cite 465. Exact.

## Required changes
1. **The review count is wrong.** The report says (twice) that **four** later C6-specific reviews postdate 14:14Z. Live `plans/` contains at least **six** C6-specific reviews after that time: the four listed **plus** `review-work-p5-c6-loader-content-s26.md` (15:07:57Z, APPROVED) and `review-work-p5-c6-loader-header-s26.md` (15:19:04Z, APPROVED) - and `review-work-p5-c2-c6-test-hashes-s26.md` (14:47:00Z, CHANGES_REQUESTED) if C2/C6 counts. The "four" set omits two APPROVED C6 reviews; correct the count and add the missing rows (or state and justify the exclusion filter).
2. **The retained table is not "verbatim".** The report says the 14:14Z verdict table is "retained verbatim", but the `review-work-p5-c6-files-s26.md` row now reads `... inventory report (as of 14:14Z). It requires ...`, inserting `(as of 14:14Z)` into the original text. Either restore the exact original line or label the edit.
3. **The quoted 14:14Z statement is truncated without an ellipsis.** The blockquote ends at "Do not describe that verification as independently approved." but the original sentence continues: "Phase 6 reviews named `review-phase6-c6-*` concern Phase 6 checker/checklist/matrix work, not this Phase 5 Criterion 6 approval." Complete the quote or mark the omission.

## Why changes
The status facts reproduce, but the central "latest review verdicts" claim undercounts the review set by omitting two APPROVED C6 reviews, and two quoted passages are presented as verbatim while being altered and truncated.
