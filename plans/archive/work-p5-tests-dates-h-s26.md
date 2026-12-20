# WORK — Dates test-function count and file size, live (s26-H)

**Task:** count the test functions in `tests/test_dates.py` live and record the file size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`/`ast.literal_eval`, `sha256sum` and in-memory
Python. No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no test was run and no `pytest --collect-only` was invoked (it would write `__pycache__`);
no benchmark.

**Capture:** 2026-12-17T15:13:36Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_dates.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **1,938 bytes** (`stat` = 1,938; `wc -c` = 1,938) |
| Lines | 51 (`wc -l` = 51; `splitlines()` = 51) |
| SHA-256 | `068e8b8bcf9c6de17996f0f302d59b4e72e28824d81f597c7522249abc9a9454` |
| Commit / mtime | `b9eeb0a` / 2026-12-16T12:27:45Z |
| Top-level functions | 4 |
| Test classes | 0 |
| **Test functions** | **4** |

### The four test functions (all top-level)

| Line | Function | Decorator |
|---:|---|---|
| L35 | `test_absolute_dates` | `@pytest.mark.parametrize(… ABSOLUTE_CASES)` (L34) |
| L40 | `test_relative_dates` | `@pytest.mark.parametrize(… RELATIVE_CASES)` (L39) |
| L45 | `test_unparseable_returns_none` | `@pytest.mark.parametrize(… NONE_CASES)` (L44) |
| L49 | `test_invalid_absolute_date_falls_through_to_none` | none |

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (4), `grep -c '^def test'` (4), and an
indented `def test_` grep (4). No `class Test…`, no `async` tests, no nested test functions, and no
helper functions exist in the file.

## Caveat — functions vs collected cases

The task asks for **test functions**, which is **4**. However, three of them are parametrized, so a
pytest *collection* would yield more **cases** than functions. Resolving the module-level case
lists by name via AST `literal_eval`:

| Function | Case list | Cases |
|---|---|---:|
| `test_absolute_dates` | `ABSOLUTE_CASES` (L8–14) | 5 |
| `test_relative_dates` | `RELATIVE_CASES` (L16–24) | 7 |
| `test_unparseable_returns_none` | `NONE_CASES` (L26–31) | 4 |
| `test_invalid_absolute_date_falls_through_to_none` | — | 1 |
| **Total collected items (if run)** | | **17** |

So **4 functions → 17 cases**. No collection was actually run; the 17 figure is a static derivation
from the literal case lists. This distinction is recorded so the function count is not mistaken for
a pass/case count.

## Verdict

Live results: **4 test functions** in `tests/test_dates.py` (L35, L40, L45, L49) and a file size of
**1,938 bytes**. The function count is stable across AST inspection and two grep formulations; the
size is confirmed by `stat` and `wc -c`. No existing plan/report states a conflicting count or size
for this file. This was a read-only static count and identity check — no test run and no pytest
collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-dates-h-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
