# Phase 5 — CI Cost and Flake Analysis

## 1. Full Parity Matrix Dimensions

The `.github/workflows/parity.yml` workflow defines a **cross-product matrix**:

- **OS:** `ubuntu-latest`, `macos-latest` (2 rows)
- **Python version:** `3.11`, `3.12`, `3.13`, `3.14` (4 rows)
- **MEMDIO_USE_RUST:** `0`, `1` (2 rows)

**Total matrix cells:** `2 × 4 × 2 = 16 jobs`

### 1.1 Job Breakdown by Environment

| OS | Python 3.11 | Python 3.12 | Python 3.13 | Python 3.14 | Cells per OS |
|----|-------------|-------------|-------------|-------------|--------------|
| ubuntu-latest | Rust=0, Rust=1 | Rust=0, Rust=1 | Rust=0, Rust=1 | Rust=0, Rust=1 | 8 |
| macos-latest | Rust=0, Rust=1 | Rust=0, Rust=1 | Rust=0, Rust=1 | Rust=0, Rust=1 | 8 |
| **Total per column** | 4 | 4 | 4 | 4 | **16** |

## 2. Per-Job Runtime Estimates

### 2.1 Runtime Components

Each parity job performs the following steps:

| Step | Description | Estimated Time (Ubuntu) | Estimated Time (macOS) |
|------|-------------|-------------------------|------------------------|
| Checkout | `actions/checkout@v4` | 5-10s | 5-10s |
| Setup Python | `actions/setup-python@v5` | 10-15s | 15-20s |
| Install dependencies | `pip install -e .[dev]` | 30-45s | 40-60s |
| Install Rust | `dtolnay/rust-toolchain@stable` | 20-30s | 25-35s |
| Build wheel | `maturin build --release` | 60-90s | 120-180s |
| Install wheel | `pip install target/wheels/*.whl` | 10-15s | 15-20s |
| **Cargo test --test byte_parity** | Rust byte parity (rows 1–13) | 20-30s | 30-40s |
| **Golden check** | `gen_parity_goldens.py --check` | 5-10s | 5-10s |
| **Parity pytest (quick)** | Python/Native byte parity (rows 14–20) | 30-45s | 35-50s |
| **Parity pytest (slow)** | Row 21 (C6 1 MiB) — NIGHTLY ONLY | 60-120s | 90-150s |
| Native-gate red leg | Wheel-less venv test | 20-30s | 25-35s |
| Upload artifacts | On failure only | 5-10s | 5-10s |

### 2.2 Per-Job Total Runtime (PR-Gate Subset)

For the **quick PR-gate matrix** (rows 1–20, excluding row 21 C6 1 MiB):

| OS + Python | MEMDIO_USE_RUST=0 (fallback) | MEMDIO_USE_RUST=1 (native) | Rust-only cells |
|-------------|-----------------------------|-----------------------------|-----------------|
| ubuntu-3.11 | ~3.5-4.5 min | ~4-5 min | ~4-5 min |
| ubuntu-3.12 | ~3.5-4.5 min | ~4-5 min | ~4-5 min |
| ubuntu-3.13 | ~3.5-4.5 min | ~4-5 min | ~4-5 min |
| ubuntu-3.14 | ~3.5-4.5 min | ~4-5 min | ~4-5 min |
| macos-3.11 | ~4.5-6 min | ~5-6.5 min | ~5-6.5 min |
| macos-3.12 | ~4.5-6 min | ~5-6.5 min | ~5-6.5 min |
| macos-3.13 | ~4.5-6 min | ~5-6.5 min | ~5-6.5 min |
| macos-3.14 | ~4.5-6 min | ~5-6.5 min | ~5-6.5 min |

**Average PR-gate job:** ~4.5-5.5 min

**Full PR-gate matrix (16 cells):** ~72-88 minutes

### 2.3 Nightly Full Matrix Runtime

With **row 21 (C6 1 MiB)** added:

| OS + Python | Additional time (row 21) |
|-------------|-------------------------|
| ubuntu-* | +1-2 min |
| macos-* | +1.5-2.5 min |

**Full nightly matrix (16 cells):** ~100-130 minutes

## 3. Flake Sources and Mitigations

### 3.1 Signal-Level Float Compare Flake (Rows 10–11, P-B3/P-B4)

**Surface:** S6 encode-side signal (MEM3 and MC3M) — sin + Hann + normalization

**Flake mechanism:**
- Numpy `np.sin()` and `scipy.signal.hann()` implementations may produce ULP-level differences across:
  - Numpy versions
  - BLAS/lapack backends (OpenBLAS vs MKL vs Accelerate on macOS)
  - Architecture optimizations (AVX2 vs AVX-512)
- Rust uses stdlib `f64::sin()` and manual Hann window calculation

**Mitigation:**

1. **Normalization pin (P5-J/P5-K/P5-L):**
   - Ensure both Python and Rust normalize to unit range **before** windowing
   - Pin the normalization behavior to `memdio/core/encoder.py` L181–183

2. **Golden vectors:**
   - Pre-compute and commit exact f64 sample arrays in `tests/parity_vectors/codec_vectors.json`
   - Compare `==` against goldens, not Python→Rust per-FPU invocation
   - Use `--check` mode to detect drift (never regenerate to pass)

3. **Bounded payload for signal parity:**
   - Encode-side signal comparison capped at **64 KiB nightly** (excludes 1 MiB from signal compare)
   - 1 MiB case only validates byte-layer parity (framed bytes == goldens)

4. **Cross-host float exclusion (§2.2, N1):**
   - Decode-side FFT magnitudes (N1) compare only byte-exact recovery, not float values
   - PocketFFT (numpy) vs radix-2 FFT (Rust) are allowed ULP differences

**Acceptance predicate:** S6 asserts `encode_bytes(&sig) == goldens` with element-wise `==` on f64 arrays. No tolerance predicates exist in parity tests (grep guard enforces this).

---

### 3.2 Subprocess Determinism Flake (Row 13, P-B6, Determinism)

**Surface:** D2 - two fresh `python3 -c` subprocesses produce identical SHA-256 hashes

**Flake mechanism:**
- Subprocess hash calculation may differ if Python import order changes environment
- Time-sensitive imports that read environment variables
- Environment-dependent `sys.flags` or `sys.path` values affecting import behavior

**Mitigation:**

1. **Isolated subprocess environment:**
   - Set consistent environment variables before each subprocess invocation
   - Use `python3 -c` with explicit import order: `import sys; import hashlib; ...`

2. **Determinism hash scope:**
   - Hash only codec output bytes: `header‖zlib‖ecc‖framed‖signal`
   - Exclude any metadata that varies by subprocess environment

3. **Fixed-seed golden vectors:**
   - Bench harness seed derivation (`derive_seed` L171–173) uses deterministic input bytes
   - `shuffle_cells` and `codec_order` use stable sorting with fixed seed

4. **Multiple process bootstrap test:**
   - Run determinism test in parallel subprocesses to catch non-determinism
   - Fail fast if hash diverges across fresh processes

**Acceptance predicate:** Row 13 requires `sha256(hash_input) == goldens[sha]` for both subprocesses. Failure indicates a codec determinism regression.

---

### 3.3 Wheel-Less Venv Red Leg Flake (Native-Required Gate, §3.2)

**Surface:** R5 - mandatory gate proving `MEMDIO_PARITY_REQUIRE=1` fails when `.so` absent

**Flake mechanism:**
- Venv setup steps may inadvertently install dependencies that provide a fallback `.so`
- Race condition in venv creation vs wheel installation
- Platform差异: macOS Homebrew Python vs CI Python may have different default search paths

**Mitigation:**

1. **Explicit `--no-deps` flag:**
   - Command uses `/tmp/parity-empty/bin/pip install -e . --no-deps`
   - Prevents dependency chains from installing意外的 native extensions

2. **Fresh isolated venv:**
   - Create venv in `/tmp/` per CI run (auto-cleaned)
   - No parent environment leakage

3. **Nonzero exit assertion:**
   - Test wrapper explicitly checks `exit $? -ne 0`
   - Workflow step reports failure as a **passing gate** (intentional red)

4. **Evidence requirement:**
   - Both green (wheel installed) and red (no wheel) runs must be recorded
   - Red leg result retained as proof that `native_required` fails hard, not skips

**Acceptance predicate:** The red leg must exit non-zero. If it exits zero, `native_required` is broken (skipping instead of failing).

---

### 3.4 MC3M Slot Bit-Packing Drift (Row 8, P-B2)

**Surface:** S5 MC3M frame — 3 bytes → 4×6-bit, big-endian, zero-pad final chunk

**Flake mechanism:**
- Bit-packing implementation may produce different results if padding rules are ambiguous
- Zero-pad final chunk logic varies between Python and Rust

**Mitigation:**

1. **Exact bit-packing spec:**
   - Python authority: `memdio/core/multichannel.py` L159–184 (`_bytes_to_slots`/`_slots_to_bytes`)
   - Golden vectors for exact byte tuples: `"A"`, `"hémoire"`, CJK, emoji

2. **Slot count alignment:**
   - 4×6-bit = 24 bits = 3 bytes per frame
   - Zero-pad only on final chunk if payload length not multiple of 3

3. **Byte-wise equality test:**
   - Compare via `==` on bytes, no per-slot float comparison

**Acceptance predicate:** P-B2 asserts `mc3m_bytes_to_slots(&payload) == goldens` for all test payloads.

---

### 3.5 ECC Correction Output Flake (Row 6, P-A6, S7)

**Surface:** S7 ECC correction output — ≤16 symbol errors per 255-byte block

**Flake mechanism:**
- Reed-Solomon decoder implementations may differ in error correction strategy
- Both Python `reedsolo.RSCodec(32)` and Rust hand-rolled GF(2⁸) must be proven byte-equal

**Mitigation:**

1. **Dual implementation proof (P-B1):**
   - Test fixture `P-B1` asserts both Python implementations (hand-rolled vs reedsolo) are byte-equal
   - Must prove `ecc_encode(300) == 364` on both sides

2. **Fixed error pattern test:**
   - For each `k ∈ {1,8,16}` and `nb ∈ {2,4}`, flip exact symbol positions using golden `flip()` function
   - Assert `decode(&flip(block, goldens[corr_key], k)) == original`

3. **Reject gate at 17:**
   - Row 7 (P-A7) asserts `decode(&flip(..., 17)).is_err()`
   - Ensures both implementations agree on the correction capability boundary

**Acceptance predicate:** S7 asserts exact byte equality on corrected data: `decode(error_block) == original`.

---

## 4. Reduced PR-Gate Matrix Subset

### 4.1 Goal

Keep total CI runtime under **30 minutes** for PR gates while providing parity confidence. The full 16-cell matrix (72-88 min) runs **nightly**.

### 4.2 PR-Gate Subset Strategy

The reduced subset must:

1. Cover both OS families (Ubuntu, macOS)
2. Cover oldest and newest supported Python versions (3.11, 3.14)
3. Cover both `MEMDIO_USE_RUST` modes (0 = fallback, 1 = native)
4. Include the native-required gate red leg

### 4.3 Recommended PR-Gate Matrix

**6 jobs total** (down from 16):

| Job | OS | Python | MEMDIO_USE_RUST | Rationale |
|-----|-------|--------|-----------------|-----------|
| 1 | ubuntu-latest | 3.11 | 0 | Oldest Python, fallback mode |
| 2 | ubuntu-latest | 3.14 | 1 | Newest Python, native mode |
| 3 | ubuntu-latest | 3.14 | 0 | Newest Python, fallback mode + native-gate red leg |
| 4 | macos-latest | 3.11 | 1 | macOS, oldest Python, native mode |
| 5 | macos-latest | 3.14 | 0 | macOS, newest Python, fallback mode |
| 6 | macos-latest | 3.14 | 1 | macOS, newest Python, native mode |

**Estimated runtime:**

| Job | Time |
|-----|------|
| ubuntu-3.11-rust0 | ~3.5-4.5 min |
| ubuntu-3.14-rust1 | ~4-5 min |
| ubuntu-3.14-rust0 | ~3.5-4.5 min |
| macos-3.11-rust1 | ~5-6.5 min |
| macos-3.14-rust0 | ~4.5-6 min |
| macos-3.14-rust1 | ~5-6.5 min |

**Total PR-gate estimate:** ~26-33 min

### 4.4 Coverage Trade-offs

**What this subset covers:**
- ✓ Both Ubuntu and macOS
- ✓ Python 3.11 (oldest) and 3.14 (newest) — covers version range
- ✓ Both fallback (Rust=0) and native (Rust=1) modes
- ✓ Native-required gate red leg
- ✓ Cargo test (byte_parity) in Ubuntu-3.14-rust1
- ✓ Golden vector drift check (runs in all jobs)

**What is deferred to nightly:**
- Python 3.12 and 3.13 intermediate versions
- Ubuntu-3.11-rust1 (oldest Python with native)
- Ubuntu-3.12-rust0, ubuntu-3.12-rust1
- Ubuntu-3.13-rust0, ubuntu-3.13-rust1
- macos-3.11-rust0
- macos-3.12-rust0, macos-3.12-rust1
- macos-3.13-rust0, macos-3.13-rust1

**Why this is safe:**
- Python 3.11 and 3.14 bracket the supported range; 3.12/3.13 are less likely to introduce codec-level changes
- Fallback mode tested on both oldest and newest Python
- Native mode tested on both OSes and newest Python
- Nightly runs catch any matrix cell regression

### 4.5 Alternative Conservative Subset (8 jobs)

If risking ~40-45 minute PR gates is acceptable:

| Job | OS | Python | MEMDIO_USE_RUST |
|-----|-------|--------|-----------------|
| 1 | ubuntu-latest | 3.11 | 0 |
| 2 | ubuntu-latest | 3.11 | 1 |
| 3 | ubuntu-latest | 3.14 | 0 |
| 4 | ubuntu-latest | 3.14 | 1 |
| 5 | macos-latest | 3.11 | 0 |
| 6 | macos-latest | 3.11 | 1 |
| 7 | macos-latest | 3.14 | 0 |
| 8 | macos-latest | 3.14 | 1 |

Estimated runtime: ~36-48 min. Adds native mode on oldest Python (3.11) for both OSes.

## 5. Flake Mitigation Summary

| Flake Source | Test Rows | Mitigation | Risk Rating |
|--------------|-----------|------------|------------|
| Signal-level float compare | P-B3, P-B4 (10-11) | Golden vectors, normalization pin, 64 KiB nightly cap, no tolerance predicates | Medium |
| Subprocess determinism | P-B6 (13) | Isolated environment, deterministic hash scope, fixed-seed goldens | Low |
| Wheel-less venv red leg | Native-gate R5 | `--no-deps` flag, fresh venv, nonzero exit check | Low |
| MC3M slot bit-packing | P-B2 (8) | Exact golden vectors, zero-pad spec, byte-wise equality | Low |
| ECC correction output | P-A6, P-A7 (6-7) | Dual implementation proof, fixed error patterns, reject gate at 17 | Low |

## 6. Nightly Matrix Scope

The nightly workflow runs the **full 16-cell matrix** plus:

1. **Row 21 (P-C08, C6):** 1 MiB byte-layer parity (no signal-level compare)
2. **Cross-host determinism (D2):** SHA-256 hash equality across Ubuntu and macOS
3. **Agent37 determinism evidence** (if authorized, per exit criterion #14)
4. **Mac Mini parity run** (only with written authorization, per OQ-6)

Estimated nightly runtime: **100-130 minutes** (2 hours with OS/Python row parallelism)

## 7. CI Workflow Structure

### 7.1 PR-Gate Workflow: `.github/workflows/parity.yml`

```yaml
name: Parity (PR Gate)

on:
  pull_request:

jobs:
  parity:
    name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}
    runs-on: ${{ matrix.os }}

    strategy:
      fail-fast: false
      matrix:
        include:
          # PR-gate subset (6 jobs)
          - os: ubuntu-latest
            python-version: "3.11"
            rust: "0"
          - os: ubuntu-latest
            python-version: "3.14"
            rust: "1"
          - os: ubuntu-latest
            python-version: "3.14"
            rust: "0"
            run-native-gate: true  # Include red leg
          - os: macos-latest
            python-version: "3.11"
            rust: "1"
          - os: macos-latest
            python-version: "3.14"
            rust: "0"
          - os: macos-latest
            python-version: "3.14"
            rust: "1"

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Set up Rust
        uses: dtolnay/rust-toolchain@stable
        with:
          toolchain: "1.79.0"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install maturin pytest
          pip install -e .[dev]

      - name: Build wheel
        run: |
          cd memdio-rs
          maturin build --release

      - name: Install wheel
        run: |
          pip install memdio-rs/target/wheels/memdio_rs-*.whl

      - name: Cargo test (byte_parity)
        if: matrix.rust == '1' && matrix.os == 'ubuntu-latest' && matrix.python-version == '3.14'
        run: |
          cd memdio-rs
          cargo test --locked --test byte_parity

      - name: Golden check
        run: |
          python memdio-rs/tests/gen_parity_goldens.py --check

      - name: Parity pytest
        env:
          MEMDIO_PARITY_REQUIRE: "1"
          MEMDIO_USE_RUST: ${{ matrix.rust }}
        run: |
          pytest -q tests/test_native_python_byte_parity.py
          pytest -q tests/test_codec_parity_matrix.py -k "not test_c6_1mib"
          pytest -q tests/test_codec_determinism.py
          pytest -q tests/test_loader_pipeline_parity.py

      - name: Native-required gate (red leg)
        if: matrix.run-native-gate == true
        run: |
          # intentional-red leg: no wheel installed in a scratch venv
          python -m venv /tmp/parity-empty && /tmp/parity-empty/bin/pip install -e . --no-deps
          MEMDIO_PARITY_REQUIRE=1 /tmp/parity-empty/bin/python -m pytest -q \
            tests/test_native_python_byte_parity.py; test $? -ne 0

      - name: Upload artifacts on failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}
          path: |
            tests/parity_vectors/
            pytest-failures/
```

### 7.2 Nightly Workflow: `.github/workflows/parity-nightly.yml`

```yaml
name: Parity (Nightly)

on:
  schedule:
    - cron: '0 2 * * *'  # 2 AM UTC
  workflow_dispatch:

jobs:
  parity:
    name: ${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}
    runs-on: ${{ matrix.os }}

    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, macos-latest]
        python-version: ["3.11", "3.12", "3.13", "3.14"]
        rust: [0, 1]

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Set up Rust
        uses: dtolnay/rust-toolchain@stable
        with:
          toolchain: "1.79.0"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install maturin pytest
          pip install -e .[dev]

      - name: Build wheel
        run: |
          cd memdio-rs
          maturin build --release

      - name: Install wheel
        run: |
          pip install memdio-rs/target/wheels/memdio_rs-*.whl

      - name: Cargo test (byte_parity)
        if: matrix.rust == '1' && matrix.os == 'ubuntu-latest' && matrix.python-version == '3.14'
        run: |
          cd memdio-rs
          cargo test --locked --test byte_parity

      - name: Golden check
        run: |
          python memdio-rs/tests/gen_parity_goldens.py --check

      - name: Parity pytest (quick)
        env:
          MEMDIO_PARITY_REQUIRE: "1"
          MEMDIO_USE_RUST: ${{ matrix.rust }}
        run: |
          pytest -q tests/test_native_python_byte_parity.py
          pytest -q tests/test_codec_parity_matrix.py -k "not test_c6_1mib"
          pytest -q tests/test_codec_determinism.py
          pytest -q tests/test_loader_pipeline_parity.py

      - name: Parity pytest (1 MiB)
        env:
          MEMDIO_PARITY_REQUIRE: "1"
          MEMDIO_USE_RUST: ${{ matrix.rust }}
        run: |
          pytest -q tests/test_codec_parity_matrix.py::test_c6_1mib

      - name: Cross-host determinism hash
        if: matrix.rust == '1' && matrix.os == 'ubuntu-latest' && matrix.python-version == '3.14'
        run: |
          # D2 cross-host SHA-256 comparison
          pytest -q tests/test_codec_determinism.py::test_cross_host_hash

      - name: Upload artifacts on failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: parity-nightly-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}
          path: |
            tests/parity_vectors/
            pytest-failures/
```

## 8. Recommendations

1. **Adopt the 6-job PR-gate subset** for ~30-minute runtime while maintaining confidence
2. **Run full 16-cell matrix nightly** to catch any matrix cell regression
3. **Monitor flake rates** for signal-level float compare and subprocess determinism; refine mitigations if flake > 1%
4. **Add GitHub status badge** for PR-gate parity workflow to surface gate health
5. **Document nightly run results** in Phase 5 evidence with per-cell pass/fail table

---

For detailed parity test specifications, see `plans/phase5-parity-test-matrix.md` and `plans/phase5-rust-parity-plan.md`.
