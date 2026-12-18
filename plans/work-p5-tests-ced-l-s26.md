# P5-TESTS-CED-L-S26 — test function count + file size of tests/test_ced_tagging_probe.py

**Task:** Count the test functions in `tests/test_ced_tagging_probe.py` live and record the file
size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_ced_tagging_probe.py` |
| Lines (`wc -l`) | **66** |
| Bytes (`wc -c`) | **2,207** |
| SHA-256 | `375b7abc992aa7790680…` (prefix) |
| Git | tracked, clean |
| `@pytest.mark.parametrize` markers | **0** |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **6** |
| `pytest --collect-only -q` | **6 tests collected** (exit 0) |

**Count = 6.** No parametrization, so each function collects to exactly one test (6 → 6).

## 3. The 6 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 19 | `test_parse_classify_output_sorts_and_skips_header` |
| 2 | 31 | `test_parse_classify_output_respects_top_k` |
| 3 | 36 | `test_target_hit_is_case_insensitive_and_rank_limited` |
| 4 | 43 | `test_jaccard_and_cosine` |
| 5 | 50 | `test_spectral_features_centroid_of_sine` |
| 6 | 59 | `test_baseline_labels_are_non_semantic` |

The suite covers the CED tagging probe: classify-output parsing (sort + skip header, top-k
respected), target-hit matching (case-insensitive, rank-limited), similarity metrics (Jaccard +
cosine), spectral features (centroid of a sine), and non-semantic baseline labels.

## 4. Conclusion

`tests/test_ced_tagging_probe.py` is **66 lines / 2,207 bytes** (tracked, clean, sha
`375b7abc…`) and contains **6 test functions** (no parametrization), confirmed by `grep -c` (6) and
a read-only `pytest --collect-only` (6 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*