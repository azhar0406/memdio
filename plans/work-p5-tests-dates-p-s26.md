# P5-TESTS-Dates-P-S26 — test function count + file size of tests/test_dates.py

**Task:** Count the test functions in `tests/test_dates.py` live and record the file size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_dates.py` |
| Lines (`wc -l`) | **51** |
| Bytes (`wc -c`) | **1,938** |
| SHA-256 | `068e8b8bcf9c6de17996…` (prefix) |
| Git | tracked, clean |
| `@pytest.mark.parametrize` markers | **3** |

## 2. Test-function count (three methods; reconcile below)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **4** |
| `grep -n "parametrize"` | **3** (three parametrized functions) |
| `pytest --collect-only -q` | **17 tests collected** (exit 0) |

**Count of test *functions* = 4.** The `--collect-only` figure of 17 is the number of *collected
cases* after parametrization (see §3); it is not a 4-vs-17 discrepancy.

## 3. The 4 test functions and their collection (line numbers)

| # | Line | Test function | Parametrize | Cases |
|---|---:|---|---|---:|
| 1 | 35 | `test_absolute_dates` | `ABSOLUTE_CASES` | 5 |
| 2 | 40 | `test_relative_dates` | `RELATIVE_CASES` | 7 |
| 3 | 45 | `test_unparseable_returns_none` | `NONE_CASES` | 4 |
| 4 | 49 | `test_invalid_absolute_date_falls_through_to_none` | — (decorator at L44 belongs to #3) | 1 |

**Collection total:** 5 + 7 + 4 + 1 = **17** (matches `--collect-only`).

The parametrize cases, in collection order (from `--collect-only`):
- `test_absolute_dates` × 5: `Meeting on Mar 15, 2025` → 2025-03-15; `March 15, 2025 meeting` →
  2025-03-15; `Event 2023-05-30 happened` → 2023-05-30; `logged 2023/05/30 today` → 2023-05-30;
  `on 3/15/2025 we met` → 2025-03-15.
- `test_relative_dates` × 7: `It was yesterday` → 2023-05-29; `done 2 weeks ago` → 2023-05-16;
  `shipped last week` → 2023-05-23; `happened last month` → 2022-12-15; `three months ago` →
  2023-02-28; `last year event` → 2022-06-15; `5 days ago` → 2023-05-25.
- `test_unparseable_returns_none` × 4: `no date here`; `yesterday but no anchor`; `2 weeks ago
  (no anchor)`; `just some text`.
- `test_invalid_absolute_date_falls_through_to_none` × 1: unparametrized.

## 4. Why `--collect-only` reports 17, not 4

Three of the four functions are decorated with `@pytest.mark.parametrize` (decorators at L34, L39,
L44 — each immediately above the `def` it decorates), expanding over 5, 7 and 4 case tuples
respectively. The fourth function takes a single literal argument (1 case). Hence 4 functions →
17 collected tests (5 + 7 + 4 + 1). Both figures are correct and consistent.

## 5. Conclusion

`tests/test_dates.py` is **51 lines / 1,938 bytes** (tracked, clean, sha `068e8b8b…`) and contains
**4 test functions** (three parametrized), confirmed by `grep -c` (4). A read-only
`pytest --collect-only` reports **17 collected tests**, which equals the 4 functions expanded
(5 + 7 + 4 + 1). **0 discrepancies** once parametrization is accounted for.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*