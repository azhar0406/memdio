# P5-TESTS-RECALL-RESILIENCE-H-S26 — test function count + file size of tests/test_recall_resilience.py

**Task:** Count the test functions in `tests/test_recall_resilience.py` live and record the file
size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_recall_resilience.py` |
| Lines (`wc -l`) | **85** |
| Bytes (`wc -c`) | **3,359** |
| SHA-256 | `8f9b4511258d8098f7b6…` (prefix) |
| Git | tracked, clean |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **5** |
| `pytest --collect-only -q` | **5 tests collected** (exit 0) |

**Count = 5.** No `@pytest.mark.parametrize` markers (grep count 0), so each function collects to
exactly one test (5 functions → 5 collected).

## 3. The 5 test functions (line numbers)

All five are methods of the `TestRecallResilience` class (indented `def`), each using the `storage`
fixture; four also take `monkeypatch`.

| # | Line | Test function (method) |
|---|---:|---|
| 1 | 10 | `test_recall_happy_path` |
| 2 | 17 | `test_recall_raises_when_both_retrievals_fail` |
| 3 | 32 | `test_recall_returns_results_when_only_fts_fails` |
| 4 | 48 | `test_recall_returns_results_when_only_semantic_fails` |
| 5 | 64 | `test_recall_retries_once_on_database_locked` |

The suite covers recall resilience: the happy path, both-retrievals-fail (raises), FTS-only-fail
(returns results), semantic-only-fail (returns results), and one retry on database-locked.

## 4. Conclusion

`tests/test_recall_resilience.py` is **85 lines / 3,359 bytes** (tracked, clean, sha
`8f9b4511…`) and contains **5 test functions** (all methods of `TestRecallResilience`), confirmed
by `grep -c` (5) and a read-only `pytest --collect-only` (5 collected, exit 0). **0
discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*