# P5-TESTS-benchmark_empty_responses-H-S26 — count tests and size of `tests/test_benchmark_empty_responses.py`

**Task:** count test functions in `tests/test_benchmark_empty_responses.py` live and record the file size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark or test run (the file's tests exercise a benchmark, but none was run).
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

| Item | Live value |
|---|---|
| Path | `tests/test_benchmark_empty_responses.py` |
| Size / lines | 9,370 B / 228 lines |
| SHA-256 | `72639e79919477c95944fcaa77c2f74bd21c37e12f99559bb2090972854f8053` |
| Tracked | `git ls-files --error-unmatch` succeeds; porcelain empty (clean) |

## Count

**10 test functions**, all module-level `def test_*()`; no test classes and no `pytest.mark.parametrize`.

| # | Line | Test (fixtures) |
|---:|---:|---|
| 1 | 9 | `test_generate_answer_raises_on_empty_response` (monkeypatch) |
| 2 | 24 | `test_judge_reports_error_on_empty_response` (monkeypatch) |
| 3 | 53 | `test_extract_raises_on_empty_response` |
| 4 | 67 | `test_report_excludes_empty_answer_error_from_accuracy` (capsys) |
| 5 | 91 | `test_report_excludes_none_label_row_even_without_error_key` (capsys) |
| 6 | 113 | `test_report_all_error_rows_excluded_gives_zero_scored` (capsys) |
| 7 | 126 | `test_run_path_empty_answer_yields_error_not_incorrect` (monkeypatch) |
| 8 | 167 | `test_result_status_distinguishes_error_from_scored_failure` |
| 9 | 176 | `test_run_benchmark_checkpoints_after_each_question` (monkeypatch, capsys) |
| 10 | 213 | `test_report_prints_non_abstention_and_error_breakdown` (capsys) |

## Result

9,370 B, 228 lines, 10 test functions.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-benchmark_empty_responses-h-s26.md` | created (this report) |
