# P5-TESTS-ATTO_BENCHMARK-H-S26 — Test functions in `tests/test_atto_benchmark.py` (live count)

**Task:** Count the test functions in `tests/test_atto_benchmark.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_atto_benchmark.py` has **10 test functions**. All are **top-level / standalone functions**
(0 classes, 0 methods). A read-only `pytest --collect-only` confirms the same total: **10**.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_atto_benchmark.py` |
| Lines / bytes | 139 / 5,202 |
| SHA-256 | `3f1b2813934c47c1e5865fe695a6a332e887c3eab27024d1b79f5c661b6f47ad` |
| Git blob | `be761129bc132d50b7b17e98ab83bd37c9115093` |
| Tracked / clean | yes / 0 changes |

## Test functions (10)

| Line | Function |
|---|---|
| 29 | `test_rank_metrics_single_relevant` |
| 38 | `test_rank_metrics_multi_relevant_recall` |
| 45 | `test_rank_metrics_empty_relevance_is_safe` |
| 51 | `test_select_questions_is_balanced_and_deterministic` |
| 66 | `test_format_session_matches_memdio_layout` |
| 74 | `test_summarize_metrics_uses_all_resumed_rows_for_every_system` |
| 100 | `test_paired_bootstrap_resamples_matched_questions` |
| 111 | `test_paired_bootstrap_ci_is_tighter_than_unpaired_for_correlated_data` |
| 125 | `test_paired_bootstrap_rejects_mismatched_lengths` |
| 130 | `test_fts_search_prefers_exact_term` |

## Cross-check

`grep -cE '^\s*def (test_|test[A-Z])'` → **10** (all at column 0 → all standalone; 0 methods).
`.venv/bin/python -m pytest -q --collect-only tests/test_atto_benchmark.py` → **10** collected (no bodies
run). No `class` definitions exist in the file, so there are no test methods.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_atto_benchmark.py` has **10 test functions**, all standalone (top-level), none methods. The
count is confirmed by grep and by a read-only `pytest --collect-only`.
