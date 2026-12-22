# P5 C15 FILE LISTING (s26, read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ current HEAD `e1b9066`
**Mode:** READ-ONLY. No source/evidence/plan edits, no git mutations, no benchmarks.
**Task:** List root `PARITY.md` and the `parity` test files, recording sizes.

---

## 1. Criterion 15

From `plans/phase5-exit-criteria.md` line 19:

> **15. Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**

`PARITY.md` lists the parity-facing test files at lines 149–153:
`tests/test_native_python_byte_parity.py`, `tests/test_codec_determinism.py`, `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_parity_native_locator.py`.
It also mentions `tests/test_rust_dsp_cross_language.py` as a DSP cross-check (out of scope, per the C9/line-13 scope note).

## 2. Verification (2026-12-17, read-only)

### Root documentation file

| File | Bytes | Lines | SHA-256 |
|---|---|---|---|
| `PARITY.md` | 14,688 | 204 | `bc324e92e2c09970e26d7817e853e7879f86b4048a71c488ede4752133e7b1ea` |

### Parity test files (glob `tests/test_*parity*.py`)

| File | Bytes | Lines | SHA-256 | mtime |
|---|---|---|---|---|
| `tests/test_codec_parity_matrix.py` | 22,337 | 526 | `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383` | 2026-12-16 12:49 |
| `tests/test_loader_pipeline_parity.py` | 18,049 | 485 | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` | 2026-12-17 03:27 |
| `tests/test_native_python_byte_parity.py` | 17,529 | 436 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` | 2026-12-16 18:55 |
| `tests/test_parity_native_locator.py` | 5,247 | 147 | `558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22` | 2026-12-17 03:27 |

**Totals:** 5 files (1 doc + 4 tests); parity-test code = 63,162 bytes (22,337 + 18,049 + 17,529 + 5,247) across 1,594 lines (526 + 485 + 436 + 147); with `PARITY.md` (14,688 bytes / 204 lines) the set is 77,850 bytes / 1,798 lines.

## 3. Observations (not part of this task)

- `PARITY.md` §149–153 lists 5 test files, including `tests/test_codec_determinism.py`, which is **not** matched by the `tests/test_*parity*.py` glob (it is named `test_codec_determinism.py`). The glob therefore yields exactly the 4 parity-named files above; `codec_determinism` is listed in `PARITY.md` but is outside the criterion-15 glob scope (it is a C5 file, not a parity-named file).
- All 5 files are tracked (`git ls-files` lists `PARITY.md` and the 4 test files) and `git status --short` is clean for all of them at HEAD `e1b9066` (tracked at `dfdef82`).

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c15-file-ls-s26.md` (this file).*
