# WORK — Facts test-function count and file size, live (s26-P)

**Task:** count the test functions in `tests/test_facts.py` live and record the file size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked (it would write `__pycache__`); no benchmark.

**Capture:** 2026-12-17T15:31:50Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_facts.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **3,113 bytes** (`stat` = 3,113; `wc -c` = 3,113) |
| Lines | 69 (`wc -l` = 69; `splitlines()` = 69; ends with `\\n`) |
| SHA-256 | `110f7c9e17bf24e174d947312f209428a6e391645b5f0a1c5090337f2eb19e3f` |
| Commit / mtime | `2eb018b` / 2026-12-16T12:27:45Z |
| Top-level functions | 8 |
| Test classes | 0 |
| **Test functions** | **8** |
| Helper functions | 0 |
| `@pytest.mark.parametrize` | 1 (2 values) |
| `assert` statements | 17 |

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (8), `grep -c '^def test'` (8), and an
indented `def test_` grep (8). No `class Test…`, no `async` tests, no nested test functions, and no
helper functions exist in the file.

### The eight test functions (all top-level)

| Line | Function | Decorator |
|---:|---|---|
| L7 | `test_classify_query` | none |
| L17 | `test_extract_facts_parses_and_cleans` | none |
| L24 | `test_extract_facts_swallows_llm_errors` | none |
| L30 | `test_remember_stores_raw_and_facts` | none |
| L43 | `test_remember_without_llm_is_plain_store` | none |
| L49 | `test_recall_returns_relevant_memories` | none |
| L56 | `test_recall_aggregation_prefers_facts` | none |
| L67 | `test_recall_routed_without_extracted_facts_uses_raw_memory` | `@pytest.mark.parametrize("query", [2 values])` (L66) |

## Caveat — functions vs collected cases

The task asks for **test functions**, which is **8**. One of them is parametrized with a literal list
of two values (L66: `["How many model kits did I buy?", "When did I buy model kits?"]`), so a pytest
*collection* would yield **9 cases** (7 functions × 1 + 1 function × 2). No collection was actually
run; the 9 figure is a static derivation from the literal parametrize list. This distinction is
recorded so the function count is not mistaken for a pass/case count.

## Consistency with existing reports

The count **8 functions / 9 cases**, size **3,113 B / 69 lines**, SHA-256 `110f7c9e…`, the single
parametrization at L66, and the 17 asserts all match `plans/work-p5-tests-facts-h-s26.md` exactly
(the same module checked earlier at 15:14Z). The SHA-256 also matches the snapshot tree copy
recorded in `plans/work-p5-evidence-header-audit-fix-s24.md:847`. The live state is unchanged; no
conflicting claim found.

## Verdict

Live results: **8 test functions** in `tests/test_facts.py` (L7, L17, L24, L30, L43, L49, L56, L67)
and a file size of **3,113 bytes**. The function count is stable across AST inspection and two grep
formulations and is consistent with the existing report. No classes/async/helpers; one parametrized
test gives 9 collected cases vs 8 functions. This was a read-only static count and identity check —
no test run and no pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-facts-p-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
