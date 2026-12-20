# P5-C7 Opt-Out Tests C (s26)

**Task:** Count test functions in `tests/test_rust_loader_optin.py` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:01:06Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_rust_loader_optin.py` — 8,350 B, SHA-256 `472ab1a4e87cdbf9abc700d283de828effbf25484a8c9e2bfb6bf0b52efb8a27`, tracked and unmodified.

## Test function count

**7** `def test_` functions (`grep -c '^def test_'`), confirmed by a read-only collection: `7 tests collected` (exit 0).

| # | Line | Test |
|---:|---:|---|
| 1 | 74 | `test_optin_rust_activates_native_backend` |
| 2 | 89 | `test_unset_optin_falls_back_to_python` |
| 3 | 100 | `test_native_and_fallback_coexist_separate_namespaces` |
| 4 | 117 | `test_fallback_roundtrips_through_python_backend` |
| 5 | 129 | `test_fallback_reason_present_when_python` |
| 6 | 138 | `test_native_skips_when_unavailable` |
| 7 | 153 | `test_native_distribution_is_separate_from_fallback` |

## Verdict

Confirmed: 7 test functions.
