# P5 C3 TEST LINES (s26, read-only)

**Date:** 2026-12-17 (UTC 13:59) · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Record line count and size of `tests/test_native_python_byte_parity.py`.

---

## 1. Criterion 3

From `plans/phase5-exit-criteria.md` line 7:

> **3. Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**

## 2. Verified facts (2026-12-17, read-only)

| Check | Result |
|---|---|
| File | `tests/test_native_python_byte_parity.py` |
| Size | **17,529 bytes** (`ls -l` shows 17529) |
| Line count | **436 lines** (`wc -l`) |
| sha256 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| mtime | 2026-12-16 18:55 |
| git log (last commit) | `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) |
| git status | clean (tracked, no modifications at check time) |

File header (`head -30`): module docstring `Phase 5 H3/P5-B — three-way native/Python byte parity and R1 authority guard`; pins `memdio_rs` (pure-Python fallback authority), `BinaryEncoder`/`ReedSolomonECC`/`MultiChannelEncoder` (production Python authorities), and `memdio_rs_native` (compiled Rust extension via `tests._parity_native.require_native` gate). Surfaces: S1 MEM3 header, S2 zlib stream, S3 CRC32, S4 RS(255,223) blocks, S5 MC3M framing/slots, S6 normalized signal array; C0–C6 payload classes. Not authoritative for codec determinism (R6, `tests/test_codec_determinism.py`) or MEM3 normalization acceptance pin (R3, H4, `tests/test_codec_parity_matrix.py`).

## 3. Bottom line

`tests/test_native_python_byte_parity.py` is **436 lines, 17,529 bytes**, sha256 `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379`, tracked and clean at `dfdef82`.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c3-test-lines-s26.md` (this file).*
