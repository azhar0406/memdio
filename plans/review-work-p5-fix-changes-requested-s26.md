# Review — P5 C2/C10 CHANGES_REQUESTED fixes (s26)

**Verdict: APPROVED** (re-review: C10 line-range citation fixed)

Both substantive target fixes verify: the C2 evidence has exactly one non-ASCII character (U+2014 on L1) and none in L61–L100; the C10 live `rg` equivalent returns first-match rc 0 with two DSP-only matches, filtered rc 1, unnegated-pipeline rc 1, and negated rc 0. The target text contains those corrected explanations.

## Required change

1. **Correct the second C10 line range in `plans/work-p5-fix-changes-requested-s26.md:15`.** It cites target `:74-76` for the quoted “first grep rc 0 … negated command exit 0” correction, but in the current `plans/work-p5-c10-l1-9-bm-s26.md` that correction spans **`:76-78`** (`:74-75` are the preceding criterion/plan citation). Update the fix report to cite `:76-78` (optionally noting the original pre-edit `:74-75` range). No further target-content change is needed.

## Re-review (dev 9ed88568 fix)

The single required change is resolved. `plans/work-p5-fix-changes-requested-s26.md:15` now cites `:76-78` (with a parenthetical noting the original pre-edit `:74-75`). Live check of `plans/work-p5-c10-l1-9-bm-s26.md:76-78` confirms the corrected "first grep rc 0 … negated command exit 0" text is at those lines, while `:74-75` are the preceding criterion/plan citations. No further change needed.
