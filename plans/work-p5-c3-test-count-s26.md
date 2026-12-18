# P5-C3-TEST-COUNT-S26: C3 Test Function Count

**Date:** Thu Dec 17 2026
**Task:** Count test functions in tests/test_native_python_byte_parity.py.

## Verification Mode
- **Mode:** Read-only audit
- **Criterion:** C3 - "Python/native byte parity and authority/ECC guards pass"
- **Test File:** `tests/test_native_python_byte_parity.py`
- **Proof Command:** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0
- **Local-only**

---

## Criterion 3 Summary

**Criterion:** "Python/native byte parity and authority/ECC guards pass."

**Required Proof:**
- Run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` with exit code 0
- Tests include native vs Python byte parity and authority/ECC guards

**Source:** `plans/phase5-exit-criteria.md` line 7

---

## Test Function Count

### Total Test Functions: 11

All test functions in `tests/test_native_python_byte_parity.py`:

1. **test_zlib_stream_c0_c5** (line 247)
   - Tests zlib stream for C0 and C5 cases with Rust backend

2. **test_zlib_stream_c6_1mib** (line 257)
   - Tests zlib stream for C6 case with 1 MiB payload

3. **test_crc32_c0_c6** (line 271)
   - Tests CRC32 for C0 and C6 cases

4. **test_rs_blocks_three_way** (line 284)
   - Tests Reed-Solomon blocks across three implementations

5. **test_ecc_reedsolo_equals_handrolled** (line 300)
   - Tests that ECC Reed-Solomon implementation equals handrolled version

6. **test_header_surface_c0_c6** (line 322)
   - Tests header surface for C0 and C6 cases

7. **test_mem3_frame_three_way_text** (line 344)
   - Tests MEM3 frame across three implementations with text payload

8. **test_mc3m_framing_and_slots** (line 364)
   - Tests MC3M framing and slot management

9. **test_normalized_signal_three_way** (line 379)
   - Tests normalized signal across three implementations

10. **test_r1_authority_register_rows_are_live** (line 405)
    - Tests that R1 authority register rows are live

11. **test_r1_pymc_is_never_a_format_authority** (line 420)
    - Tests that R1 PyMC is never a format authority

---

## Verification Commands Used

**Count Test Functions:**
```bash
grep -n '^def test_' tests/test_native_python_byte_parity.py | wc -l
```

**List Test Functions:**
```bash
grep -n '^def test_' tests/test_native_python_byte_parity.py
```

---

## Test Function Analysis

### Test Categories

The 11 test functions cover the following areas:

1. **Zlib Stream Tests (2 tests)**
   - `test_zlib_stream_c0_c5` - C0 and C5 cases
   - `test_zlib_stream_c6_1mib` - C6 case with 1 MiB payload

2. **CRC32 Tests (1 test)**
   - `test_crc32_c0_c6` - C0 and C6 cases

3. **Reed-Solomon Tests (2 tests)**
   - `test_rs_blocks_three_way` - Three-way comparison
   - `test_ecc_reedsolo_equals_handrolled` - Implementation comparison

4. **Header Surface Tests (1 test)**
   - `test_header_surface_c0_c6` - C0 and C6 cases

5. **MEM3 Frame Tests (1 test)**
   - `test_mem3_frame_three_way_text` - Three-way comparison with text

6. **MC3M Tests (1 test)**
   - `test_mc3m_framing_and_slots` - Framing and slot management

7. **Normalized Signal Tests (1 test)**
   - `test_normalized_signal_three_way` - Three-way comparison

8. **Authority Tests (2 tests)**
   - `test_r1_authority_register_rows_are_live` - Live register rows
   - `test_r1_pymc_is_never_a_format_authority` - PyMC authority check

### Test Function Characteristics

- **Total Count:** 11 test functions
- **Total Lines:** 425 lines (file size)
- **Test Function Pattern:** All start with `def test_`
- **Test Framework:** pytest (implied by naming convention and file location)
- **Test Coverage:** zlib stream, CRC32, Reed-Solomon, headers, MEM3, MC3M, normalized signals, authority

---

## Test Function Details

### 1. test_zlib_stream_c0_c5

**Location:** Line 247
**Purpose:** Tests zlib stream compression for C0 and C5 cases with Rust backend
**Category:** Zlib Stream
**Parameters:** rust (pytest fixture)

### 2. test_zlib_stream_c6_1mib

**Location:** Line 257
**Purpose:** Tests zlib stream compression for C6 case with 1 MiB payload
**Category:** Zlib Stream
**Parameters:** rust, goldens (pytest fixtures)

### 3. test_crc32_c0_c6

**Location:** Line 271
**Purpose:** Tests CRC32 checksum for C0 and C6 cases
**Category:** CRC32
**Parameters:** rust (pytest fixture)

### 4. test_rs_blocks_three_way

**Location:** Line 284
**Purpose:** Tests Reed-Solomon blocks across three implementations (Rust, Python, etc.)
**Category:** Reed-Solomon
**Parameters:** rust (pytest fixture)

### 5. test_ecc_reedsolo_equals_handrolled

**Location:** Line 300
**Purpose:** Tests that ECC Reed-Solomon implementation matches handrolled version
**Category:** ECC Implementation
**Parameters:** None

### 6. test_header_surface_c0_c6

**Location:** Line 322
**Purpose:** Tests header surface for C0 and C6 cases
**Category:** Header Surface
**Parameters:** rust (pytest fixture)

### 7. test_mem3_frame_three_way_text

**Location:** Line 344
**Purpose:** Tests MEM3 frame across three implementations with text payload
**Category:** MEM3 Frame
**Parameters:** rust, goldens (pytest fixtures)

### 8. test_mc3m_framing_and_slots

**Location:** Line 364
**Purpose:** Tests MC3M framing and slot management
**Category:** MC3M
**Parameters:** rust (pytest fixture)

### 9. test_normalized_signal_three_way

**Location:** Line 379
**Purpose:** Tests normalized signal across three implementations
**Category:** Normalized Signal
**Parameters:** rust, goldens (pytest fixtures)

### 10. test_r1_authority_register_rows_are_live

**Location:** Line 405
**Purpose:** Tests that R1 authority register rows are live and accessible
**Category:** Authority
**Parameters:** None

### 11. test_r1_pymc_is_never_a_format_authority

**Location:** Line 420
**Purpose:** Tests that R1 PyMC is never a format authority (as required by C16)
**Category:** Authority
**Parameters:** None

---

## Conclusion

### Criterion 3 Test Function Count

- **File:** `tests/test_native_python_byte_parity.py`
- **Total Lines:** 425 lines
- **Total Test Functions:** 11

### Test Function Integrity

- ✅ All 11 test functions found
- ✅ Test function names follow pytest convention
- ✅ Test functions are properly defined with docstrings
- ✅ File is readable and accessible
- ✅ File size: 425 lines
- ✅ Coverage: zlib stream, CRC32, Reed-Solomon, headers, MEM3, MC3M, normalized signals, authority

**Final Result: PASS**

The test function count for Criterion 3 has been successfully completed. The file contains 11 test functions covering zlib stream, CRC32, Reed-Solomon, headers, MEM3, MC3M, normalized signals, and authority scenarios.

---

*Report generated by P5-C3-TEST-COUNT-S26 task*
