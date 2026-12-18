# Review — P5 run-filter test-function count I (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the collection/read-only disclosure.** The report states that pytest `--collect-only` ran and labels collection “read-only” (L6, L26, L52, L58, L64). Pytest collection imports the test module and executes top-level code; it is not static inspection, even though test bodies do not run. The assigned task is a read-only count and file-size check. Remove the collection result or clearly disclose module import/collection execution and separate it from the static count; do not describe it as purely read-only inspection.

## Verified

- `tests/test_run_filter.py` is 3,670 bytes / 77 lines, SHA-256 `4a6b427037a97086e35429c63cbaef87837180733254c75119a2e2a3f61da64a`, tracked and clean.
- Static AST inspection confirms six top-level test functions at the reported lines. Three functions are parametrized with 2, 2 and 4 cases, respectively; the other three are unparametrized, so the claimed arithmetic of 11 expanded cases is correct.
- No test collection or test was run during this review.

Only this review file was written. `memdio search` failed because the memory database was locked; review continued.
