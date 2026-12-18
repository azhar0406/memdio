# Review — Open CR inventory s26/s27 (dev 2217a608, s30)

**Verdict: APPROVED**

Reviewed `plans/work-p5-open-cr-inventory-s30.md` against the 6 source review files. Read-only; only this file written.

## Live evidence

All 6 entries verified. Each review file exists and its `:3` line reads `**Verdict: CHANGES_REQUESTED**`:

| # | Review file | Verdict | Target | Required change cited | Live check |
|---|---|---|---|---|---|
| 1 | `review-work-p5-c2-l61-100-bo-s26.md` | CR (:3) | `work-p5-c2-l61-100-bo-s26.md` (:5) | ASCII claim at `:21`,`:122` (:11-15) | L1 holds U+2014 (`cat -A` shows `M-bM-^@M-^T`); target exists |
| 2 | `review-work-p5-c8-red-l61-120-bo-s26.md` | CR (:3) | `work-p5-c8-red-l61-120-bo-s26.md` (:1) | empty-line census, add L102 (:15) | `phase5-results/c8-red-leg-scratch-venv.txt:102` is empty (len 1 = newline); target exists |
| 3 | `review-work-p5-c10-l1-9-bm-s26.md` | CR (:3) | `work-p5-c10-l1-9-bm-s26.md` (:7) | distinguish first grep vs filtered pipeline (:7) | target exists |
| 4 | `review-work-p5-c11-conditional-s26.md` | CR (:3) | `work-p5-c11-conditional-s26.md` (:7) | two items (:7, :8) | target exists |
| 5 | `review-work-p5-c12-l91-107-bo-s26.md` | CR (:3) | `work-p5-c12-l91-107-bo-s26.md` (:5) | separator `L101`→`L103` (:10-12) | target exists |
| 6 | `review-work-p5-c14-l221-275-bl-s26.md` | CR (:3) | `work-p5-c14-l221-275-bl-s26.md` (:5) | census path add `work-` (:11-13) | cited `plans/review-p5-c14-fixture-census-s25.md` absent; intended `plans/review-work-p5-c14-fixture-census-s25.md` present |

Each entry's verdict, target, and one-line required change with `review:line` provenance matches the source file's actual text.

## Read-only scope

`git status` shows the inventory as the only new file (`?? plans/work-p5-open-cr-inventory-s30.md`); the other modified tracked files pre-date this task. No fixes applied.

## Non-blocking note

The summary says "37 lines"; live `wc -l` is 40. Cosmetic summary-count drift only; the inventory content itself is complete and correct.
