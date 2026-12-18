# P5-TESTS-BENCHMARK-PROV-N-S26 — test function count + file size of tests/test_benchmark_provenance.py

**Task:** Count the test functions in `tests/test_benchmark_provenance.py` live and record the
file size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_benchmark_provenance.py` |
| Lines (`wc -l`) | **135** |
| Bytes (`wc -c`) | **6,199** |
| SHA-256 | `8e2659efa6fbacf2da07…` (prefix) |
| Git | tracked, clean |
| `@pytest.mark.parametrize` markers | **0** |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **9** |
| `pytest --collect-only -q` | **9 tests collected** (exit 0) |

**Count = 9.** No parametrization, so each function collects to exactly one test (9 → 9).

## 3. The 9 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 10 | `test_provenance_records_models_flags_and_hashes_without_secrets` |
| 2 | 23 | `test_checkpoints_keep_provenance_and_reject_mismatched_resume` |
| 3 | 33 | `test_endpoint_sanitized_and_endpoint_change_blocks_resume` |
| 4 | 46 | `test_malformed_endpoint_is_not_recorded` |
| 5 | 50 | `test_legacy_checkpoint_is_marked_unverified_and_results_keep_provenance` |
| 6 | 70 | `test_extract_record_captures_usage_and_truncation` |
| 7 | 92 | `test_extract_record_no_false_truncation_when_usage_missing` |
| 8 | 107 | `test_extract_record_records_unknown_truncation` |
| 9 | 122 | `test_write_extract_record_appends_jsonl` |

## 4. Grouping (by concern)

- **Provenance core** (#1): records models/flags/hashes without secrets.
- **Checkpoint/resume provenance** (#2–#5): checkpoints keep provenance + reject mismatched resume,
  endpoint sanitized + endpoint change blocks resume, malformed endpoint not recorded, legacy
  checkpoint marked unverified with results keeping provenance.
- **Extract-record provenance** (#6–#9): captures usage + truncation, no false truncation when
  usage missing, records unknown truncation, appends JSONL.

Most functions use the `tmp_path` fixture (8 of 9); #4 takes none.

## 5. Conclusion

`tests/test_benchmark_provenance.py` is **135 lines / 6,199 bytes** (tracked, clean, sha
`8e2659ef…`) and contains **9 test functions** (no parametrization), confirmed by `grep -c` (9) and
a read-only `pytest --collect-only` (9 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*