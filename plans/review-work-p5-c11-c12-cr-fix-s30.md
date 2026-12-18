# Review — C11/C12 CR fixes (dev 2217a608, s30)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c11-conditional-s26.md` and `plans/work-p5-c12-l91-107-bo-s26.md` against the required changes in `plans/review-work-p5-c11-conditional-s26.md:7-8` and `plans/review-work-p5-c12-l91-107-bo-s26.md:10-12`. Read-only; only this file written.

## C11 (`plans/work-p5-c11-conditional-s26.md`)

Required 1 (review `:7`): at `:19,24,28` stop asserting all C4–C8 evidence is approved / re-issue is the only gap; cite the narrow C7 mapping approval; attribute the exit table's line; address provenance/scope.
- `:19`: now says the exit table's "C4-C8 are now approved … but no review has re-issued C11" statements are "the exit table's own observations, not approvals" with a §3 provenance/scope caveat. ✓
- `:24`: cites the narrow C7 approval verbatim (`review-p5-c7-mapping-verify-s23.md:3-4`), the prior review's final-state requirement (`review-p5-c10-c11-status-recheck-fix-s24.md:11-13`) and `work-p5-c11-test-evidence-s24.md:169-180`; attributes the "PASS (local)" line to the exit table; concludes missing = final-state C4–C8 + G6 evidence **and** a re-issuing review. ✓ Live: `review-p5-c7-mapping-verify-s23.md:3-4` reads "APPROVED for the narrow collection, selector, naming, and provenance verification… not approval of Phase 5 criterion 7".
- `:28`: "closure requires final-state C4–C8 evidence, re-dated G6 grep captures, and a fresh re-issuing review — re-issuance alone is not the only missing condition". ✓

Required 2 (review `:8`): reconcile the handoff.
- `:32`: states the assigned deliverable is the C11 report and that the submitted summary/detail named an unrelated snapshot-pairing fix, superseded by the reconciliation; lists actual findings. ✓

## C12 (`plans/work-p5-c12-l91-107-bo-s26.md`)

Required (review `:10-12`): at `:37` change `L101` → `L103`.
- `:37` now reads "L91, L94, L98, L103 are a single `#`; L93 has two spaces before `(exit 0)`. All lines end with a single LF." ✓
- Live check of `phase5-results/c12-rust-verification-loop.txt:91-103`: single-`#` lines are exactly L91, L94, L98, L103; L101 is `# PREVIOUS CANONICAL FILE: phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt`. ✓
- The quotation itself was already correct (the review said it needs no change) and is unchanged.
