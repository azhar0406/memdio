# Review — P5 C7 opt-out test count C (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the execution/mode disclosure.** L4 states “No benchmark (collect-only only),” and L13 claims a read-only collection reported 7 tests collected (exit 0). That is not consistent with the task's static count-only scope or the report's label “read-only.” Pytest collection imports and executes test-module and conftest code; it is not merely static inspection. Either remove the collection result and report the count using static methods only, or explicitly disclose collection/import execution and obtain/establish that such execution was in scope. Do not describe collection as read-only static counting.

## Verified

- The specified test file exists, is 8,350 bytes, has SHA-256 `472ab1a4e87cdbf9abc700d283de828effbf25484a8c9e2bfb6bf0b52efb8a27`, and is tracked and clean.
- Static AST inspection and `grep -c '^def test_'` both confirm seven test functions. Their line numbers and names match the report.
- No other reported numerical or identity discrepancy found.

Only this review file was written. `memdio search` succeeded.
