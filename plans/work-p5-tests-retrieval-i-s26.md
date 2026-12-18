# P5-TESTS-RETRIEVAL-I-S26 — count tests and size of `tests/test_retrieval_v4.py`

**Task:** count test functions in `tests/test_retrieval_v4.py` live and record the file size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark or test run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `tests/test_retrieval_v4.py` |
| Size / lines | 9,751 B / 233 lines |
| SHA-256 | `61bc38298c0210da6488e7eda3dabd2c05891aec31a84e3c1a11e898627a8343` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Count

**12 test functions**, all module-level `def test_*()`; no test classes. Three are parametrized:

| # | Line | Test | Parametrization |
|---:|---:|---|---|
| 1 | 30 | `test_gate_off_flag_zero_behaves_like_unset` | — |
| 2 | 60 | `test_private_fts_finds_facts_beyond_first_100_without_raw_starvation` | — |
| 3 | 69 | `test_real_external_content_fts_and_entry_points` | — |
| 4 | 83 | `test_semantic_tags_resolved_and_detail_quota_survives_relations` | — |
| 5 | 97 | `test_exhaustive_preserves_raw_after_fact_budget` | — |
| 6 | 109 | `test_vector_overfetch_excludes_unresolvable_ids_and_finds_raw` | — |
| 7 | 122 | `test_short_vector_page_does_not_hide_later_raw_evidence` | — |
| 8 | 138 | `test_recency_only_boosts_relevant_explicit_updates` | — |
| 9 | 148 | `test_both_entry_points_use_experimental_policy` | — |
| 10 | 171 | `test_unextracted_corpus_falls_back_to_raw_in_both_entry_points` | 2 cases (L170) |
| 11 | 195 | `test_retrieval_v4_off_uses_control_recall` | 2 cases (L194) |
| 12 | 216 | `test_retrieval_v4_off_uses_control_hybrid_search` | 2 cases (L215) |

`FakeStorage` (L10) is a helper class, not a test class.

## Result

9,751 B, 233 lines, 12 test functions (9 plain + 3 parametrized with 2 cases each → 15 collected tests if expanded).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-retrieval-i-s26.md` | created (this report) |
