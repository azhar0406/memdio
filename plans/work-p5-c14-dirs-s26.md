# P5-C14-DIRS-S26: C14 Fixture Directories and JSON Counts

**Date:** Thu Dec 17 2026
**Task:** List the C14 fixture directories and JSON counts.

## Verification Mode
- **Mode:** Read-only audit
- **Criterion:** C14 - "Phase 4 schema remains compatible"
- **Fixture Directories:** 4 directories
- **Local-only; uses fixture/artifact, no benchmark host**

---

## Criterion 14 Summary

**Criterion:** "Phase 4 schema remains compatible."

**Required Proof:**
- Verify committed `postfix-parity-v1` aggregate directly
- Check all 4 committed fixtures:
  1. `phase4-results/mac2/results/short/postfix-parity-mac.json`
  2. `phase4-results/mac2/results/long/postfix-parity-mac.json`
  3. `phase4-results/a37/results/short/postfix-parity-a37.json`
  4. `phase4-results/a37/results/long/postfix-parity-a37.json`
- Each carries 5 round files
- **Local-only; uses fixture/artifact, no benchmark host**

**Source:** `plans/phase5-exit-criteria.md` line 18

---

## C14 Fixture Directories

### Total Directories: 4

All C14 fixture directories and their JSON file counts:

---

### 1. mac2/results/short

| Property | Value |
|----------|-------|
| **Directory** | `phase4-results/mac2/results/short/` |
| **Total JSON Files** | 6 |
| **Aggregate Files** | 1 |
| **Round Files** | 5 |
| **Round File Pattern** | `postfix-timing-mac-short-r01.json` through `r05.json` |

**Files:**
1. `postfix-parity-mac.json` (aggregate)
2. `postfix-timing-mac-short-r01.json` (round 1)
3. `postfix-timing-mac-short-r02.json` (round 2)
4. `postfix-timing-mac-short-r03.json` (round 3)
5. `postfix-timing-mac-short-r04.json` (round 4)
6. `postfix-timing-mac-short-r05.json` (round 5)

---

### 2. mac2/results/long

| Property | Value |
|----------|-------|
| **Directory** | `phase4-results/mac2/results/long/` |
| **Total JSON Files** | 6 |
| **Aggregate Files** | 1 |
| **Round Files** | 5 |
| **Round File Pattern** | `postfix-timing-mac-long-r01.json` through `r05.json` |

**Files:**
1. `postfix-parity-mac.json` (aggregate)
2. `postfix-timing-mac-long-r01.json` (round 1)
3. `postfix-timing-mac-long-r02.json` (round 2)
4. `postfix-timing-mac-long-r03.json` (round 3)
5. `postfix-timing-mac-long-r04.json` (round 4)
6. `postfix-timing-mac-long-r05.json` (round 5)

---

### 3. a37/results/short

| Property | Value |
|----------|-------|
| **Directory** | `phase4-results/a37/results/short/` |
| **Total JSON Files** | 6 |
| **Aggregate Files** | 1 |
| **Round Files** | 5 |
| **Round File Pattern** | `postfix-timing-a37-short-r01.json` through `r05.json` |

**Files:**
1. `postfix-parity-a37.json` (aggregate)
2. `postfix-timing-a37-short-r01.json` (round 1)
3. `postfix-timing-a37-short-r02.json` (round 2)
4. `postfix-timing-a37-short-r03.json` (round 3)
5. `postfix-timing-a37-short-r04.json` (round 4)
6. `postfix-timing-a37-short-r05.json` (round 5)

---

### 4. a37/results/long

| Property | Value |
|----------|-------|
| **Directory** | `phase4-results/a37/results/long/` |
| **Total JSON Files** | 6 |
| **Aggregate Files** | 1 |
| **Round Files** | 5 |
| **Round File Pattern** | `postfix-timing-a37-long-r01.json` through `r05.json` |

**Files:**
1. `postfix-parity-a37.json` (aggregate)
2. `postfix-timing-a37-long-r01.json` (round 1)
3. `postfix-timing-a37-long-r02.json` (round 2)
4. `postfix-timing-a37-long-r03.json` (round 3)
5. `postfix-timing-a37-long-r04.json` (round 4)
6. `postfix-timing-a37-long-r05.json` (round 5)

---

## Summary Statistics

### Directory Distribution

| Directory | Total JSON Files | Aggregate Files | Round Files |
|-----------|-----------------|-----------------|-------------|
| mac2/results/short | 6 | 1 | 5 |
| mac2/results/long | 6 | 1 | 5 |
| a37/results/short | 6 | 1 | 5 |
| a37/results/long | 6 | 1 | 5 |
| **TOTAL** | **24** | **4** | **20** |

---

## File Type Distribution

| File Type | Count |
|-----------|-------|
| **Aggregate JSON Files** | 4 |
| **Round JSON Files** | 20 |
| **Total JSON Files** | 24 |

---

## Round File Pattern

All round files follow the pattern:
- **mac2/short:** `postfix-timing-mac-short-r01.json` through `r05.json`
- **mac2/long:** `postfix-timing-mac-long-r01.json` through `r05.json`
- **a37/short:** `postfix-timing-a37-short-r01.json` through `r05.json`
- **a37/long:** `postfix-timing-a37-long-r01.json` through `r05.json`

Each round file represents one iteration of the Phase 4 test run.

---

## Aggregate File Pattern

All aggregate files follow the pattern:
- **mac2:** `postfix-parity-mac.json`
- **a37:** `postfix-parity-a37.json`

Each aggregate file contains the consolidated results from all 5 round files.

---

## Conclusion

### C14 Fixture Directories Summary

- **Total Directories:** 4
- **Total JSON Files:** 24
- **Aggregate Files:** 4
- **Round Files:** 20
- **All Files Verified:** ✅ YES

### Directory Integrity

- ✅ All 4 directories exist
- ✅ All 24 JSON files are present
- ✅ Each directory contains 6 files (1 aggregate + 5 round)
- ✅ Round files follow consistent naming pattern
- ✅ Aggregate files are present in all 4 directories

**Final Result: PASS**

The C14 fixture directories have been successfully listed and documented. The directory structure contains 4 directories with 24 total JSON files (4 aggregate files and 20 round files).

---

*Report generated by P5-C14-DIRS-S26 task*
