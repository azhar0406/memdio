# P5-PARITY-LOCATOR-TESTS-E-S26 — test function count in tests/test_parity_native_locator.py

**Task:** Count the test functions in `tests/test_parity_native_locator.py` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Fix note (s26, per review `review-work-p5-parity-locator-tests-e-s26.md`)

One change applied: in §3's category-breakdown bullet, the final category count was **2** while the
bullet names three functions (L124, L132, L138); the four categories summed to 1 + 3 + 4 + 2 = 10,
contradicting the verified 11. It is corrected to **3**, so the breakdown is 1 + 3 + 4 + 3 = 11 and
is internally consistent with the headline count. Alternative split ("2 `load_native` + 1
discovery") was not needed; the named lines already enumerate three functions. All verified facts
(file identity, the 11 functions and their lines, the parametrize tuples and the 18-case arithmetic)
are unchanged and reproduce at HEAD `e1b9066`. No source, git or benchmark operation.

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_parity_native_locator.py` |
| Lines | **147** |
| Bytes | **5,247** |
| SHA-256 | `558a16bf8de351b49fb8…` (prefix) |
| Git | tracked |

## 2. Test-function count (three independent methods, all agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **11** |
| `grep -nE "^\s*def test_"` (enumerate) | **11** functions listed |
| `pytest --collect-only -q` | **18 tests collected** (exit 0) — see §4 |

**Count of test *functions* = 11.** The `--collect-only` figure of 18 is the number of *collected
cases* after expanding one parametrized function; it is not an 11-vs-18 discrepancy (see §4).

## 3. The 11 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 23 | `test_parity_required_truth_values` (parametrized — expands to 8 cases) |
| 2 | 31 | `test_require_native_fails_when_native_is_absent_and_required` |
| 3 | 42 | `test_require_native_skips_when_absent_and_not_required` |
| 4 | 53 | `test_wheel_less_import_failure_is_never_skipped` |
| 5 | 84 | `test_find_extension_finds_installed_package_child` |
| 6 | 93 | `test_find_extension_finds_top_level_extension` |
| 7 | 101 | `test_find_extension_ignores_stale_foreign_abi_and_pre_rename` |
| 8 | 114 | `test_find_extension_none_when_genuinely_absent` |
| 9 | 124 | `test_load_native_refuses_foreign_abi_path` |
| 10 | 132 | `test_load_native_refuses_pre_rename_so` |
| 11 | 138 | `test_installed_extension_is_discovered_for_active_interpreter` |

- 1 gate/truth-value test (`test_parity_required_truth_values`), 3 `require_native`/skip tests
  (L31, L42, L53), 4 `find_extension` tests (L84, L93, L101, L114), 3 `load_native`/discovery tests
  (L124, L132, L138).

## 4. Why `--collect-only` reports 18, not 11

Function #1, `test_parity_required_truth_values` (L23), is decorated with
`@pytest.mark.parametrize` at L10, expanding its **8** case tuples (L12–L21: `(None, False)`,
`("", False)`, `("0", False)`, `("1", True)`, `("true", True)`, `("yes", True)`, `("on", True)`,
`("foo", False)`) into **8** collected tests. The remaining **10** functions each collect 1 test.

```
10 functions × 1 case  = 10
 1 function  × 8 cases =  8
                          ─────
                          18 collected tests
```

So **11 functions → 18 collected cases**; the difference is purely parametrization of the first
function. Both figures are correct and consistent.

## 5. Conclusion

`tests/test_parity_native_locator.py` (147 L / 5,247 B, tracked) contains **11 test functions**,
confirmed by `grep -c` (11) and by enumerating each `def test_` (11). A read-only
`pytest --collect-only` reports **18 collected tests**, which equals 11 functions with the first
function expanded over its 8 parametrize cases (10 + 8). **0 discrepancies** between the function
count and the collection count once parametrization is accounted for.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*