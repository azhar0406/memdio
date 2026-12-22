# P5-C3 Native Tests C (s26) — REVISED

**Task:** Count the test functions in `tests/test_native_python_byte_parity.py` — static count only, read-only.
**Mode:** READ-ONLY, static inspection. No source, test, evidence, review, plan, index, decision or fixture file was edited; no Git mutation; no network. **No pytest collection, import or execution was performed** — `pytest --collect-only` imports the test module and executes module-level code, so it is not static inspection and is not a read-only static analysis. Test bodies do not run under collection either, but collection imports and executes module-level code; it is not a merely read-only static check and may have side effects. The earlier count (L6, L26, L57–58 of the original report) based on a "read-only collection" is removed. Only this report is written.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_native_python_byte_parity.py` |
| Lines | **436** |
| Bytes | **17,529** |
| SHA-256 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| Git | tracked, unmodified |

## 2. Test-function count — static methods only

**Count = 11** (no pytest collection/import/execution was run):

| Method | Result |
|---|---|
| `grep -c "def test_"` | **11** |
| `grep -nE "^\s*def test_"` (enumerate) | **11** functions, line numbers listed |
| Static AST inspection (`ast.parse`; top-level `FunctionDef` nodes whose name starts with `test_`) | **11** functions, identical names and line numbers |

No test classes or parametrization decorators are present (all decorator lists are empty; no `ClassDef` at module level).

## 3. The 11 test functions (line numbers)

| # | Line | Test function |
|---:|---:|---|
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
- The 11 counted functions match the `11 passed` recorded in the C8 paired-green control
  (`phase5-results/c8-red-leg-scratch-venv.txt`, `green_rc=0`, `11 passed`) and in the C3 native
  byte-parity evidence — both cited as recorded facts, not as a re-verification this session.

## 4. Conclusion

`tests/test_native_python_byte_parity.py` (436 L / 17,529 B, tracked, SHA-256 `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`) contains **11 test functions**, confirmed by grep (`-c` and `-n` enumeration) and by static AST inspection — all three methods agree. **No pytest collection/import/execution was performed.** **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no test body or benchmark run.*

*Supersedes `plans/work-p5-c3-native-tests-c-s26.md`, which conflated collection/execution with static inspection. Verified facts (file identity, size, SHA-256, 11 functions, line numbers, names) are unchanged and re-verified above. This revised report removed the `pytest --collect-only` claim; the count is now based solely on static inspection.*
