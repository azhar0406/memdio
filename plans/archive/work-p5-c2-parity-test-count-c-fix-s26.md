# P5-C2-PARITY-TEST-COUNT-C-S26 — test function count in tests/test_codec_parity_matrix.py

**Task:** Count the test functions in `tests/test_codec_parity_matrix.py` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_codec_parity_matrix.py` |
| Lines | **526** |
| Bytes | **22,337** |
| SHA-256 | `32f66104e24a2f97901e…` (prefix) |
| Git | tracked |

## 2. Test-function count (three independent methods, all agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **12** |
| `grep -nE "^\s*def test_"` (enumerate) | **12** functions listed |
| `pytest --collect-only -q` | **12 tests collected** (exit 0) |

**Count = 12** (consistent across all three methods).

## 3. The 12 test functions (line numbers)

| # | Line | Test function |
|---|:|---|
| 1 | 287 | `test_p_c01_c0_empty` |
| 2 | 301 | `test_p_c02_c1_single_byte` |
| 3 | 310 | `test_p_c03_c2_block_aligned` |
| 4 | 323 | `test_p_c04_c3_random` |
| 5 | 335 | `test_p_c05_c4_clean` |
| 6 | 349 | `test_p_c06_c4_corruption` |
| 7 | 371 | `test_p_c06_c4_malformed_rejected` |
| 8 | 387 | `test_p_c07_c5_unicode` |
| 9 | 397 | `test_p_c08_c6_1mib` |
| 10 | 409 | `test_mc3m_framing_byte_identical` |
| 11 | 453 | `test_mem3_signal_normalization_pinned` |
| 12 | 493 | `test_no_numeric_tolerance_predicates` |

- **9** `test_p_*` functions (P-C01 through P-C08, with P-C06 having separate corruption and malformed functions) + **3** other named functions
  (`test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`, and
  `test_no_numeric_tolerance_predicates`).
- **12** is the "required-test set" that the C4 evidence files reference (see
  `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt:27` and
  `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt:27`). The C2 final artifact
  records the 72-test Rust byte-parity run, not this 12-test set.

## 4. Conclusion

`tests/test_codec_parity_matrix.py` (526 L / 22,337 B, tracked) contains **12 test functions**,
confirmed by `grep -c`, by enumerating each `def test_`, and by a read-only `pytest --collect-only`
(12 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*
