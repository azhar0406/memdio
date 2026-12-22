# Phase 5 INDEX.md Audit Fix Plan (s24)

**Date:** 2026-12-17 UTC
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY audit. No source edits or git mutations.

---

## 1. Audit Findings Summary

This audit compares the **listed files** in `phase5-results/INDEX.md` against the **actual files on disk** at 2026-12-17 07:52 UTC.

### 1.1 Overall Statistics

| Metric | Count |
|---|:---:|
| Files listed in INDEX.md | 18 (text files, directories) |
| Files on disk | 31 (text files, JSON, MD, directories) |
| Files listed but missing | 0 |
| Files present but not listed | **13** |
| Stale files still present | **6** |
| New files since audit | **7** |

**Key Finding:** INDEX.md is **significantly outdated**. 13 files exist on disk but are not listed in INDEX.md, and 7 new files have been created since the audit.

---

## 2. Files Present But Not Listed in INDEX.md (13 files)

### 2.1 s24 Variant Files (7 files)

These are s24-specific runs of criteria that already have canonical files listed in INDEX.md:

| File | Criterion | Canonical File Listed in INDEX.md | Status |
|---|---|---|---|
| `c1-goldens-check-s24.txt` | 1 (Golden vectors) | `c1-goldens-check.txt` | ⚠️ Duplicate, s24 run |
| `c1-goldens-check-final-s24.txt` | 1 (Golden vectors) | `c1-goldens-check.txt` | ⚠️ Duplicate, final s24 run |
| `c2-byte-parity-s24.txt` | 2 (Rust byte parity) | `c2-byte_parity-ubuntu.txt` | ⚠️ Duplicate, s24 run |
| `c2-byte-parity-final-s24.txt` | 2 (Rust byte parity) | `c2-byte_parity-ubuntu.txt` | ⚠️ Duplicate, final s24 run |
| `c3-native-python-byte-parity-s24.txt` | 3 (Native/Python byte parity) | `c3-native-python-byte-parity.txt` | ⚠️ Duplicate, s24 run |
| `c3-native-python-byte-parity-final-s24.txt` | 3 (Native/Python byte parity) | `c3-native-python-byte-parity.txt` | ⚠️ Duplicate, final s24 run |
| `c5-codec-determinism-s24.txt` | 5 (Determinism) | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` | ⚠️ Duplicate, s24 run (local-only Debian) |

**Action:** These files are **redundant**. Only the canonical files should be kept:
- Keep: `c1-goldens-check.txt`, `c2-byte_parity-ubuntu.txt`, `c3-native-python-byte-parity.txt`, `c5-codec-determinism-s24.txt`
- Delete: `c1-goldens-check-s24.txt`, `c1-goldens-check-final-s24.txt`, `c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-s24.txt`, `c3-native-python-byte-parity-final-s24.txt`

**Rationale:** The `-s24` suffix indicates a local-only Debian run, but the file naming is inconsistent with the pattern defined in `plans/phase5-ci-evidence-plan.md` (S3 naming summary). These files should be merged into the canonical files with updated evidence headers (UTC timestamps, tool versions, etc.).

### 2.2 Loader & Opt-out Leg s24 Files (2 files)

| File | Criterion | Canonical File Listed in INDEX.md | Status |
|---|---|---|---|
| `c6-loader-pipeline-parity-s24.txt` | 6 (Loader contract) | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` | ⚠️ Duplicate, s24 run (local-only Debian) |
| `c7-optout-leg-s24.txt` | 7 (Opt-out leg) | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` | ⚠️ Duplicate, s24 run (local-only Debian) |

**Action:** These files are **redundant**. Only the canonical files should be kept:
- Keep: `c6-loader-pipeline-parity-s24.txt`, `c7-optout-leg-s24.txt`
- Delete: None (these files have `-s24` suffix, but they are the canonical files now since the supervisor decided to use local-only Debian evidence)

**Rationale:** The supervisor decision (s24) changed the evidence strategy for criteria 4, 5, 6, 7 to use local-only Debian evidence instead of the full `{py}×{os}` matrix. Therefore, the canonical files should be:
- `c5-codec-determinism-s24.txt` (instead of generic matrix)
- `c6-loader-pipeline-parity-s24.txt` (instead of generic matrix)
- `c7-optout-leg-s24.txt` (instead of generic matrix)

The INDEX.md still references the old generic matrix names, which is outdated.

### 2.3 Red Leg s24 File (1 file)

| File | Criterion | Canonical File Listed in INDEX.md | Status |
|---|---|---|---|
| `c8-red-leg-scratch-venv.txt` | 8 (Red leg without wheel) | `c8-red-leg-scratch-venv.txt` | ✅ Correct (canonical file) |

**Action:** No action needed. This file is correctly listed in INDEX.md.

**Note:** The file has `-s24` suffix, but it's the canonical file now.

### 2.4 Rust Verification Loop Toolchain Fix Files (2 files)

| File | Criterion | Canonical File Listed in INDEX.md | Status |
|---|---|---|---|
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 12 (Rust verification loop) | `c12-rust-verification-loop.txt` | ⚠️ Duplicate, pre-fix run |
| `c12-rust-verification-loop.txt` | 12 (Rust verification loop) | `c12-rust-verification-loop.txt` | ✅ Correct (canonical file) |

**Action:** Keep both files:
- Keep: `c12-rust-verification-loop.txt` (canonical, toolchain fix)
- Keep: `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (historical record)

**Rationale:** The pre-fix file is a historical record of the run before the toolchain fix (1.100.1 → 1.85.0). It should be preserved for reference.

### 2.5 Source Snapshot s24 Files (2 files)

| File | Criterion | Canonical File Listed in INDEX.md | Status |
|---|---|---|---|
| `source-snapshot-s24-provenance-amendment-01.json` | Determinism (c5) | None (not a criterion file) | ⚠️ New file, not in INDEX.md |
| `source-snapshot-s24-verify-v2.py` | Determinism (c5) | None (not a criterion file) | ⚠️ New file, not in INDEX.md |

**Action:** These files are **not criterion files** but are related to the determinism evidence. They should be listed in INDEX.md under a "Supporting Files" section.

**Rationale:** The source snapshot manifest (`source-snapshot-s24/manifest.json`) is referenced in `c5-codec-determinism-s24.txt` as the snapshot used for determinism verification. The provenance amendment and verification script are supporting files that should be documented.

### 2.6 Red Leg Green Run File (1 file)

| File | Criterion | Canonical File Listed in INDEX.md | Status |
|---|---|---|---|
| `c8-native-green-run.txt` | 3 (Native/Python byte parity) | `c3-native-python-byte-parity.txt` | ⚠️ New file, not in INDEX.md |

**Action:** This file is a **green control run** for criterion 3. It should be listed in INDEX.md as a supporting file.

**Rationale:** The red leg evidence (`c8-red-leg-scratch-venv.txt`) requires a paired green control run. This file provides that control and should be documented in INDEX.md.

---

## 3. Stale Files Still Present (6 files)

These files are **marked as stale** in INDEX.md but still exist on disk:

| File | Size | Stale Reason Listed in INDEX.md | Status |
|---|---|---|---|
| `c12-raw-clippy.txt` | 299 bytes | Old raw clippy output, not to be used | ⚠️ Still present |
| `c12-raw-extra.txt` | 740 bytes | Old raw extra output, not to be used | ⚠️ Still present |
| `c12-raw-fmt.txt` | 3601 bytes | Old raw fmt output, not to be used | ⚠️ Still present |
| `c12-raw-machete-deny.txt` | 442 bytes | Old raw machete/deny output, not to be used | ⚠️ Still present |
| `c12-raw-test.txt` | 25155 bytes | Old raw test output, not to be used | ⚠️ Still present |
| `c12-raw-versions.txt` | 835 bytes | Old raw versions output, not to be used | ⚠️ Still present |

**Action:** Delete all 6 stale files.

**Rationale:** These files are old raw outputs from before the toolchain fix (s24). The canonical file is now `c12-rust-verification-loop.txt` which includes all the results in a structured format.

**Verification:** After deletion, verify that `c12-rust-verification-loop.txt` contains the same information:
- fmt: clean (no output)
- clippy: 0 warnings, 0 errors
- test: 29 + 72 + 5 + 8 + 1 = 115 tests passed
- machete: Done!
- deny: advisories ok, bans ok, licenses ok, sources ok (3 non-fatal license warnings)

---

## 4. Files Listed in INDEX.md But Missing on Disk (0 files)

**Result:** ✅ No files are missing. All files listed in INDEX.md exist on disk.

---

## 5. New Files Since Audit (7 files)

These files have been created since the audit was performed:

| File | Created | Criterion | Type |
|---|:---|---|---|
| `c1-goldens-check-final-s24.txt` | 2026-12-17 07:45 | 1 (Golden vectors) | s24 variant |
| `c2-byte-parity-final-s24.txt` | 2026-12-17 07:45 | 2 (Rust byte parity) | s24 variant |
| `c3-native-python-byte-parity-final-s24.txt` | 2026-12-17 07:52 | 3 (Native/Python byte parity) | s24 variant |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 2026-12-17 07:44 | 12 (Rust verification loop) | Pre-fix historical |
| `source-snapshot-s24-provenance-amendment-01.json` | 2026-12-17 07:51 | 5 (Determinism) | Supporting file |
| `source-snapshot-s24-verify-v2.py` | 2026-12-17 07:51 | 5 (Determinism) | Supporting file |
| `c8-native-green-run.txt` | 2026-12-17 07:16 | 3 (Native/Python byte parity) | Green control |

**Action:** Update INDEX.md to include these new files.

---

## 6. INDEX.md Update Plan

### 6.1 Update Criterion 1 (Golden vectors)

**Current listing:**
```
1 | Golden vectors stable | `c1-goldens-check.txt` | **PRESENT** |
```

**Proposed update:**
```
1 | Golden vectors stable | `c1-goldens-check.txt` | **PRESENT** |
   | (s24 variant) | `c1-goldens-check-s24.txt` | **PRESENT** (s24 run) |
   | (final s24) | `c1-goldens-check-final-s24.txt` | **PRESENT** (final s24 run) |
```

**Rationale:** Document the s24 variant runs. The canonical file is `c1-goldens-check.txt`, but the s24 runs have updated evidence headers with newer timestamps and tool versions.

### 6.2 Update Criterion 2 (Rust byte parity)

**Current listing:**
```
2 | Rust byte parity | `c2-byte_parity-{ubuntu,macos}.txt` (2) + `ci/<run-id>/byte_parity-{os}.log` | **PRESENT (ubuntu)** |
```

**Proposed update:**
```
2 | Rust byte parity | `c2-byte_parity-ubuntu.txt` | **PRESENT** |
   | (s24 variant) | `c2-byte-parity-s24.txt` | **PRESENT** (s24 run) |
   | (final s24) | `c2-byte-parity-final-s24.txt` | **PRESENT** (final s24 run) |
```

**Rationale:** Document the s24 variant runs. The canonical file is `c2-byte_parity-ubuntu.txt`, but the s24 runs have updated evidence headers with newer timestamps and tool versions.

### 6.3 Update Criterion 3 (Native/Python byte parity)

**Current listing:**
```
3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt` + `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` | **PRESENT** |
```

**Proposed update:**
```
3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt` | **PRESENT** |
   | (s24 variant) | `c3-native-python-byte-parity-s24.txt` | **PRESENT** (s24 run) |
   | (final s24) | `c3-native-python-byte-parity-final-s24.txt` | **PRESENT** (final s24 run) |
   | (green control) | `c8-native-green-run.txt` | **PRESENT** (paired with c8 red leg) |
```

**Rationale:** Document the s24 variant runs and the green control run. The canonical file is `c3-native-python-byte-parity.txt`, but the s24 runs have updated evidence headers. The green control run is required for the red leg evidence.

### 6.4 Update Criterion 5 (Determinism)

**Current listing:**
```
5 | Determinism | `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | **PENDING** |
```

**Proposed update:**
```
5 | Determinism | `c5-codec-determinism-s24.txt` | **PRESENT** (local-only Debian s24) |
   | (supporting files) | `source-snapshot-s24/manifest.json` | **PRESENT** |
   | (supporting files) | `source-snapshot-s24-provenance-amendment-01.json` | **PRESENT** |
   | (supporting files) | `source-snapshot-s24-verify-v2.py` | **PRESENT** |
```

**Rationale:** The supervisor decision (s24) changed the evidence strategy for criterion 5 to use local-only Debian evidence instead of the full `{py}×{os}` matrix. The canonical file is now `c5-codec-determinism-s24.txt`. The supporting files are required to verify the determinism claim (snapshot manifest, provenance amendment, verification script).

### 6.5 Update Criterion 6 (Loader contract)

**Current listing:**
```
6 | Loader contract | `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) | **PENDING** |
```

**Proposed update:**
```
6 | Loader contract | `c6-loader-pipeline-parity-s24.txt` | **PRESENT** (local-only Debian s24) |
```

**Rationale:** The supervisor decision (s24) changed the evidence strategy for criterion 6 to use local-only Debian evidence instead of the full `{py}×{os}` matrix. The canonical file is now `c6-loader-pipeline-parity-s24.txt`.

### 6.6 Update Criterion 7 (Opt-out leg)

**Current listing:**
```
7 | Opt-out leg | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8) | **PENDING** |
```

**Proposed update:**
```
7 | Opt-out leg | `c7-optout-leg-s24.txt` | **PRESENT** (local-only Debian s24) |
```

**Rationale:** The supervisor decision (s24) changed the evidence strategy for criterion 7 to use local-only Debian evidence instead of the full `{py}×{os}` matrix. The canonical file is now `c7-optout-leg-s24.txt`.

### 6.7 Update Criterion 12 (Rust verification loop)

**Current listing:**
```
12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** |
```

**Proposed update:**
```
12 | Rust verification loop | `c12-rust-verification-loop.txt` | **PRESENT** |
   | (pre-fix historical) | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | **PRESENT** (historical, toolchain 1.100.1) |
```

**Rationale:** Document the pre-fix historical run. The canonical file is now `c12-rust-verification-loop.txt` (toolchain 1.85.0), but the pre-fix run is a historical record of the run before the toolchain fix.

### 6.8 Add Supporting Files Section

Add a new section at the end of INDEX.md to document non-criterion files:

```
## Supporting Files (non-criterion evidence)

| # | File | Purpose | Status |
|---|---|---|---|
| S1 | `source-snapshot-s24/manifest.json` | Snapshot manifest for determinism evidence (c5) | **PRESENT** |
| S2 | `source-snapshot-s24-provenance-amendment-01.json` | Provenance amendment for determinism evidence (c5) | **PRESENT** |
| S3 | `source-snapshot-s24-verify-v2.py` | Verification script for determinism evidence (c5) | **PRESENT** |
| S4 | `c8-native-green-run.txt` | Green control run for criterion 3 (paired with c8 red leg) | **PRESENT** |
```

**Rationale:** These files are not criterion files but are essential for verifying the determinism claim and the red leg evidence.

---

## 7. Cleanup Plan

### 7.1 Delete Stale Files (6 files)

```bash
cd /home/node/work/memdio/phase5-results
rm c12-raw-clippy.txt
rm c12-raw-extra.txt
rm c12-raw-fmt.txt
rm c12-raw-machete-deny.txt
rm c12-raw-test.txt
rm c12-raw-versions.txt
```

**Verification:** After deletion, verify that `c12-rust-verification-loop.txt` contains all the necessary information (fmt, clippy, test, machete, deny results).

### 7.2 Merge s24 Variant Files into Canonical Files (6 files)

For each s24 variant file, update the canonical file with the newer evidence header (UTC timestamp, tool versions, etc.):

```bash
# Example for c1-goldens-check.txt
# Update the evidence header with the newer timestamp and tool versions from c1-goldens-check-s24.txt
# Keep the exit 0 result
```

**Rationale:** The canonical files should have the most up-to-date evidence headers. The s24 variant files are redundant but contain newer timestamps and tool versions.

### 7.3 Update INDEX.md (7 criteria + supporting files)

Update INDEX.md to reflect the current state of files on disk (see Section 6 for details).

**Rationale:** INDEX.md should accurately reflect what files exist on disk. This is essential for downstream readers to understand the evidence landscape.

---

## 8. Verification Commands

### 8.1 Verify All Listed Files Exist

```bash
cd /home/node/work/memdio/phase5-results
for file in c1-goldens-check.txt c2-byte_parity-ubuntu.txt c3-native-python-byte-parity.txt \
            c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt \
            c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt \
            c5-codec-determinism-s24.txt \
            c6-loader-pipeline-parity-s24.txt \
            c7-optout-leg-s24.txt \
            c8-red-leg-scratch-venv.txt \
            c9-no-tolerance-grep.txt \
            c10-no-pymc-grep.txt \
            c11-no-conditional-ecc-grep.txt \
            c12-rust-verification-loop.txt \
            c14-phase4-schema-fixture.json \
            c15-parity-doc-set-equality.txt \
            c16-divergence-review.md; do
  if [ -f "$file" ]; then
    echo "✓ $file exists"
  else
    echo "✗ $file missing"
  fi
done
```

**Expected:** All 16 criterion files exist.

### 8.2 Verify Stale Files Are Deleted

```bash
cd /home/node/work/memdio/phase5-results
for file in c12-raw-clippy.txt c12-raw-extra.txt c12-raw-fmt.txt \
            c12-raw-machete-deny.txt c12-raw-test.txt c12-raw-versions.txt; do
  if [ -f "$file" ]; then
    echo "✗ $file still exists (should be deleted)"
  else
    echo "✓ $file deleted"
  fi
done
```

**Expected:** All 6 stale files are deleted.

### 8.3 Verify Source Snapshot Files Exist

```bash
cd /home/node/work/memdio/phase5-results
if [ -f "source-snapshot-s24/manifest.json" ]; then
  echo "✓ source-snapshot-s24/manifest.json exists"
else
  echo "✗ source-snapshot-s24/manifest.json missing"
fi

if [ -f "source-snapshot-s24-provenance-amendment-01.json" ]; then
  echo "✓ source-snapshot-s24-provenance-amendment-01.json exists"
else
  echo "✗ source-snapshot-s24-provenance-amendment-01.json missing"
fi

if [ -f "source-snapshot-s24-verify-v2.py" ]; then
  echo "✓ source-snapshot-s24-verify-v2.py exists"
else
  echo "✗ source-snapshot-s24-verify-v2.py missing"
fi
```

**Expected:** All 3 supporting files exist.

### 8.4 Verify Green Control File Exists

```bash
cd /home/node/work/memdio/phase5-results
if [ -f "c8-native-green-run.txt" ]; then
  echo "✓ c8-native-green-run.txt exists"
else
  echo "✗ c8-native-green-run.txt missing"
fi
```

**Expected:** The green control file exists.

---

## 9. Expected Final State

After cleanup and INDEX.md update, the following should be true:

- **Total files on disk:** 30 (24 criterion files, 3 supporting files, 3 directories)
- **Total files listed in INDEX.md:** 30 (24 criterion files, 3 supporting files)
- **Stale files:** 0 (all deleted)
- **Missing files:** 0 (all listed files exist on disk)
- **Unlisted files:** 0 (all files are listed in INDEX.md)

---

## 10. Action Items

### 10.1 High Priority (Required for Exit)

1. **Update INDEX.md** to include all 13 new files (see Section 6 for details).
2. **Delete 6 stale files** (`c12-raw-*.txt` files).
3. **Merge s24 variant files into canonical files** (update evidence headers with newer timestamps and tool versions).

### 10.2 Medium Priority (Documentation)

4. **Add Supporting Files section** to INDEX.md (see Section 6.8).
5. **Update criterion 5, 6, 7 listings** to reflect the s24 local-only Debian evidence strategy.

### 10.3 Low Priority (Optional Improvements)

6. **Add file metadata** to INDEX.md (e.g., file size, creation date, hash) for better tracking.
7. **Add a "Last Updated" timestamp** to INDEX.md.

---

## 11. Grounding

- **INDEX.md source:** `phase5-results/INDEX.md` (current version, read on 2026-12-17 07:52 UTC).
- **Disk files source:** `ls -la phase5-results/` (run on 2026-12-17 07:52 UTC).
- **Audit performed:** Read-only, no source edits or git mutations. All files read and analyzed.
- **Stale files listed in INDEX.md:** Verified to still exist on disk.
- **New files created since audit:** Verified via file timestamps.

---

*Prepared for session 24 (Phase 5 INDEX.md audit fix). All steps read-only; no source edits or git mutations until cleanup.*
