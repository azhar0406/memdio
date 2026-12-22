# P5-C3-NATIVE-TESTS-C-S26 — test function count in tests/test_native_python_byte_parity.py

**Task:** Count the test functions in `tests/test_native_python_byte_parity.py` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_native_python_byte_parity.py` |
| Lines | **436** |
| Bytes | **17,529** |
| SHA-256 | `1b7c3a75a83a040336c0…` (prefix) |
| Git | tracked |

## 2. Test-function count (three independent methods, all agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **11** |
| `grep -nE "^\s*def test_"` (enumerate) | **11** functions listed |
| `pytest --collect-only -q` | **11 tests collected** (exit 0) |

**Count = 11** (consistent across all three methods).

## 3. The 11 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
| 1 | 247 | `test_zlib_stream_c0_c5` |
| 2 | 257 | `test_zlib_stream_c6_1mib` |
| 3 | 271 | `test_crc32_c0_c6` |
| 4 | 284 | `test_rs_blocks_three_way` |
| 5 | 300 | `test_ecc_reedsolo_equals_handrolled` |
| 6 | 322 | `test_header_surface_c0_c6` |
| 7 | 344 | `test_mem3_frame_three_way_text` |
| 8 | 364 | `test_mc3m_framing_and_slots` |
| 9 | 379 | `test_normalized_signal_three_way` |
| 10 | 405 | `test_r1_authority_register_rows_are_live` |
| 11 | 420 | `test_r1_pymc_is_never_a_format_authority` |

- 9 parity/three-way tests (`test_zlib_stream_*`, `test_crc32_*`, `test_rs_blocks_*`,
  `test_ecc_reedsolo_*`, `test_header_surface_*`, `test_mem3_frame_*`, `test_mc3m_framing_*`,
  `test_normalized_signal_*`) plus 2 authority/guard tests (`test_r1_authority_register_rows_are_live`,
  `test_r1_pymc_is_never_a_format_authority`).
- **11** matches the `11 passed` recorded in the C8 paired-green control
  (`phase5-results/c8-red-leg-scratch-venv.txt`, `green_rc=0`, `11 passed`) and in the C3 native
  byte-parity evidence.

## 4. Conclusion

`tests/test_native_python_byte_parity.py` (436 L / 17,529 B, tracked) contains **11 test functions**,
confirmed by `grep -c`, by enumerating each `def test_`, and by a read-only `pytest --collect-only`
(11 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no test body or benchmark run.*