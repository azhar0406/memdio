# P5-TESTS-RERANK-Q-S26 — Test functions in `tests/test_rerank.py` (live count)

**Task:** Count the test functions in `tests/test_rerank.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_rerank.py` has **6 test functions**. All are **top-level / standalone functions** (0
classes at module level, 0 methods). A read-only `pytest --collect-only` confirms the same total:
**6**.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_rerank.py` |
| Lines / bytes | 59 / 1,935 |
| SHA-256 | `5f3ded43be5e30386835bb82fa56b2132d97d133260911be8cfdce9976a1f04d` |
| Git blob | `cf5033d00ad5fd6c3014cdadf942ae1dd397a005` |
| Tracked / clean | yes / 0 changes |

## The 6 test functions

| Line | Function |
|---|---|
| 5 | `test_rrf_prefers_document_ranked_in_multiple_lists` |
| 11 | `test_rrf_score_math_matches_known_example` |
| 19 | `test_rrf_empty_input_returns_empty_list` |
| 24 | `test_rrf_single_list_preserves_rank_order` |
| 30 | `test_cross_encoder_rerank_returns_top_n_by_score` |
| 52 | `test_cross_encoder_rerank_falls_back_when_encoder_unavailable` |

## Non-test symbols (for completeness)

- `class FakeEncoder:` (L31) — a **nested** helper class defined *inside* `test_cross_encoder_rerank_returns_top_n_by_score` (L30–50); it is **not** a module-level class and is not a test.
- `def rerank(self, pairs):` (L32) — a **nested** helper method inside `FakeEncoder`; **not** a test.

Neither is counted as a test function: `FakeEncoder` is nested (not a module-level class) and `rerank` is a nested helper inside a test.

## Cross-check

- `grep -cE '(^|\s)def (test|Test)'` → **6** (all at column 0 → all standalone; 0 methods).
- `.venv/bin/python -m pytest -q --collect-only tests/test_rerank.py` → **6** collected (no bodies
  run). No module-level `class` definitions exist, so there are no test methods.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_rerank.py` has **6 test functions**, all standalone (top-level), none methods, plus a
nested `FakeEncoder` helper class (L31) and a nested `rerank` method (L32) that are not tests. The
count is confirmed by grep and by a read-only `pytest --collect-only`.
