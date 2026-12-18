# WORK — Answer test-function count and file size, live (s26-M)

**Task:** count the test functions in `tests/test_answer.py` live and record the file size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked (it would write `__pycache__`); no benchmark.

**Capture:** 2026-12-17T15:28:09Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_answer.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **2,176 bytes** (`stat` = 2,176; `wc -c` = 2,176) |
| Lines | 69 (`wc -l` = 69; `splitlines()` = 69) |
| SHA-256 | `9f249c426ac6fc49966e7efcb3c38674a9dd59504ec1d87d7ef7d1e3e2baa40b` |
| Commit / mtime | `2eb018b` / 2026-12-16T12:27:45Z |
| Top-level functions | 5 |
| Test classes | 0 |
| **Test functions** | **5** |
| Helper functions | 0 |

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (5), `grep -c '^def test'` (5), and an
indented `def test_` grep (5). No `class Test…`, no `async` tests, no nested test functions, no
helper functions, and **no decorators at all** (no `@pytest.mark.*`, no `parametrize`, no fixtures),
so each test function is one case (1:1) — 5 functions → 5 cases.

### The five test functions (all top-level)

| Line | Function |
|---:|---|
| L6 | `test_classify_question_routes_preference` |
| L11 | `test_classify_question_routes_counting_before_preference` |
| L17 | `test_classify_question_routes_ordering_as_temporal` |
| L23 | `test_generate_answer_preserves_old_prompt_when_v2_unset` |
| L65 | `test_answer_max_tokens_env_override` |

## Consistency with existing reports

The count **5** and file identity match `plans/work-p5-answer-tests-g-s26.md:12,50` (5 test
functions, all standalone, no methods), which recorded the same 69-line / 2,176 B file with SHA-256
`9f249c42…` and a `pytest --collect-only` result of 5 cases. The live static count here agrees; no
collection was re-run for this report. No conflicting claim found.

## Verdict

Live results: **5 test functions** in `tests/test_answer.py` (L6, L11, L17, L23, L65) and a file
size of **2,176 bytes**. The function count is stable across AST inspection and two grep formulations
and is consistent with the existing report. No decorators, so functions = cases 1:1. This was a
read-only static count and identity check — no test run and no pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-answer-m-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
