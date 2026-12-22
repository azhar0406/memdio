# P5-TESTS-exhaustive_search-H-S26 — count tests and size of `tests/test_exhaustive_search.py`

**Task:** count test functions in `tests/test_exhaustive_search.py` live and record the file size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark or test run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `tests/test_exhaustive_search.py` |
| Size / lines | 6,463 B / 164 lines |
| SHA-256 | `37767d50530566ee40859422c8b8363868661b71c677d9e366339b118dd24cb7` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Count

**14 test functions** (all module-level `def test_*()`; no test classes). Two are parametrized, so the collected node count is larger:

| # | Line | Test | Parametrization |
|---:|---:|---|---|
| 1 | 32 | `test_needs_exhaustive` | 7 cases (L23-30) |
| 2 | 36 | `test_content_keywords_filter_stopwords` | — |
| 3 | 42 | `test_content_keywords_deduped_and_capped` | — |
| 4 | 78 | `test_exhaustive_off_by_default` | — |
| 5 | 86 | `test_routed_search_without_facts_falls_back_to_raw` | 2 cases (L85) |
| 6 | 92 | `test_exhaustive_unions_facts_and_raw` | — |
| 7 | 104 | `test_exhaustive_respects_raw_cap` | — |
| 8 | 113 | `test_exhaustive_not_triggered_for_detail` | — |
| 9 | 122 | `test_format_context_chronological_when_flagged` | — |
| 10 | 132 | `test_format_context_order_preserved_without_flag` | — |
| 11 | 141 | `test_env_int_defaults_when_unset` | — |
| 12 | 146 | `test_env_int_parses_valid_value` | — |
| 13 | 151 | `test_env_int_falls_back_on_malformed_value` | — |
| 14 | 157 | `test_exhaustive_respects_max_items_via_env` | — |

`FakeStorage` (L50) is a helper class, not a test class. `@pytest.fixture(autouse=True)` is at L14.

## Result

6,463 B, 164 lines, 14 test functions (12 plain + 2 parametrized: 7 and 2 cases → 21 collected tests if expanded).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-exhaustive_search-h-s26.md` | created (this report) |
