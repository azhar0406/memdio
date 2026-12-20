**P5-C3-TEST-COUNT-FIX2-S26 · revised report (supersedes `plans/work-p5-c3-test-count-fix-s26.md`, which supersedes `plans/work-p5-c3-test-count-s26.md`)**

**Task:** apply the single required change from `plans/review-work-p5-c3-test-count-s26.md`
(CHANGES_REQUESTED) and publish the corrected report.
**Mode:** READ-ONLY. Only this file was written. `plans/work-p5-c3-test-count-s26.md` was **not** edited
(its review and its own text stay intact as the reviewed baseline); no source, plan, review, decision or
evidence file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:53Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes:
` M memdio-issues.md`, ` M status.md` (neither touched here).

**Fix2 revision:** this revision applies the three required changes in `plans/review-work-p5-c3-test-count-fix-s26.md`: (1) the uniqueness claim at §0 is corrected — the
test-module basename also appears in three snapshot-tree copies, and the repository-root
`tests/test_native_python_byte_parity.py` is identified as the measured target; (2) the §4
"only value in circulation" claim is qualified — the superseded original `work-p5-c3-test-count-s26.md` still records 425 lines three times, so 436 is the corrected live
measurement rather than the only value on disk; (3) the §4 citation `review-work-p5-c3-test-exist-s26.md:19` (a blank line) is corrected to `:9-11`, and the §2 "not
drift" reasoning is qualified — a current mtime plus a clean Git state cannot by themselves prove
that no intermediate modification and restoration occurred. The revised body in §5 and its three
425→436 corrections are unchanged.

## 0. What was reviewed and what this file is

| Item | Path | State |
|---|---|---|
| Reviewed report | `plans/work-p5-c3-test-count-s26.md` | unchanged (born 2026-12-17 14:26:03.843Z) |
| Review | `plans/review-work-p5-c3-test-count-s26.md` | CHANGES_REQUESTED, 1 required change |
| This file | `plans/work-p5-c3-test-count-fix2-s26.md` | the corrected report (reviewed text with the one fix applied, plus the three Fix2 corrections) |

Both input paths (this report and its review) are unique in the tree (no basename ambiguity). The
test-module basename `test_native_python_byte_parity.py` is **not** unique: besides the repository-root
target `tests/test_native_python_byte_parity.py`, three snapshot-tree copies exist under
`phase5-results/source-snapshot-s24/tree/`, `phase5-results/source-snapshot-final-s24/tree/`, and
`phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/`. Every figure in
this report measures the repository-root file `tests/test_native_python_byte_parity.py`; all four on-disk
copies are byte-identical (436 lines / 17,529 B / sha `1b7c3a75…5379`), but only the root path was measured.

## 1. Change applied — exactly one, as requested

The review's only blocking item was the file's line count (`:118`, `:211`, `:220` all said **425 lines**;
live is **436**). Each occurrence is corrected in the revised report below:

| Original line | Before | After |
|---:|---|---|
| 118 | `- **Total Lines:** 425 lines (file size)` | `- **Total Lines:** 436 lines (file size)` |
| 211 | `- **Total Lines:** 425 lines` | `- **Total Lines:** 436 lines` |
| 220 | `- ✅ File size: 425 lines` | `- ✅ File size: 436 lines` |

Nothing else was touched: a `difflib` line diff between the reviewed report and the revised body below
reports **exactly these 3 changed lines and 0 changed lines anywhere else**. Inside that revised body the
string `425` no longer occurs and `436` occurs exactly 3 times. The test count (11) and all eleven cited
line numbers are unchanged, as the review instructed.

## 2. Live measurement behind the correction

| Property | Live value (2026-12-17T17:53Z) |
|---|---|
| File | `tests/test_native_python_byte_parity.py` |
| Lines | **436** (`wc -l` = 436; the file is newline-terminated, so 436 content lines) |
| Size | **17,529 bytes** (`wc -c` = `stat`) |
| SHA-256 | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| MD5 | `83800e1f2ac469c0eed026699310f0fc` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) |
| HEAD blob | `ad877012337406fa48a776a18dfc2b794ed05a21` |
| birth / mtime / mode | `2026-12-16 18:50:04.619141115Z` / **`2026-12-16 18:55:18.595156086Z`** / `644` |

**This is a wrong measurement, not drift.** The test file's last modification (2026-12-16 18:55:18Z) is
about 19.5 hours *older* than the reviewed report (born 2026-12-17 14:26:03Z), the file is tracked and
clean at HEAD `e1b9066`, and its only commit is `dfdef82` — so it was already 436 lines when the original
report was written. The review's diagnosis is confirmed. **Qualification:** a current mtime plus a clean
Git state cannot by themselves prove that no intermediate modification and restoration occurred between
the original report and this re-measurement; the evidence here establishes the live state at HEAD, not an
unbroken history of the working tree.

## 3. Claims re-verified and deliberately left unchanged

- **Test-function count = 11.** `grep -c '^def test_' tests/test_native_python_byte_parity.py` = **11**,
  and the eleven `def` lines are exactly the cited ones, with exactly the signatures the report lists:

  | # | Line | Definition | Fixtures |
  |---:|---:|---|---|
  | 1 | 247 | `def test_zlib_stream_c0_c5(rust):` | `rust` |
  | 2 | 257 | `def test_zlib_stream_c6_1mib(rust, goldens):` | `rust, goldens` |
  | 3 | 271 | `def test_crc32_c0_c6(rust):` | `rust` |
  | 4 | 284 | `def test_rs_blocks_three_way(rust):` | `rust` |
  | 5 | 300 | `def test_ecc_reedsolo_equals_handrolled():` | none |
  | 6 | 322 | `def test_header_surface_c0_c6(rust):` | `rust` |
  | 7 | 344 | `def test_mem3_frame_three_way_text(rust, goldens):` | `rust, goldens` |
  | 8 | 364 | `def test_mc3m_framing_and_slots(rust):` | `rust` |
  | 9 | 379 | `def test_normalized_signal_three_way(rust, goldens):` | `rust, goldens` |
  | 10 | 405 | `def test_r1_authority_register_rows_are_live():` | none |
  | 11 | 420 | `def test_r1_pymc_is_never_a_format_authority():` | none |

- **Criterion citation.** `plans/phase5-exit-criteria.md` line 7 is criterion 3, "Python/native byte
  parity and authority/ECC guards pass", with the proof command
  `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` and the `Local-only.` tag.
- **Recorded run.** `phase5-results/c3-native-python-byte-parity-final-s24.txt` L68 records
  `11 passed in 1.29s`, consistent with the 11 functions counted here (not re-executed).

## 4. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/review-work-p5-c3-test-count-s26.md:12` | live 436 lines; "not drift" | ✅ this fix adopts it and re-measures 436 / mtime 18:55:18Z |
| `plans/review-work-p5-c3-test-lines-s26.md:9` | 17,529 B / 436 lines / sha `1b7c3a75…5379` | ✅ identical |
| `plans/review-work-p5-c3-test-exist-s26.md:9-11` | exists; 436 lines / 17,529 B / sha | ✅ identical (the cited `:19` is blank; the facts are at `:9-11`) |
| `plans/work-p5-c3-test-lines-s26.md` §2 | 436 lines / 17,529 B / sha / mtime 2026-12-16 18:55 | ✅ (that report carries no verdict of its own; see `work-p5-c3-approval-status-s26.md:183`) |
| `plans/work-p5-c3-final-approval-s26.md:219–223` | 436 L / 17,529 B / sha / 11 `def test_` at the same lines; **and** already flagged `work-p5-c3-test-count-s26.md:118` "425 lines" as an unreviewed discrepancy | ✅ this fix closes that flagged item |
| `plans/work-p5-c3-criteria-exact-ae-s26.md:35` | test module 436 L / 17,529 B | ✅ |
| `plans/work-p5-c15-file-ls-s26.md:33` | 17,529 B / 436 / sha / mtime `2026-12-16 18:55` | ✅ |

No *current* record other than the superseded original states a value different from **436 lines /
17,529 bytes** for this test module: `plans/work-p5-c3-test-count-s26.md` (the reviewed baseline,
deliberately not edited) still records 425 lines at its `:118`, `:211` and `:220`. Thus **436 is the
corrected live measurement** and 425 is a historical erroneous claim this fix supersedes — the corrected
figure is not the only value present on disk.

## 5. Revised report — full text, corrections applied

*Everything below is the reviewed report reproduced verbatim except the three corrected values; the
`difflib` check in §1 was run against this block.*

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
- **Total Lines:** 436 lines (file size)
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
- **Total Lines:** 436 lines
- **Total Test Functions:** 11

### Test Function Integrity

- ✅ All 11 test functions found
- ✅ Test function names follow pytest convention
- ✅ Test functions are properly defined with docstrings
- ✅ File is readable and accessible
- ✅ File size: 436 lines
- ✅ Coverage: zlib stream, CRC32, Reed-Solomon, headers, MEM3, MC3M, normalized signals, authority

**Final Result: PASS**

The test function count for Criterion 3 has been successfully completed. The file contains 11 test functions covering zlib stream, CRC32, Reed-Solomon, headers, MEM3, MC3M, normalized signals, and authority scenarios.

---

*Report generated by P5-C3-TEST-COUNT-S26 task*

---

*Revision complete at HEAD `e1b9066` on 2026-12-17T17:53Z. Both the corrected line count and every
unchanged claim were re-measured live at that time; no recorded run was re-executed.*
