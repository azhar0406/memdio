# Review — P5 C3 native parity test count (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the collection/read-only characterization.** The report says `pytest --collect-only` was “read-only collection / inspection” (L6) and uses the collection result as an independent count (L26, L57–58). Pytest collection imports the test module and executes module-level code, so it is not static inspection and may have side effects even though test bodies do not run. The user-assigned task is read-only. Either remove the collection claim and base the result on static inspection, or clearly disclose the import/collection execution and distinguish it from test-body execution; do not describe it as merely static/read-only inspection.

## Verified

- The test file is 436 lines / 17,529 bytes, tracked, and its SHA-256 begins `1b7c3a75a83a040336c0`, as reported.
- Static AST and grep inspection independently confirm the 11 listed function names and line numbers. No test classes or parametrization decorators are present.
- The cited C3 and C8 artifacts contain the reported 11-passed result. The static function count itself is accurate.

Only this review file was written. `memdio search` succeeded.
