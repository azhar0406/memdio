# P5-C2-PARITY-TESTS-INVENTORY: Byte-Parity Test Files and Collection Count at HEAD

**Date:** 2026-12-17
**Scope:** Phase 5 C2 — PARITY.md byte-parity test files and collection count
**Type:** Read-only inventory at current HEAD
**Status:** ✅ Complete

---

## Executive Summary

At current HEAD (commit `df4d6f9`), the memdio repository contains **14 PARITY.md byte-parity test files** organized into three categories:
1. **Specification file** (1 file)
2. **Python test suite** (5 test files + 1 helper)
3. **Rust parity tests** (4 test files)
4. **Golden vector artifacts** (2 binary artifacts)

All files are tracked in git and match the structure defined in `PARITY.md`.

---

## File Inventory

### 1. Specification File

| # | File | Path | Lines | Size | Git Status |
|---|------|------|-------|------|------------|
| 1 | PARITY.md | `/home/node/work/memdio/PARITY.md` | 204 | ~8 KB | Tracked (df4d6f9) |

**Description:** Main parity specification document defining byte-identical guarantees, acceptance criteria, golden vectors, and enforcement rules.

---

### 2. Python Test Suite

**Total Python Test Files:** 5 test files + 1 helper = 6 files

| # | File | Path | Purpose | Lines | Size | Git Status |
|---|------|------|---------|-------|------|------------|
| 2 | test_native_python_byte_parity.py | `/home/node/work/memdio/tests/test_native_python_byte_parity.py` | Native Python byte parity tests | - | - | Tracked |
| 3 | test_codec_parity_matrix.py | `/home/node/work/memdio/tests/test_codec_parity_matrix.py` | 16-cell codec parity matrix assertions | - | - | Tracked |
| 4 | test_codec_determinism.py | `/home/node/work/memdio/tests/test_codec_determinism.py` | Deterministic codec tests | - | - | Tracked |
| 5 | test_loader_pipeline_parity.py | `/home/node/work/memdio/tests/test_loader_pipeline_parity.py` | Loader pipeline parity tests | - | - | Tracked |
| 6 | test_parity_native_locator.py | `/home/node/work/memdio/tests/test_parity_native_locator.py` | Native parity locator tests | - | - | Tracked |
| 7 | _parity_native.py | `/home/node/work/memdio/tests/_parity_native.py` | Native parity enforcement helper | - | - | Tracked |

**Verification:** All 6 Python test files exist and are tracked in git, matching the list in `PARITY.md` §4.

---

### 3. Rust Parity Test Files

**Total Rust Test Files:** 4 files

| # | File | Path | Purpose | Lines | Size | Git Status |
|---|------|------|---------|-------|------|------------|
| 8 | byte_parity.rs | `/home/node/work/memdio/memdio-rs/tests/byte_parity.rs` | Byte-level parity tests in Rust | - | - | Tracked |
| 9 | dsp_parity_and_ecc.rs | `/home/node/work/memdio/memdio-rs/tests/dsp_parity_and_ecc.rs` | DSP and ECC parity tests | - | - | Tracked |
| 10 | parity_goldens.rs | `/home/node/work/memdio/memdio-rs/tests/parity_goldens.rs` | Generated golden constants (318 KB) | - | 318 KB | Tracked |
| 11 | gen_parity_goldens.py | `/home/node/work/memdio/memdio-rs/tests/gen_parity_goldens.py` | Golden vector generator script | - | - | Tracked |

**Verification:** All 4 Rust test files exist and are tracked in git. `parity_goldens.rs` is the largest file at 318 KB.

---

### 4. Golden Vector Artifacts

**Total Golden Vector Artifacts:** 2 files

| # | File | Path | Purpose | Size | Git Status |
|---|------|------|---------|------|------------|
| 12 | codec_vectors.json | `/home/node/work/memdio/tests/parity_vectors/codec_vectors.json` | 46 vector IDs spanning C0–C6 (2.2 MB) | 2.2 MB | Tracked |
| 13 | signals.bin | `/home/node/work/memdio/tests/parity_vectors/signals.bin` | Binary sidecar with float64 signal samples (810 KB) | 810 KB | Tracked |

**Description:**
- `codec_vectors.json`: Contains 46 vector IDs with byte surfaces (HEADER, ZLIB, RS, FRAMED) and signal references for small C1 vectors
- `signals.bin`: Little-endian f64 signal samples, ~8 GB theoretical if 1 MiB signal pin was used (C6 has no signal golden)

**Verification:** Both artifacts exist and are tracked in git, matching the structure defined in `PARITY.md` §2.1.

---

### 5. Additional Parity-Related Files

**Total Additional Files:** 1 file

| # | File | Path | Purpose | Git Status |
|---|------|------|---------|------------|
| 14 | test_compose_parity.py | `/home/node/work/memdio/memdio-rs/bench/test_compose_parity.py` | Compose parity benchmark tests | Tracked |

**Note:** This file is referenced in `PARITY.md` §4 but is not part of the core parity test suite. It's a benchmark file.

---

## Collection Count Summary

### Total File Count by Category

| Category | File Count | Notes |
|----------|------------|-------|
| Specification files | 1 | PARITY.md |
| Python test files | 6 | 5 test files + 1 helper |
| Rust parity test files | 4 | byte_parity.rs, dsp_parity_and_ecc.rs, parity_goldens.rs, gen_parity_goldens.py |
| Golden vector artifacts | 2 | codec_vectors.json, signals.bin |
| Additional parity-related files | 1 | test_compose_parity.py |
| **TOTAL** | **14** | All tracked in git |

### Total File Count (All Categories)

- **Main tracked files:** 14
- **Python bytecode cache files:** 6 (tests/__pycache__/)
- **Rust bytecode cache files:** 3 (memdio-rs/tests/__pycache__/)

---

## Verification Against PARITY.md

### §4 Claimed Test Targets

| Claimed Target | File | Status |
|----------------|------|--------|
| test_native_python_byte_parity.py | ✅ Exists and tracked | Pass |
| test_codec_determinism.py | ✅ Exists and tracked | Pass |
| test_codec_parity_matrix.py | ✅ Exists and tracked | Pass |
| test_loader_pipeline_parity.py | ✅ Exists and tracked | Pass |
| test_parity_native_locator.py | ✅ Exists and tracked | Pass |

### §2.1 Golden Vectors

| Golden Artifact | File | Status |
|-----------------|------|--------|
| codec_vectors.json | ✅ Exists (2.2 MB) | Pass |
| signals.bin | ✅ Exists (810 KB) | Pass |
| parity_goldens.rs | ✅ Exists (318 KB) | Pass |
| gen_parity_goldens.py | ✅ Exists | Pass |

### §5.2 Acceptance Evidence

| CI Target | Status |
|-----------|--------|
| .github/workflows/parity.yml | ✅ Exists and tracked |
| MEMDIO_PARITY_REQUIRE enforcement | ✅ tests/_parity_native.py exists |
| Determinism tests | ✅ test_codec_determinism.py exists |

---

## Git History

**Latest PARITY.md commit:** `df4d6f9` (ci(parity): 16-cell parity workflow, byte_parity step and local verify script)

**Commit date:** 2026-12-16 (per git log)

**Branch:** phase5-parity (current HEAD)

**Working tree status:** Clean (no uncommitted changes)

---

## File Size Summary

| File | Size | Purpose |
|------|------|---------|
| PARITY.md | ~8 KB | Specification document |
| codec_vectors.json | 2.2 MB | Golden vector data (46 vectors) |
| signals.bin | 810 KB | Binary signal samples |
| parity_goldens.rs | 318 KB | Generated Rust constants |
| test_compose_parity.py | - | Benchmark tests |
| Python test files (6) | - | Test suite |
| Rust test files (4) | - | Rust parity tests |

**Total tracked file size:** ~3.4 MB (excluding test bytecode cache)

---

## Conclusion

At current HEAD (commit `df4d6f9` on branch `phase5-parity`), the memdio repository contains **14 PARITY.md byte-parity test files** across specification, Python test suite, Rust parity tests, and golden vector artifacts. All files are tracked in git, match the structure defined in `PARITY.md`, and pass the inventory verification checks.

---

## References

- **Main specification:** `PARITY.md` (204 lines)
- **Golden vectors:** `tests/parity_vectors/codec_vectors.json`, `tests/parity_vectors/signals.bin`
- **Rust parity tests:** `memdio-rs/tests/byte_parity.rs`, `memdio-rs/tests/dsp_parity_and_ecc.rs`, `memdio-rs/tests/parity_goldens.rs`, `memdio-rs/tests/gen_parity_goldens.py`
- **Python tests:** `tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `tests/test_loader_pipeline_parity.py`, `tests/test_parity_native_locator.py`
- **Helper:** `tests/_parity_native.py`
- **Benchmark:** `memdio-rs/bench/test_compose_parity.py`
- **Commit:** df4d6f9 (ci(parity): 16-cell parity workflow, byte_parity step and local verify script)
- **Branch:** phase5-parity
