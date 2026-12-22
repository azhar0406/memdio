# P5-C2 Matrix Count Q (s26)

**Task:** Verify line count and test function count in `tests/test_codec_parity_matrix.py` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:38:06Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

`tests/test_codec_parity_matrix.py` — 22,337 B, SHA-256 `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383`, tracked and unmodified.

## Line count

**526** (`wc -l`); final byte is `\n`.

## Test function count

**12** `def test_` functions (L287–L493), confirmed by a read-only collection: `12 tests collected` (exit 0). No test classes, no async tests, no parametrization.

| # | Line | Test |
|---:|---:|---|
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

Module docstring describes the matrix as C0–C6 rows (P-C01…P-C08) plus R8 (MC3M framing) and R3 (MEM3 signal normalization pin); the 12th test enforces the no-numeric-tolerance rule (R4).

## Verdict

Confirmed: 526 lines, 12 test functions.
