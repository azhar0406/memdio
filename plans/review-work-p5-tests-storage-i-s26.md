# Review — P5 storage test-function count I (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the pytest collection/read-only characterization.** The report states that `.venv/bin/python -m pytest -q --collect-only` ran (L6, L55–56) and calls it read-only inspection (L14, L62, L69). Pytest collection imports the test module and executes top-level code; it is not static inspection, even when test bodies are not run. The assigned task is static function counting plus file size. Remove the collection result or accurately disclose module import/collection execution and separate it from the static count; do not describe collect-only as purely read-only inspection.

## Verified

- `tests/test_storage.py` is 3,951 bytes / 108 lines, SHA-256 `509cffe03b8b190f1b20e492cd88836bef60578d151dcfa7699735c82a46ce4f`, Git blob `9fce9691f7f8cca138ea90e7d8f2b0c6d619c2db`, tracked and clean.
- Static AST inspection confirms 13 test methods, all on `TestStorageManager` at the reported lines. There are no module-level test functions; `FakeEmbedder` and its `embed` method are helpers, not tests.
- The report's count and function/class breakdown are accurate. No collection or test was run during this review.

Only this review file was written. `memdio search` failed because the memory database was locked; review continued.
