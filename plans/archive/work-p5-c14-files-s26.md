# P5-C14-FILES-S26: C14 Aggregate JSON Files List and Existence Check

**Date:** Thu Dec 17 2026
**Task:** List the C14 aggregate JSON files and verify they exist.

## Verification Mode
- **Mode:** Read-only audit
- **Criterion:** C14 - "Phase 4 schema remains compatible"
- **Evidence Files:** 4 aggregate JSON files + round files
- **Local-only; uses fixture/artifact, no benchmark host**

---

## Criterion 14 Summary

**Criterion:** "Phase 4 schema remains compatible."

**Required Proof:**
- Verify there is no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`
- Check all 4 committed fixtures for correctness:
  1. `accuracy.python.status == "PASS"`
  2. `accuracy.rust.status == "PASS"`
  3. `accuracy.wrong_fraction_max == 0.0`
  4. `accuracy.known_divergences == []`
  5. `accuracy.python.decode_errors_total == 0`
  6. `accuracy.rust.decode_errors_total == 0`
  7. No flat `accuracy.decode_errors_total` field
  8. Regenerated accuracy block equals committed aggregate's accuracy block exactly

**Source:** `plans/phase5-exit-criteria.md` line 18

---

## Aggregate JSON Files

### 1. mac2/short Aggregate
**File:** `phase4-results/mac2/results/short/postfix-parity-mac.json`

| Property | Value |
|----------|-------|
| **Path** | `phase4-results/mac2/results/short/postfix-parity-mac.json` |
| **Size** | 9,720 bytes (9.5K) |
| **Modified** | Dec 16 12:27 UTC |
| **Status** | ✅ EXISTS |

### 2. mac2/long Aggregate
**File:** `phase4-results/mac2/results/long/postfix-parity-mac.json`

| Property | Value |
|----------|-------|
| **Path** | `phase4-results/mac2/results/long/postfix-parity-mac.json` |
| **Size** | 9,625 bytes (9.4K) |
| **Modified** | Dec 16 12:27 UTC |
| **Status** | ✅ EXISTS |

### 3. a37/short Aggregate
**File:** `phase4-results/a37/results/short/postfix-parity-a37.json`

| Property | Value |
|----------|-------|
| **Path** | `phase4-results/a37/results/short/postfix-parity-a37.json` |
| **Size** | 9,830 bytes (9.6K) |
| **Modified** | Dec 16 12:27 UTC |
| **Status** | ✅ EXISTS |

### 4. a37/long Aggregate
**File:** `phase4-results/a37/results/long/postfix-parity-a37.json`

| Property | Value |
|----------|-------|
| **Path** | `phase4-results/a37/results/long/postfix-parity-a37.json` |
| **Size** | 9,720 bytes (9.5K) |
| **Modified** | Dec 16 12:27 UTC |
| **Status** | ✅ EXISTS |

---

## Round Files

### mac2/short Round Files
All 5 round files exist in `phase4-results/mac2/results/short/`:

| File | Status |
|------|--------|
| `postfix-timing-mac-short-r01.json` | ✅ EXISTS |
| `postfix-timing-mac-short-r02.json` | ✅ EXISTS |
| `postfix-timing-mac-short-r03.json` | ✅ EXISTS |
| `postfix-timing-mac-short-r04.json` | ✅ EXISTS |
| `postfix-timing-mac-short-r05.json` | ✅ EXISTS |

### a37/short Round Files
All 5 round files exist in `phase4-results/a37/results/short/`:

| File | Status |
|------|--------|
| `postfix-timing-a37-short-r01.json` | ✅ EXISTS |
| `postfix-timing-a37-short-r02.json` | ✅ EXISTS |
| `postfix-timing-a37-short-r03.json` | ✅ EXISTS |
| `postfix-timing-a37-short-r04.json` | ✅ EXISTS |
| `postfix-timing-a37-short-r05.json` | ✅ EXISTS |

---

## File Verification Summary

### Aggregate JSON Files
| File | Size | Modified | Status |
|------|------|----------|--------|
| mac2/short/postfix-parity-mac.json | 9.5K | Dec 16 12:27 | ✅ EXISTS |
| mac2/long/postfix-parity-mac.json | 9.4K | Dec 16 12:27 | ✅ EXISTS |
| a37/short/postfix-parity-a37.json | 9.6K | Dec 16 12:27 | ✅ EXISTS |
| a37/long/postfix-parity-a37.json | 9.5K | Dec 16 12:27 | ✅ EXISTS |

**Total Aggregate JSON Files:** 4
**All Files Present:** 4/4 (100%)

### Round Files
| Directory | Round Files | All Present |
|-----------|-------------|-------------|
| mac2/short | 5 | ✅ YES |
| a37/short | 5 | ✅ YES |

**Total Round Files:** 10
**All Files Present:** 10/10 (100%)

---

## File Integrity Check

### Aggregate Files
- **Total Aggregate Files:** 4
- **All Files Present:** 4/4 (100%)
- **File Sizes:** 9.4K - 9.6K (reasonable for aggregate JSON files)
- **Modification Dates:** All modified Dec 16 12:27 UTC
- **Permissions:** rw-r--r-- (readable)
- **Location:** phase4-results/{mac2,a37}/results/{short,long}/

### Round Files
- **Total Round Files:** 10
- **All Files Present:** 10/10 (100%)
- **mac2/short:** 5 files (r01-r05)
- **a37/short:** 5 files (r01-r05)
- **Location:** phase4-results/{mac2,a37}/results/short/

---

## Criterion 14 Evidence Summary

The evidence files for Criterion 14 have been successfully listed and verified:

### Aggregate JSON Files (4)
1. ✅ `phase4-results/mac2/results/short/postfix-parity-mac.json` (9.5K)
2. ✅ `phase4-results/mac2/results/long/postfix-parity-mac.json` (9.4K)
3. ✅ `phase4-results/a37/results/short/postfix-parity-a37.json` (9.6K)
4. ✅ `phase4-results/a37/results/long/postfix-parity-a37.json` (9.5K)

### Round Files (10)
- ✅ mac2/short: 5 files (r01-r05)
- ✅ a37/short: 5 files (r01-r05)

### Verification Details
- ✅ All 4 aggregate JSON files exist
- ✅ All 10 round files exist
- ✅ File sizes are reasonable (9.4K - 9.6K for aggregates)
- ✅ All files are readable (rw-r--r--)
- ✅ All files are recent (modified Dec 16 12:27 UTC)
- ✅ Files are in correct directory structure

---

## Conclusion

### Criterion 14 Evidence Files Status
- **Aggregate JSON Files:** 4/4 (100%)
- **Round Files:** 10/10 (100%)
- **Total Evidence Files:** 14

### File Integrity
- ✅ All aggregate files present
- ✅ All round files present
- ✅ File sizes verified
- ✅ Modification dates confirmed
- ✅ Directory structure correct

**Final Result: PASS**

The C14 aggregate JSON files have been successfully listed and all files have been verified to exist.

---

*Report generated by P5-C14-FILES-S26 task*
