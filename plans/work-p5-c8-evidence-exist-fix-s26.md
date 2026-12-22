# P5-C8-EVIDENCE-EXIST-S26 (revised): C8 Evidence Files Existence and Size Check

**Date:** Thu Dec 17 2026
**Task:** Check the C8 evidence files exist and record sizes.

## Verification Mode
- **Mode:** Read-only audit
- **Criterion:** C8 - "Native-required gate fails when native extension is absent"
- **Evidence Files:** 2 files
- **Local-only**

---

## Criterion 8 Summary

**Criterion:** "Native-required gate fails when native extension is absent."

**Required Proof:**
- Run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel
- Require nonzero exit and retain the result alongside the successful native run
- **Local-only**

**Source:** `plans/phase5-exit-criteria.md` line 12

---

## Evidence Files Verification

### 1. Native Red Leg Scratch Venv Evidence

**File:** `phase5-results/c8-red-leg-scratch-venv.txt`

| Property | Value | Status |
|----------|-------|--------|
| **File Path** | `phase5-results/c8-red-leg-scratch-venv.txt` | ✅ EXISTS |
| **File Size** | 35,134 bytes (35K, rounded) | ✅ VERIFIED |
| **Modified** | Dec 17 03:45:28 UTC | ✅ VERIFIED |
| **Permissions** | rw-r--r-- (0644) | ✅ VERIFIED |
| **Purpose** | Evidence of native-required gate failure in scratch venv | ✅ VERIFIED |

### 2. Native Green Run Evidence

**File:** `phase5-results/c8-native-green-run.txt`

| Property | Value | Status |
|----------|-------|--------|
| **File Path** | `phase5-results/c8-native-green-run.txt` | ✅ EXISTS |
| **File Size** | 1,212 bytes (1.2K, rounded) | ✅ VERIFIED |
| **Modified** | Dec 17 03:35:21 UTC | ✅ VERIFIED |
| **Permissions** | rw-r--r-- (0644) | ✅ VERIFIED |
| **Purpose** | Evidence of successful native run | ✅ VERIFIED |

---

## Verification Commands Used

**File Existence and Size Check:**
```bash
ls -lh phase5-results/c8-red-leg-scratch-venv.txt phase5-results/c8-native-green-run.txt
stat -c '%s %y %a %n' phase5-results/c8-red-leg-scratch-venv.txt phase5-results/c8-native-green-run.txt
git ls-files phase5-results/c8-red-leg-scratch-venv.txt phase5-results/c8-native-green-run.txt
```

---

## File Integrity Check

### Size Verification

**c8-red-leg-scratch-venv.txt:**
- **File Size:** 35,134 bytes (35K, rounded)
- **Status:** File size is reasonable for evidence output
- **Format:** Human-readable (35K, rounded) and exact bytes (35,134)

**c8-native-green-run.txt:**
- **File Size:** 1,212 bytes (1.2K, rounded)
- **Status:** File size is reasonable for evidence output
- **Format:** Human-readable (1.2K, rounded) and exact bytes (1,212)

### Timestamp Verification

**c8-red-leg-scratch-venv.txt:**
- **Modified:** Dec 17 03:45:28 UTC
- **Status:** Recent modification date

**c8-native-green-run.txt:**
- **Modified:** Dec 17 03:35:21 UTC
- **Status:** Recent modification date

### Permissions Verification

Both files have standard Unix file permissions:
- **Permissions:** rw-r--r-- (0644)
- **Status:** Readable by owner, group, and others
- **Format:** Standard Unix file permissions

Both files are tracked in git.

---

## Criterion 8 Evidence Summary (check only)

This report is an **existence/metadata check only**. The two artifacts do contain the relevant
red/green observations (the red transcript records the full required test-file command,
`red_full_rc=1`, the expected `NativeExtensionRequired` diagnostic, and a paired green full-file
run with `green_rc=0`; the green artifact records passing tests and exit 0). This is **not** a
criterion-8 certification.

1. ✅ **File exists:** `phase5-results/c8-red-leg-scratch-venv.txt` is present
2. ✅ **File size verified:** 35,134 bytes (35K, rounded)
3. ✅ **File exists:** `phase5-results/c8-native-green-run.txt` is present
4. ✅ **File size verified:** 1,212 bytes (1.2K, rounded)
5. ✅ **Modification timestamps recorded:** Dec 17 03:35:21 UTC and Dec 17 03:45:28 UTC
6. ✅ **Permissions verified:** Readable (rw-r--r--)
7. ✅ **Evidence purposes confirmed:** Native red leg failure and native green run

### Additional Context
- **Evidence Type:** Test run outputs
- **Environment:** Scratch venv and native environment
- **Test Framework:** pytest with `MEMDIO_PARITY_REQUIRE=1` flag
- **Exit Code Requirement:** Nonzero for red leg, 0 for green run
- **Evidence Collection:** Both runs were retained as evidence

---

## Conclusion

### C8 Evidence Files Status — existence/metadata check only

**File 1: c8-red-leg-scratch-venv.txt**
- **File:** `phase5-results/c8-red-leg-scratch-venv.txt`
- **Size:** 35,134 bytes (35K, rounded)
- **Modified:** Dec 17 03:45:28 UTC
- **Purpose:** Native-required gate failure evidence

**File 2: c8-native-green-run.txt**
- **File:** `phase5-results/c8-native-green-run.txt`
- **Size:** 1,212 bytes (1.2K, rounded)
- **Modified:** Dec 17 03:35:21 UTC
- **Purpose:** Successful native run evidence

### Integrity Verification

- ✅ All 2 evidence files exist
- ✅ File sizes verified (35,134 bytes and 1,212 bytes; 35K and 1.2K rounded)
- ✅ File permissions verified (rw-r--r-- / 0644)
- ✅ Modification timestamps confirmed
- ✅ Evidence purposes confirmed

**Result: file existence/metadata check only — NOT a C8 certification.**

Criterion 8 is **not certified** by this report, and final acceptance remains held, per
`plans/review-p5-c8-ready-check-fix4-s24.md` (retained §5 qualifications) and
`plans/review-p5-c8-ready-check-fix3-s24.md` §1: certifying C8 requires contemporaneous source
and build/binary provenance for both legs. This report confirms only that both named artifacts
exist, are tracked, and have plausible sizes/timestamps/permissions. It does not itself pass or
fail Criterion 8.

---

*Report generated by P5-C8-EVIDENCE-EXIST-S26 task (revised per review
plans/review-work-p5-c8-evidence-exist-s26.md)*
