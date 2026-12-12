> **SUPERSEDED (2026-12-11).** The "Approximate Parity Documentation" design here (see L32, L136) conflicts with `rust-ai-tooling.md` L6: parity must NEVER be approximate. `plans/phase-plan-r4.md` adopts the binding rule (zero divergent code paths; intentional deviations only as recorded user-approved exceptions). Treat this file's approximate-parity items as historical.

# Phase 5: Rust/Python Parity Test Harness Design

## Overview
This document outlines a comprehensive test harness for verifying Rust/Python parity across all codec operations, ECC invariants, and loader contract behavior. The design is CI-usable and covers both exact and approximate parity scenarios.

## Current State Analysis

### Existing Test Coverage
Based on file analysis:

**Loader Contract Tests** (`tests/test_rust_loader_optin.py` lines 4-12):
- ✅ Tests `MEMDIO_USE_RUST=1` → `backend() == "rust"`
- ✅ Tests default (no env) → `backend() == "python-fallback"`
- ✅ Tests `MEMDIO_USE_RUST=0` explicit opt-out
- ✅ Tests fallback behavior when extension missing
- ✅ Tests `fallback_reason()` message accuracy

**Cross-Language DSP Tests** (`tests/test_rust_dsp_cross_language.py` lines 9-12):
- ✅ Python encode → Rust decode interoperability
- ✅ Rust encode → Python decode interoperability
- ✅ Handles missing extension gracefully (skips rather than fails)

**ECC Implementation** (`memdio/core/ecc.py` lines 9-11):
- Python uses `reedsolo.RSCodec(32)` → RS(255,223) with 32 ECC symbols
- Processes data in chunks for arbitrary payload sizes
- Systematic encoding (original data preserved at start)

### Missing Coverage Identified
1. **Comprehensive ECC Invariant Testing**: No systematic tests for `ecc_encode(300)==364`-style invariants
2. **Full Codec Round-Trip Matrix**: Limited cross-implementation coverage
3. **CI Matrix Testing**: No testing across Python versions + MEMDIO_USE_RUST combinations
4. **Approximate Parity Documentation**: No explicit tolerances for FFT/numeric differences

## Test Harness Design

### 1. ECC Invariant Test Suite

**File**: `tests/test_ecc_parity.py`

**Test Cases**:
```python
def test_ecc_length_invariants():
    """Verify systematic ECC expansion matches Python reference exactly."""
    # From dev-result.md line 34: ecc_encode(300) == 364 verification
    test_cases = [
        (0, 32),    # Empty input → 32 ECC bytes (systematic overhead)
        (1, 33),    # 1 data byte → 33 total
        (223, 255), # Full RS(255,223) block
        (300, 364), # Known invariant from dev testing (300 + 64 ECC)
        (446, 510), # Two full blocks
        (1000, 1168) # Larger payload verification
    ]
    
    for data_len, expected_total in test_cases:
        data = b"x" * data_len
        encoded = ecc_encode(data)
        assert len(encoded) == expected_total, f"ECC({data_len}) → {len(encoded)}, expected {expected_total}"

def test_ecc_systematic_property():
    """Verify ECC preserves original data at start (systematic property)."""
    test_data = b"test payload" + os.urandom(100)
    encoded = ecc_encode(test_data)
    assert encoded.startswith(test_data), "ECC must preserve original data at start"

def test_ecc_round_trip_exact():
    """Test ECC encode → decode round-trip preserves data exactly."""
    for _ in range(100):
        data = os.urandom(random.randint(1, 1000))
        encoded = ecc_encode(data)
        decoded = ecc_decode(encoded)
        assert decoded == data, f"ECC round-trip failed for {len(data)} bytes"
```

### 2. Loader Contract Enhancement

**File**: `tests/test_rust_loader_optin.py` (extend existing)

**Additional Test Cases**:
```python
def test_loader_environment_isolation():
    """Verify MEMDIO_USE_RUST doesn't leak between test cases."""
    # Test environment reset between loader invocations

def test_backend_reporting_edge_cases():
    """Test backend() accuracy under all combinations."""
    # Invalid MEMDIO_USE_RUST values, malformed environment

def test_graceful_fallback_performance():
    """Verify fallback performance doesn't degrade user experience."""
    # Time basic operations in fallback mode
```

### 3. Codec Round-Trip Matrix

**File**: `tests/test_codec_parity_matrix.py`

**Test Matrix**:

| Operation | Python → Python | Rust → Rust | Python → Rust | Rust → Python |
|-----------|-----------------|-------------|---------------|---------------|
| ECC encode/decode | ✅ | ✅ | ✅ | ✅ |
| zlib compress/decompress | ✅ | ✅ | ✅ | ✅ |
| CRC32 checksum | ✅ | ✅ | ✅ | ✅ |
| DSP encode/decode | ✅ | ✅ | ✅ | ✅ |
| Full pipeline (text→audio→text) | ✅ | ✅ | ✅ | ✅ |

### 4. CI Integration Strategy

**Enhanced GitHub Workflow** (`.github/workflows/ci.yml`):
```yaml
jobs:
  parity:
    name: Rust/Python Parity
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.11", "3.12", "3.13"]
        use-rust: ["0", "1"]
    
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/sup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - name: Build Rust extension
        run: cd memdio-rs && cargo build --release
      - name: Install with Rust extension
        run: pip install ./memdio-rs/target/wheels/*.whl
      - name: Run parity tests
        env:
          MEMDIO_USE_RUST: ${{ matrix.use-rust }}
        run: python -m pytest tests/test_parity_*.py -v
```

### 5. Approximate Parity Documentation

**Areas Requiring Tolerance**:

1. **FFT Implementation Differences** (identified in `tests/test_rust_dsp_cross_language.py` line 11):
   - Python: numpy's optimized multi-algorithm FFT
   - Rust: hand-rolled radix-2 FFT
   - **Expected Tolerance**: 1e-9 absolute error for signal reconstruction
   - **Impact**: Last-ULP differences may affect 6-bit value decoding

2. **Floating-Point Precision**:
   - Python: numpy float64 (platform-optimized)
   - Rust: IEEE 754 f64 (strict)
   - **Tolerance**: 1e-12 relative error for frequency calculations

3. **Normalization Behavior**:
   - Both normalize to peak amplitude of 1.0
   - **Acceptable**: Minor floating-point rounding differences

**Areas Requiring Exact Parity**:
- ECC encoding/decoding (Reed-Solomon)
- zlib compression/decompression
- CRC32 checksum calculation
- Header serialization/deserialization
- Byte-level data preservation

## Implementation Plan

### Phase 5a: ECC Invariant Foundation
1. Implement `tests/test_ecc_parity.py` with systematic property tests
2. Verify `ecc_encode(300)==364` and other length invariants
3. Test round-trip preservation across all payload sizes

### Phase 5b: Enhanced Loader Testing
1. Extend `tests/test_rust_loader_optin.py` with environment isolation tests
2. Add edge case testing for invalid environment values
3. Verify graceful degradation performance

### Phase 5c: Complete Codec Matrix
1. Create `tests/test_codec_parity_matrix.py` covering all combinations
2. Implement cross-implementation round-trip tests
3. Add failure mode testing (corrupted data, edge cases)

### Phase 5d: CI Integration
1. Update `.github/workflows/ci.yml` with matrix testing
2. Add Rust extension build step
3. Configure environment-controlled test execution

## Verification Requirements

### Success Criteria
- ✅ All ECC invariants verified (including `ecc_encode(300)==364`)
- ✅ Loader contract fully tested under all environment conditions
- ✅ Complete codec round-trip matrix covered
- ✅ CI matrix testing across Python versions + MEMDIO_USE_RUST values
- ✅ Clear documentation of approximate vs exact parity areas
- ✅ Tests pass in both local development and CI environments

### Risk Mitigation
1. **FFT Precision**: Explicit tolerance documentation and test assertions
2. **Environment Isolation**: Controlled test environment management
3. **Extension Availability**: Graceful skip behavior for missing Rust extension
4. **Performance**: Efficient test data generation to maintain CI speed

## Deliverables

1. `tests/test_ecc_parity.py` - Comprehensive ECC invariant testing
2. Enhanced `tests/test_rust_loader_optin.py` - Complete loader contract coverage
3. `tests/test_codec_parity_matrix.py` - Full codec round-trip matrix
4. Updated `.github/workflows/ci.yml` - CI matrix testing configuration
5. Parity documentation in `PARITY.md` - Exact vs approximate behavior guide

This design ensures that every Rust port carries verifiable parity tests against the Python reference, meeting the requirements stated in `rust-ai-tooling.md` and providing CI-usable validation of the project's parity claims.