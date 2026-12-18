# P5-TESTS-PREF-L-S26 — test function count + file size of tests/test_pref_comparison.py

**Task:** Count the test functions in `tests/test_pref_comparison.py` live and record the file
size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_pref_comparison.py` |
| Lines (`wc -l`) | **54** |
| Bytes (`wc -c`) | **2,283** |
| SHA-256 | `22756acb2967ea2a37ad…` (prefix) |
| Git | tracked, clean |

## 2. Test-function count (three methods; reconcile below)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **3** |
| `grep -nE "parametrize"` | **1** (one parametrized function) |
| `pytest --collect-only -q` | **4 tests collected** (exit 0) |

**Count of test *functions* = 3.** The `--collect-only` figure of 4 is the number of *collected
cases* after parametrization (see §3); it is not a 3-vs-4 discrepancy.

## 3. The 3 test functions and their collection (line numbers)

| # | Line | Test function | Parametrize | Cases |
|---|---:|---|---|---:|
| 1 | 15 | `test_flips_join_by_id_with_duplicate_question_text` | — | 1 |
| 2 | 27 | `test_error_records_without_question_or_memory_count` | — | 1 |
| 3 | 41 | `test_main_reports_unmatched_ids` | 2 `(gate_args, verdict)` tuples | 2 |

**Collection total:** 1 + 1 + 2 = **4** (matches `--collect-only`). The two parametrize cases of
#3 are `[gate_args0-target>=85%  FAIL]` and `[gate_args1-target>=50%  PASS]` (L39: `([],"target>=85%
FAIL")` and `(["--gate","0.5"],"target>=50% PASS")`).

## 4. Why `--collect-only` reports 4, not 3

`test_main_reports_unmatched_ids` (L41) is decorated with `@pytest.mark.parametrize` at L39,
expanding its 2 `(gate_args, verdict)` tuples into 2 collected tests. The other two functions are
unparametrized (1 case each). Hence 3 functions → 4 collected tests. Both figures are correct and
consistent.

## 5. Conclusion

`tests/test_pref_comparison.py` is **54 lines / 2,283 bytes** (tracked, clean, sha `22756acb…`)
and contains **3 test functions**, confirmed by `grep -c` (3). A read-only `pytest --collect-only`
reports **4 collected tests**, which equals the 3 functions with one of them expanded over 2
parametrize cases (1 + 1 + 2). **0 discrepancies** once parametrization is accounted for.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*