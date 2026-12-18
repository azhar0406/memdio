# P5-ANSWER-TESTS-G-S26 — Test functions in `tests/test_answer.py` (live count)

**Task:** Count the test functions in `tests/test_answer.py` live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_answer.py` contains **5 test functions**. All are **top-level / standalone functions**
(0 classes, 0 methods). A read-only `pytest --collect-only` confirms the same total: **5**.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_answer.py` |
| Lines / bytes | 69 / 2,176 |
| SHA-256 | `9f249c426ac6fc49966e7efcb3c38674a9dd59504ec1d87d7ef7d1e3e2baa40b` |
| Git blob | `3edb5a711bbca964ac2f902c6349f9b91f4d3435` |
| Tracked / clean | yes / 0 changes |

## Test functions (5)

| Line | Function |
|---|---|
| 6 | `test_classify_question_routes_preference` |
| 11 | `test_classify_question_routes_counting_before_preference` |
| 17 | `test_classify_question_routes_ordering_as_temporal` |
| 23 | `test_generate_answer_preserves_old_prompt_when_v2_unset` |
| 65 | `test_answer_max_tokens_env_override` |

## Cross-check

`grep -cE '^\s*def (test_|test[A-Z])'` → **5** (all at column 0 → all standalone; 0 methods).
`.venv/bin/python -m pytest -q --collect-only tests/test_answer.py` → **5** collected (no bodies run).
No `class` definitions exist in the file, so there are no test methods.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_answer.py` has **5 test functions**, all standalone (top-level), none methods. The count is
confirmed by grep and by a read-only `pytest --collect-only`.
