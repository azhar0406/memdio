# P5-TESTS-RETRIEVAL_V4-R-S26 — Test functions in `tests/test_retrieval_v4.py` (live count)

**Task:** Count the test functions in `tests/test_retrieval_v4.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_retrieval_v4.py` has **12 test functions**. All are **top-level / standalone functions**
(0 methods; 0 classes among the test functions). Three of them are parametrized, so a read-only
`pytest --collect-only` expands them into **15 test items**:

- 9 non-parametrized functions → 9 items
- 3 parametrized functions × 2 params each → 6 items
- **Total: 15 items**

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_retrieval_v4.py` |
| Lines / bytes | 233 / 9,751 |
| SHA-256 | `61bc38298c0210da6488e7eda3dabd2c05891aec31a84e3c1a11e898627a8343` |
| Git blob | `c2690c1a2eca3433ee500f5014240e2a48ad4bec` |
| Tracked / clean | yes / 0 changes |

## The 12 test functions

**Non-parametrized (9 → 9 items):**

| Line | Function |
|---|---|
| 30 | `test_gate_off_flag_zero_behaves_like_unset` |
| 60 | `test_private_fts_finds_facts_beyond_first_100_without_raw_starvation` |
| 69 | `test_real_external_content_fts_and_entry_points` |
| 83 | `test_semantic_tags_resolved_and_detail_quota_survives_relations` |
| 97 | `test_exhaustive_preserves_raw_after_fact_budget` |
| 109 | `test_vector_overfetch_excludes_unresolvable_ids_and_finds_raw` |
| 122 | `test_short_vector_page_does_not_hide_later_raw_evidence` |
| 138 | `test_recency_only_boosts_relevant_explicit_updates` |
| 148 | `test_both_entry_points_use_experimental_policy` |

**Parametrized (3 → 6 items):**

| Line | Function | Decorator | Items |
|---|---|---|---:|
| 171 | `test_unextracted_corpus_falls_back_to_raw_in_both_entry_points` | `@pytest.mark.parametrize("v4", [None, "1"])` (L170) | 2 |
| 195 | `test_retrieval_v4_off_uses_control_recall` | `@pytest.mark.parametrize("value", [None, "0"])` (L194) | 2 |
| 216 | `test_retrieval_v4_off_uses_control_hybrid_search` | `@pytest.mark.parametrize("value", [None, "0"])` (L215) | 2 |

## Not-test symbols (for completeness)

- `class FakeStorage` (L10) — nested helper storage class; its methods (`__init__` L11, `add` L18,
  `semantic_search` L22, `get_related_memories` L26) are **not** test functions.
- `def sem(_query, top_k)` (L127) — nested helper *inside*
  `test_short_vector_page_does_not_hide_later_raw_evidence`; not a test.
- `_seed_control_storage(storage, monkeypatch)` (L158) — module-level helper with an underscore prefix;
  not a test (does not match `test_`).

## Cross-check

- `grep -cE '(^|\s)def (test|Test)'` → **12** (all at column 0 → all standalone; 0 methods).
- `.venv/bin/python -m pytest -q --collect-only tests/test_retrieval_v4.py` → **15** collected (no bodies
  run), matching 9 non-parametrized + 3 × 2 parametrized.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_retrieval_v4.py` has **12 test functions**, all standalone (top-level), none methods; three
are parametrized (`v4`/`value` with 2 params each), so `pytest --collect-only` reports **15** test
items. The helper `FakeStorage` class (L10), the nested `sem` function (L127), and `_seed_control_storage`
(L158) are not test functions.
