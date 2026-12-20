# P5 C5 TEST LINES (s26, read-only)

**Date:** 2026-12-17 (UTC 14:05) · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Record line count and size of the C5 test file.

---

## 1. Criterion 5

From `plans/phase5-exit-criteria.md` line 9:

> **5. Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**

The C5 test file is `tests/test_codec_determinism.py`.

## 2. Verified facts (2026-12-17, read-only)

| Check | Result |
|---|---|
| File | `tests/test_codec_determinism.py` |
| Size | **7,668 bytes** (`ls -l` shows 7668) |
| Line count | **222 lines** (`wc -l`) |
| sha256 | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` |
| mtime | 2026-12-16 18:55 |
| git log (last commit) | `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) |
| git status | clean (tracked, no modifications) |

File header (`head -40`): docstring `Byte parity and determinism guards for the Python codec implementations.` Imports: `json`, `os`, `random`, `subprocess`, `sys`, `pathlib`, `pytest`, `memdio.core.ecc.ReedSolomonECC`, `memdio_rs.ecc_encode` (pure-Python fallback authority), `tests._parity_native.require_native`. Constants: `ROOT` (repo root), `GOLDENS_PATH` (`tests/parity_vectors/codec_vectors.json`), `DEFAULT_GATE_BYTES = b'{"gate":"phase5","version":1}\n'` (overridden when H1 golden pins its own `bench_gate_hex`). Entry points: `_native_module()` loads the compiled extension through the shared H1b gate and asserts it exposes `ecc_encode`, `ecc_decode`, `crc32`, `zlib_compress`; seed derivation via `memdio-rs/bench/run_repeats.py` (`codec_order`, `derive_seed`, `shuffle_cells`).

## 3. Bottom line

`tests/test_codec_determinism.py` is **222 lines, 7,668 bytes**, sha256 `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e`, tracked and clean at `dfdef82`.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c5-test-lines-s26.md` (this file).*
