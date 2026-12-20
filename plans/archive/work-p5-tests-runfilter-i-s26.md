# P5-TESTS-RUNFILTER-I-S26 — test function count + file size of tests/test_run_filter.py

**Task:** Count the test functions in `tests/test_run_filter.py` live and record the file size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_run_filter.py` |
| Lines (`wc -l`) | **77** |
| Bytes (`wc -c`) | **3,670** |
| SHA-256 | `4a6b427037a97086e354…` (prefix) |
| Git | tracked, clean |

## 2. Test-function count (three methods; reconcile below)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **6** |
| `grep -cE "parametrize"` | **3** (three parametrized functions) |
| `pytest --collect-only -q` | **11 tests collected** (exit 0) |

**Count of test *functions* = 6.** The `--collect-only` figure of 11 is the number of *collected
cases* after parametrization (see §3); it is not a 6-vs-11 discrepancy.

## 3. The 6 test functions and their collection (line numbers)

| # | Line | Test function | Parametrize | Cases |
|---|---:|---|---|---:|
| 1 | 19 | `test_filter_noop` | `[None, []]` | 2 |
| 2 | 23 | `test_filter_exact_types_preserves_order` | — | 1 |
| 3 | 32 | `test_stratified_sample_after_filter` | — | 1 |
| 4 | 42 | `test_runner_filters_before_selection` | `[{"limit":1}, {"stratified":1,"seed":123}]` | 2 |
| 5 | 61 | `test_cli_run_id_precedence` | 4 `(flags, expected)` tuples | 4 |
| 6 | 71 | `test_cli_parses_type_list` | — | 1 |

**Collection total:** 2 + 1 + 1 + 2 + 4 + 1 = **11** (matches `--collect-only`).

## 4. Why `--collect-only` reports 11, not 6

Three of the six functions are decorated with `@pytest.mark.parametrize`:
- `test_filter_noop` (L19) expands over 2 values of `types` (None, []) → 2 cases.
- `test_runner_filters_before_selection` (L42) expands over 2 `selection` dicts → 2 cases.
- `test_cli_run_id_precedence` (L61) expands over 4 `(flags, expected)` tuples → 4 cases.

The other three functions are unparametrized (1 case each). Hence 6 functions → 11 collected
tests. The `--collect-only` listing confirms exactly these 11 node IDs (2+1+1+2+4+1). Both figures
are correct and consistent.

## 5. Conclusion

`tests/test_run_filter.py` is **77 lines / 3,670 bytes** (tracked, clean, sha `4a6b4270…`) and
contains **6 test functions**, confirmed by `grep -c` (6). A read-only `pytest --collect-only`
reports **11 collected tests**, which equals the 6 functions with three of them expanded over
parametrize cases (2 + 1 + 1 + 2 + 4 + 1). **0 discrepancies** once parametrization is accounted
for.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*