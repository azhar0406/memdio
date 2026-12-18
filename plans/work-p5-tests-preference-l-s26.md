# P5-TESTS-PREFERENCE-L-S26 — count tests and size of `tests/test_preference.py`

**Task:** count test functions in `tests/test_preference.py` live and record the file size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark or test run.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `tests/test_preference.py` |
| Size / lines | 11,397 B / 346 lines |
| SHA-256 | `aba524ae8a944f5c753d57d48dea360eef1bd61005e12967e5aee9ef7a4403f6` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Count

**23 test functions**, all module-level `def test_*()`; no test classes. Two are parametrized:

| # | Line | Test | Parametrization |
|---:|---:|---|---|
| 1 | 17 | `test_extract_preferences_uses_user_turns_only` | — |
| 2 | 26 | `test_extract_marks_negative_polarity` | — |
| 3 | 33 | `test_dedupe_drops_repeated_statements` | — |
| 4 | 45 | `test_select_relevant_filters_off_topic_preference` | — |
| 5 | 55 | `test_select_relevant_keeps_on_topic_preference` | — |
| 6 | 64 | `test_select_relevant_no_overlap_returns_empty` | — |
| 7 | 69 | `test_extract_common_negated_preferences` | — |
| 8 | 94 | `test_extract_negative_fan_and_into_forms` | 4 cases (L85-93) |
| 9 | 100 | `test_extract_stacked_adverbs` | — |
| 10 | 111 | `test_conflict_resolution_removes_all_older_conflicts` | — |
| 11 | 127 | `test_extract_splits_contrastive_clauses` | — |
| 12 | 136 | `test_extract_joins_multiline_user_statement` | — |
| 13 | 146 | `test_extract_ignores_quoted_and_third_party_speech` | — |
| 14 | 156 | `test_extract_keeps_embedded_newline_in_user_turn` | — |
| 15 | 166 | `test_conflict_resolution_keeps_distinct_preferences_sharing_broad_topic` | — |
| 16 | 186 | `test_conflict_resolution_matches_plural_topics` | — |
| 17 | 208 | `test_conflicting_preference_resolves_to_later_statement` | — |
| 18 | 230 | `test_render_uses_neutral_framing_and_provenance` | — |
| 19 | 254 | `test_save_and_load_requires_flag` (monkeypatch, tmp_path) | — |
| 20 | 292 | `test_ingest_writes_preference_sidecar_only_when_enabled` (monkeypatch, tmp_path) | — |
| 21 | 306 | `test_answer_prompt_uses_profile_only_for_preference_questions` (monkeypatch) | — |
| 22 | 330 | `test_answer_prompt_is_unchanged_without_profile` (monkeypatch) | — |
| 23 | 341 | `test_enabled_reads_flag` (monkeypatch, flag, expected) | 3 cases (L340) |

## Result

11,397 B, 346 lines, 23 test functions (21 plain + 2 parametrized: 4 and 3 cases → 30 collected tests if expanded).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-preference-l-s26.md` | created (this report) |
