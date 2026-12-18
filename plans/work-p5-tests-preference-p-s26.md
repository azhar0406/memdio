# P5 Tests Preference P (s26)

**Task:** Count test functions in `tests/test_preference.py` live and record the file size, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:30:54Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_preference.py` — **11,397 bytes**, SHA-256 `aba524ae8a944f5c753d57d48dea360eef1bd61005e12967e5aee9ef7a4403f6`, tracked and unmodified.

## Test function count

**23** `def test_` functions (`grep -c '^def test_'`); no test classes, no async tests.

| # | Line | Test |
|---:|---:|---|
| 1 | 17 | `test_extract_preferences_uses_user_turns_only` |
| 2 | 26 | `test_extract_marks_negative_polarity` |
| 3 | 33 | `test_dedupe_drops_repeated_statements` |
| 4 | 45 | `test_select_relevant_filters_off_topic_preference` |
| 5 | 55 | `test_select_relevant_keeps_on_topic_preference` |
| 6 | 64 | `test_select_relevant_no_overlap_returns_empty` |
| 7 | 69 | `test_extract_common_negated_preferences` |
| 8 | 94 | `test_extract_negative_fan_and_into_forms` |
| 9 | 100 | `test_extract_stacked_adverbs` |
| 10 | 111 | `test_conflict_resolution_removes_all_older_conflicts` |
| 11 | 127 | `test_extract_splits_contrastive_clauses` |
| 12 | 136 | `test_extract_joins_multiline_user_statement` |
| 13 | 146 | `test_extract_ignores_quoted_and_third_party_speech` |
| 14 | 156 | `test_extract_keeps_embedded_newline_in_user_turn` |
| 15 | 166 | `test_conflict_resolution_keeps_distinct_preferences_sharing_broad_topic` |
| 16 | 186 | `test_conflict_resolution_matches_plural_topics` |
| 17 | 208 | `test_conflicting_preference_resolves_to_later_statement` |
| 18 | 230 | `test_render_uses_neutral_framing_and_provenance` |
| 19 | 254 | `test_save_and_load_requires_flag` |
| 20 | 292 | `test_ingest_writes_preference_sidecar_only_when_enabled` |
| 21 | 306 | `test_answer_prompt_uses_profile_only_for_preference_questions` |
| 22 | 330 | `test_answer_prompt_is_unchanged_without_profile` |
| 23 | 341 | `test_enabled_reads_flag` |

## Collection count (28)

`MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q --collect-only tests/test_preference.py` → **28 tests collected** (exit 0). The difference from 23 is parametrization:

- L85 `@pytest.mark.parametrize("statement", [...4 cases...])` on `test_extract_negative_fan_and_into_forms` (L94) → 4 items;
- L340 `@pytest.mark.parametrize("flag, expected", [(None, False), ("0", False), ("1", True)])` on `test_enabled_reads_flag` (L341) → 3 items.

So 21 single tests + 4 + 3 = 28 collected items from 23 test functions.

## Verdict

Confirmed: 23 test functions (28 collected items with parametrization) in an 11,397-byte file.
