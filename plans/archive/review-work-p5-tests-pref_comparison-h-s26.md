# Review — P5 pref-comparison test-function count H (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Separate static counting from pytest collection/import execution.** The report states that `.venv/bin/python -m pytest -q --collect-only` ran and labels this “read-only” (L6, L56–57, L68). Pytest collection imports the test module and executes top-level code; it is not static inspection, even though test bodies do not run. The assigned task is a read-only function-count and file-size check. Remove the collection result or explicitly disclose module import/collection execution and distinguish it from the static count; do not describe it as purely static inspection.

## Verified

- `tests/test_pref_comparison.py` is 2,283 bytes / 54 lines, SHA-256 `22756acb2967ea2a37ad24194a62a9c62368fc8de5e28fd9c0cde6b6c1ecd1d4`, Git blob `814b789cbbbb78102ed0a0ef7cc149fdcf2ea130`, tracked and clean.
- Static AST and grep inspection confirm the three listed top-level test functions and line numbers. `record` at L10 is a helper, not a test; no classes are present.
- `test_main_reports_unmatched_ids` has two parameter sets, so the static definition count remains three and the expanded pytest item count is four. The report's distinction is accurate.

Only this review file was written. `memdio search` succeeded.
