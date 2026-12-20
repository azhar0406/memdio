# Review — P5 tests/test_llm.py count L (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Separate static counting from pytest collection and describe collection execution accurately.** The report labels the task read-only while including a `pytest --collect-only` invocation. Collect-only imports the test module and executes its top-level code, including imports and `pytest.importorskip("openai")`; it is not static inspection, even though no test body runs and collection skips the module. Mark this as a separate collection/import check (not a static/read-only count), and report the terminal summary/exit precisely. Alternatively, remove the collection result and retain the static definition count only.

## Verified

- `tests/test_llm.py` is 2,081 bytes, SHA-256 `656b59800dc13e323eab888c245b7c5eb946a03cd446aff3878c59d0e1347031`, tracked and clean.
- Static AST inspection confirms the eight listed top-level `def test_` functions, no async test functions and no test classes. The `clear_env` autouse fixture is not a test.
- `pytest.importorskip("openai")` is at line 7, so collection can skip the module if `openai` is unavailable. The exact collection output was not independently reproduced during this review; no pytest collection or test was run.

Only this review file was written. `memdio search` succeeded.
