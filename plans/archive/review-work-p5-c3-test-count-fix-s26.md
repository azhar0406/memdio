# REVIEW - work-p5-c3-test-count-fix-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **The correction:** the test module is 436 lines / 17,529 B, sha256 `1b7c3a75...5379`, MD5 `83800e1f...f0fc`, blob `ad877012...5a21`, mode 644, birth 2026-12-16T18:50:04Z / mtime 18:55:18.595Z, newline-terminated, tracked-clean. Exact.
- **The 3-line diff:** a `difflib` comparison of the revised body against `work-p5-c3-test-count-s26.md` yields exactly :118, :211 and :220 (425 -> 436), nothing else; the body has 0 occurrences of 425 and 3 of 436. Exact.
- **Test count and line numbers:** 11 top-level `def test_` functions at 247/257/271/284/300/322/344/364/379/405/420 with the listed signatures/fixtures, and all four on-disk copies of the module are identical (436 L / 17,529 B / `1b7c3a75`). Exact.
- **Criterion and run citations:** exit-criteria :7 is criterion 3 with the stated proof command and Local-only tag; c3 evidence L68 is `11 passed in 1.29s`. Exact.
- **Other cross-record rows:** test-lines :9, final-approval :219-223, criteria-exact :35, c15-file-ls :33 and approval-status :183 all carry the 436 L / 17,529 B figure as cited. Exact.

## Required changes
1. **The Git history is misstated.** Section 2 says "single add `dfdef82`" (and "its only commit is `dfdef82`"). Live, two commits touch the path: `aa45cb3` ("test(parity): Python three-way parity...") is the add (+439 lines) and `dfdef82` only deletes 3 lines. State both, or say the file is tracked-clean at HEAD with `dfdef82` as its most recent commit.
2. **One cross-check citation does not resolve.** The table cites `review-work-p5-c3-test-exist-s26.md:19` for "exists; 436 lines / 17,529 B / sha". That file has 21 lines and :19 is empty; the existence / 436 / 17,529 / sha statements are at :9-:11. Fix the line reference.

## Notes
- "No record states any value other than 436 lines / 17,529 bytes ... so the corrected figure is the only one in circulation" is contradicted by the unchanged baseline it corrects: `work-p5-c3-test-count-s26.md` still says 425 lines three times (deliberately not edited). Qualify it as "no record other than the superseded original".
- `review-work-p5-c3-test-exist-s26.md` is itself CHANGES_REQUESTED (wrong mtime date), so it is a weak "identical" attestation even where the numbers agree.

## Why changes
The line-count correction, the diff and every 436-related measurement reproduce exactly, but the Git provenance claims are wrong and one cited line reference is empty.
