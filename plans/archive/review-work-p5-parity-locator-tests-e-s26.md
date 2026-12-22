# REVIEW — work-p5-parity-locator-tests-e-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently
- **File identity (§1):** 147 lines / 5,247 B, sha256 `558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22` (prefix `558a16bf` matches), tracked and clean. Exact.
- **11 test functions (§2, §3):** AST and `grep -c "def test_"` both give 11, at exactly the listed lines 23, 31, 42, 53, 84, 93, 101, 114, 124, 132, 138; no test classes. Exact.
- **18 collected cases (§4):** the parametrize decorator is at L10 with 8 tuples at L12-21, and the only parametrized function is L23; 10 x 1 + 1 x 8 = 18. The arithmetic reproduces from source (pytest itself was not run, read-only rule).
- **Parametrize tuples (§4):** `(None, False)`, `("", False)`, `("0", False)`, `("1", True)`, `("true", True)`, `("yes", True)`, `("on", True)`, `("foo", False)` - exact.

## Required change
1. **Category breakdown sums to 10, not 11 (§3 bullet).** The line reads "2 `load_native`/discovery tests (L124, L132, L138)" but names three functions: `test_load_native_refuses_foreign_abi_path` (L124), `test_load_native_refuses_pre_rename_so` (L132) and `test_installed_extension_is_discovered_for_active_interpreter` (L138). With 1 + 3 + 4 + 2 the categories total 10, contradicting the verified 11. Change "2" to "3" (or split it as "2 `load_native` + 1 discovery") so the breakdown sums to 11.

## Why changes
The headline count (11), the file identity and the 18-case arithmetic all reproduce, but the per-category breakdown is numerically wrong and internally inconsistent with the count it is meant to decompose.
