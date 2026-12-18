# REVIEW — work-p5-extract-tests-g-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **File identity:** `tests/test_extract.py` = 6,075 B, sha256 `f567bb300b1b76b725babce926b1db48fe4733531779407a887d0aa3276d811d`, tracked-clean. Exact.
- **Count = 11:** AST gives exactly 11 top-level `test_*` functions, at lines 6, 21, 35, 61, 86, 94, 102, 120, 137, 151, 169 with the listed names; `grep -c '^def test_'` = 11; no classes and no parametrize, so collection is 1:1 with functions. Exact.
- **Line numbers and names in the table:** all 11 match the AST exactly.

## Required changes
None. The identity, the count and every listed line/name reproduce exactly.
