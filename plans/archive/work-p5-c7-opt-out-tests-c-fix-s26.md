# P5-C7 Opt-Out Tests C (s26) — REVISED

**Task:** Count test functions in `tests/test_rust_loader_optin.py` — static count only, read-only.
**Mode:** Read-only static inspection. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. **No pytest collection, import, or execution was performed** (pytest collection imports and executes test-module and conftest code, which is beyond a static count-only scope). Only this report written.
**Capture:** 2026-12-17 (UTC); root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_rust_loader_optin.py` — 8,350 bytes, SHA-256 `472ab1a4e87cdbf9abc700d283de828effbf25484a8c9e2bfb6bf0b52efb8a27`, tracked and unmodified.

## Test function count — static methods only

Seven `def test_` functions, confirmed by two static methods; **no pytest collection was run**:

- `grep -c '^def test_' tests/test_rust_loader_optin.py` → **7**
- Static AST inspection (`ast.parse`; count of top-level `FunctionDef` nodes whose name starts with `test_`) → **7**

| # | Line | Test |
|---:|---:|---|
| 1 | 74 | `test_optin_rust_activates_native_backend` |
| 2 | 89 | `test_unset_optin_falls_back_to_python` |
| 3 | 100 | `test_native_and_fallback_coexist_separate_namespaces` |
| 4 | 117 | `test_fallback_roundtrips_through_python_backend` |
| 5 | 129 | `test_fallback_reason_present_when_python` |
| 6 | 138 | `test_native_skips_when_unavailable` |
| 7 | 153 | `test_native_distribution_is_separate_from_fallback` |

(AST and grep line numbers agree exactly; both methods report the same seven names.)

## Verdict

Confirmed: **7** test functions, by static methods only (grep + AST). The earlier report's claim that a "read-only collection" reported `7 tests collected (exit 0)` is **removed** — pytest collection imports and executes test-module and conftest code and is not a static inspection, so it cannot be described as read-only static counting.

## Note on prior report

This revised report supersedes `plans/work-p5-c7-opt-out-tests-c-s26.md`, which conflated collection/execution with read-only static counting. Verified facts (file identity, SHA-256, line numbers, names) are unchanged and re-verified above.
