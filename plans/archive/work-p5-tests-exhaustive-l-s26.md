# WORK — Exhaustive-search test-function count and file size, live (s26-L)

**Task:** count the test functions in `tests/test_exhaustive_search.py` live and record the file
size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`/`ast.literal_eval`, `sha256sum` and in-memory
Python. No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no test was run and no `pytest --collect-only` was invoked (it would write `__pycache__`);
no benchmark.

**Capture:** 2026-12-17T15:26:11Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_exhaustive_search.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **6,463 bytes** (`stat` = 6,463; `wc -c` = 6,463) |
| Lines | 164 (`wc -l` = 164; `splitlines()` = 164) |
| SHA-256 | `37767d50530566ee40859422c8b8363868661b71c677d9e366339b118dd24cb7` |
| Commit / mtime | `2eb018b` / 2026-12-16T12:27:45Z |
| Top-level functions | 15 (14 tests + 1 helper) |
| Helper classes | 1 (`FakeStorage`, L50 — not a test class) |
| **Test functions** | **14** |

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (14), `grep -c '^def test'` (14), and an
indented `def test_` grep (14). The one class in the file, `FakeStorage` (L50), is a test *double*,
not a `class Test…` — its methods (`__init__`, `search`, `semantic_search`, `temporal_search`,
`get_related_memories`, L53–L65) are helpers and are not counted. The single top-level helper is
`clear_flags` (L15). No `async` tests and no nested test functions exist.

### The 14 test functions (all top-level)

| Line | Function | Decorator |
|---:|---|---|
| L32 | `test_needs_exhaustive` | `@pytest.mark.parametrize` — 7 cases |
| L36 | `test_content_keywords_filter_stopwords` | none |
| L42 | `test_content_keywords_deduped_and_capped` | none |
| L78 | `test_exhaustive_off_by_default` | none |
| L86 | `test_routed_search_without_facts_falls_back_to_raw` | `@pytest.mark.parametrize` — 2 cases |
| L92 | `test_exhaustive_unions_facts_and_raw` | none |
| L104 | `test_exhaustive_respects_raw_cap` | none |
| L113 | `test_exhaustive_not_triggered_for_detail` | none |
| L122 | `test_format_context_chronological_when_flagged` | none |
| L132 | `test_format_context_order_preserved_without_flag` | none |
| L141 | `test_env_int_defaults_when_unset` | none |
| L146 | `test_env_int_parses_valid_value` | none |
| L151 | `test_env_int_falls_back_on_malformed_value` | none |
| L157 | `test_exhaustive_respects_max_items_via_env` | none |

## Caveat — functions vs collected cases

The task asks for **test functions**, which is **14**. Two of them are parametrized, so a pytest
*collection* would yield more **cases** than functions. Resolving the inline case literals via AST
`literal_eval`:

| Function | Cases |
|---|---:|
| `test_needs_exhaustive` (L32) | 7 |
| `test_routed_search_without_facts_falls_back_to_raw` (L86) | 2 |
| Remaining 12 unparametrized functions | 12 × 1 = 12 |
| **Total collected items (if run)** | **21** |

So **14 functions → 21 cases**. No collection was actually run; the 21 figure is a static derivation
from the literal parametrize lists. This distinction is recorded so the function count is not
mistaken for a pass/case count.

## Verdict

Live results: **14 test functions** in `tests/test_exhaustive_search.py` (L32–L157) and a file size
of **6,463 bytes**. The function count is stable across AST inspection and two grep formulations;
the size is confirmed by `stat` and `wc -c`. No existing plan/report states a conflicting count or
size for this file. This was a read-only static count and identity check — no test run and no pytest
collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-exhaustive-l-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
