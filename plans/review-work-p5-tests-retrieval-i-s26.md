# REVIEW — work-p5-tests-retrieval-i-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **File identity:** `tests/test_retrieval_v4.py` = 233 lines / 9,751 B, sha256 `61bc38298c0210da6488e7eda3dabd2c05891aec31a84e3c1a11e898627a8343`, tracked-clean. Exact.
- **Count = 12:** AST gives exactly 12 top-level `test_*` functions at L30, L60, L69, L83, L97, L109, L122, L138, L148, L171, L195, L216 with the listed names; `grep -c` (anchored and unanchored) = 12. Exact.
- **No test classes:** the only class is `FakeStorage` at L10, a helper. Exact.
- **3 parametrized, 2 cases each:** `:170` `test_unextracted_corpus_falls_back_to_raw_in_both_entry_points` (`v4`, [None, '1']), `:194` `test_retrieval_v4_off_uses_control_recall` (`value`, [None, '0']), `:215` `test_retrieval_v4_off_uses_control_hybrid_search` (`value`, [None, '0']). So 9 plain + 3x2 = 15 collected. Exact.

## Required changes
None. The identity, the function count, the class/parametrization facts and the 15-case expansion all reproduce exactly.
