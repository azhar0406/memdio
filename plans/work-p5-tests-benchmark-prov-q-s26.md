# P5 Tests Benchmark Provenance Q (s26)

**Task:** Count test functions in `tests/test_benchmark_provenance.py` live and record the file size, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:33:19Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_benchmark_provenance.py` — **6,199 bytes**, SHA-256 `8e2659efa6fbacf2da077206e269e4790352be3abe623ca0a38e6d41eb705664`, tracked and unmodified.

## Test function count

**9** `def test_` functions (`grep -c '^def test_'`), confirmed by a read-only collection: `9 tests collected` (exit 0). No test classes, no async tests, no parametrization.

| # | Line | Test |
|---:|---:|---|
| 1 | 10 | `test_provenance_records_models_flags_and_hashes_without_secrets` |
| 2 | 23 | `test_checkpoints_keep_provenance_and_reject_mismatched_resume` |
| 3 | 33 | `test_endpoint_sanitized_and_endpoint_change_blocks_resume` |
| 4 | 46 | `test_malformed_endpoint_is_not_recorded` |
| 5 | 50 | `test_legacy_checkpoint_is_marked_unverified_and_results_keep_provenance` |
| 6 | 70 | `test_extract_record_captures_usage_and_truncation` |
| 7 | 92 | `test_extract_record_no_false_truncation_when_usage_missing` |
| 8 | 107 | `test_extract_record_records_unknown_truncation` |
| 9 | 122 | `test_write_extract_record_appends_jsonl` |

## Verdict

Confirmed: 9 test functions in a 6,199-byte file.
