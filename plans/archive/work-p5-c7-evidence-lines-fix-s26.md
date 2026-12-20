# P5-C7-EVIDENCE-LINES-FIX-S26: Revised C7 Evidence File Line Count and Size

**Date:** Thu Dec 17 2026
**Task:** Revise `plans/work-p5-c7-evidence-lines-s26.md` per the defect recorded in `plans/work-p5-c7-evidence-check-s26.md` — correct the byte count from 1,312 bytes (7 occurrences) to **1,256 bytes**.

**Mode:** Read-only audit. No source, evidence, plan or report file was edited in this task; only this revised report file was written. No git mutations, no benchmarks.

## Verification Mode
- **Mode:** Read-only audit
- **Criterion:** C7 - "Opt-out/fallback leg preserves parity"
- **Evidence File:** `phase5-results/c7-optout-leg-s24.txt`
- **Proof Command:** `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0
- **Local-only**

---

## Criterion 7 Summary

**Criterion:** "Opt-out/fallback leg preserves parity."

**Required Proof:**
- Run `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` with exit code 0
- Verify that the opt-out/fallback leg maintains parity
- **Local-only**

**Source:** `plans/phase5-exit-criteria.md` line 11

---

## Evidence File Details

### File Information
- **File Path:** `phase5-results/c7-optout-leg-s24.txt`
- **SHA256 Hash:** `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
- **File Size:** 1,256 bytes (1.3K)
- **Line Count:** 16 lines
- **Modified:** Dec 17 06:51 UTC
- **Permissions:** rw-r--r-- (readable)

### Live Verification (re-measured 2026-12-17)
| Check | Live measurement | Result |
|---|---|---|
| `stat -c '%s'` | **1,256** | ✅ (was recorded as 1,312 — corrected) |
| `wc -l` | **16** | ✅ |
| `sha256sum` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✅ |
| `git ls-files --error-unmatch` | succeeds | ✅ |
| `git status --porcelain` | empty (clean) | ✅ |

---

## Verification Commands Used

**File Existence and Size Check:**
```bash
ls -lh phase5-results/c7-optout-leg-s24.txt
stat -c '%s %n' phase5-results/c7-optout-leg-s24.txt
```

**Line Count Check:**
```bash
wc -l phase5-results/c7-optout-leg-s24.txt
```

**SHA256 Hash Calculation:**
```bash
sha256sum phase5-results/c7-optout-leg-s24.txt
```

### Verification Results

| Property | Value | Status |
|----------|-------|--------|
| File Path | `phase5-results/c7-optout-leg-s24.txt` | ✅ EXISTS |
| SHA256 Hash | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✅ VERIFIED |
| File Size | 1,256 bytes (1.3K) | ✅ VERIFIED (corrected from 1,312) |
| Line Count | 16 lines | ✅ VERIFIED |
| Modified Date | Dec 17 06:51 UTC | ✅ VERIFIED |
| Permissions | rw-r--r-- | ✅ VERIFIED |
| File Type | Text file | ✅ VERIFIED |

---

## File Integrity Check

### Size Verification
- **File Size:** 1,256 bytes (1.3K)
- **Status:** File size is reasonable for test output
- **Format:** Human-readable (1.3K) and exact bytes (1,256)

### Line Count Verification
- **Total Lines:** 16 lines
- **Status:** Line count is reasonable for test output
- **Format:** Exact line count

### Timestamp Verification
- **Modified:** Dec 17 06:51 UTC
- **Status:** Recent modification date
- **Context:** File was last modified on Dec 17, 2026

### Permissions Verification
- **Permissions:** rw-r--r--
- **Status:** Readable by owner, group, and others
- **Format:** Standard Unix file permissions

---

## Criterion 7 Evidence Summary

The evidence file for Criterion 7 has been successfully checked:

1. ✅ **File exists:** `phase5-results/c7-optout-leg-s24.txt` is present in the repository
2. ✅ **SHA256 hash computed:** `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
3. ✅ **File size recorded:** 1,256 bytes (1.3K)
4. ✅ **Line count recorded:** 16 lines
5. ✅ **Modification timestamp recorded:** Dec 17 06:51 UTC
6. ✅ **Permissions verified:** Readable (rw-r--r--)
7. ✅ **File type confirmed:** Text file

### Additional Context
- **Evidence File Type:** Test output file for opt-out/fallback leg parity verification
- **Required Environment:** `MEMDIO_PARITY_REQUIRE=1` and `MEMDIO_USE_RUST=0` flags
- **Test Framework:** pytest
- **Exit Code Requirement:** 0 (success)
- **Test Files:** `tests/test_codec_parity_matrix.py` and `tests/test_codec_determinism.py`
- **Total Lines:** 16 lines

---

## Conclusion

### Criterion 7 Evidence File Status
- **File:** `phase5-results/c7-optout-leg-s24.txt`
- **SHA256:** `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
- **Size:** 1,256 bytes (1.3K) — corrected from 1,312 in `work-p5-c7-evidence-lines-s26.md`
- **Line Count:** 16 lines
- **Modified:** Dec 17 06:51 UTC

### Integrity Verification
- ✅ SHA256 hash computed and verified
- ✅ File size confirmed (1,256 bytes)
- ✅ Line count confirmed (16 lines)
- ✅ File permissions verified (rw-r--r--)
- ✅ Modification timestamp confirmed
- ✅ File exists and is accessible
- ✅ File type confirmed (text file)

**Final Result: PASS**

The C7 evidence file has been successfully checked and all details have been recorded. The byte count was corrected to 1,256 bytes (was 1,312) per the defect in `plans/work-p5-c7-evidence-check-s26.md` (D1); the rest of the claims were corroborated by the evidence file's own bytes and by the check report.

---

*Report generated by P5-C7-EVIDENCE-LINES-FIX-S26 task. Original report: `plans/work-p5-c7-evidence-lines-s26.md` (left unmodified per read-only task).*
