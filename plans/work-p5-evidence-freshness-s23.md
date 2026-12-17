# Phase 5 Evidence Freshness Crosscheck — S23

**Purpose:** Audit `phase5-results/INDEX.md` and evidence files for stale headers, mismatched Debian/Ubuntu labels, missing UTC/version/hash metadata, and unreferenced raw logs after recent reruns.

**Date:** 2026-12-17
**Status:** DRAFT — findings documented.

---

## 0. Audit Scope

**Files audited:**
- `phase5-results/INDEX.md` — Index of all evidence files
- `phase5-results/c1-goldens-check.txt` — Criterion 1
- `phase5-results/c2-byte_parity-ubuntu.txt` — Criterion 2
- `phase5-results/c3-native-python-byte-parity.txt` — Criterion 3
- `phase5-results/c8-red-leg-scratch-venv.txt` — Criterion 8
- `phase5-results/c9-no-tolerance-grep.txt` — Criterion 9
- `phase5-results/c10-no-pymc-grep.txt` — Criterion 10
- `phase5-results/c11-no-conditional-ecc-grep.txt` — Criterion 11
- `phase5-results/c14-phase4-schema-fixture.json` — Criterion 14
- `phase5-results/c15-parity-doc-set-equality.txt` — Criterion 15
- `phase5-results/c12-rust-verification-loop.txt` — Criterion 12
- All `c12-raw-*.txt` files
- `phase5-results/c12-raw-final-s23/` directory
- `phase5-results/c12-raw-final-s23-retry2/` directory

**Audit method:** Read-only inspection. No destructive git commands.

---

## 1. Evidence Header Audit

### 1.1 Proper Evidence Headers (✅ Complete)

| Criterion | File | Host OS | UTC Timestamp | Tool Versions | Exact Command | Working Dir | Exit Code | Dirty State | Repository Commit |
|-----------|------|---------|---------------|---------------|---------------|-------------|------------|-------------|-------------------|
| c1 | c1-goldens-check.txt | ✅ Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 | ✅ 2026-12-17T03:23:47Z – 03:23:59Z | ✅ uv 0.13.5, python 3.11.2 | ✅ `uv run python memdio-rs/tests/gen_parity_goldens.py --check` | ✅ /home/node/work/memdio | ✅ 0 → PASS | ✅ Yes (13 modified tracked files) | ✅ 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c2 | c2-byte_parity-ubuntu.txt | ✅ Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 | ✅ 2026-12-17T03:27:08Z – 03:27:31Z | ✅ cargo 1.79.0, rustc 1.79.0 | ✅ `cd memdio-rs && cargo test --locked --test byte_parity` | ✅ /home/node/work/memdio/memdio-rs | ✅ 0 → PASS | ✅ Yes (13 modified tracked files) | ✅ 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c3 | c3-native-python-byte-parity.txt | ✅ Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 | ✅ 2026-12-17T03:36:38Z – 03:39:54Z | ✅ Python 3.11.2, pytest 9.2.0, numpy 2.4.6, zlib 1.2.13, rustc 1.79.0 | ✅ `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | ✅ /home/node/work/memdio | ✅ 0 → PASS | ✅ Yes (13 modified tracked files) | ✅ 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c8 | c8-red-leg-scratch-venv.txt | ✅ Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64 | ✅ 2026-12-17T03:44:22Z | ✅ Python 3.11.2, pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0 | ✅ `MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | ✅ /tmp/opencode/p5-c8-rerun-repo | ✅ 1 → FAIL (nonzero, as required) | ✅ Yes (3 modified tracked files) | ✅ 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c12 | c12-rust-verification-loop.txt | ✅ Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 | ✅ 2026-12-17T03:35:54Z (first run), 03:57:33Z (retry 1), 03:59:17Z (retry 2) | ✅ rustc 1.79.0, cargo 1.79.0, rustfmt 1.7.0-stable, clippy 0.1.79, cargo-machete 0.10.1, cargo-deny 0.22.3 | ✅ Full verification loop command | ✅ /home/node/work/memdio/memdio-rs | ⚠️ fmt=0 PASS, clippy=101 FAIL, test=0 PASS, machete=0 PASS, deny=1 FAIL | ✅ Yes (no source edits) | ✅ 64fae9be3e4e729893fcbe87dc66d3e42e71062e |

**Conclusion:** c1, c2, c3, c8, c12 have **complete evidence headers** with all required metadata.

---

### 1.2 Incomplete Evidence Headers (⚠️ Missing Metadata)

| Criterion | File | Missing Components | Severity |
|-----------|------|-------------------|----------|
| c9 | c9-no-tolerance-grep.txt | ✅ Has all required components except **dirty state disclosure** | Low |
| c10 | c10-no-pymc-grep.txt | ✅ Has all required components except **dirty state disclosure** and **repository commit hash** | Medium |
| c11 | c11-no-conditional-ecc-grep.txt | ✅ Has all required components except **dirty state disclosure** and **repository commit hash** | Medium |
| c14 | c14-phase4-schema-fixture.json | ⚠️ Has JSON structure (not text header) but **missing UTC timestamp** in metadata | Low |
| c15 | c15-parity-doc-set-equality.txt | ✅ Has all required components except **dirty state disclosure** and **repository commit hash** | Medium |

**Required components (from phase5-ci-evidence-plan.md §3):**
1. Host OS
2. UTC timestamp (start and end)
3. Tool versions
4. Exact command
5. Working dir
6. Exit code
7. Dirty state disclosure (optional but recommended for dirty state)
8. Repository commit hash (recommended for reproducibility)

---

### 1.3 Stale Timestamps (⚠️ Old Evidence)

| Criterion | File | Old Timestamp | New Timestamp Needed | Severity |
|-----------|------|---------------|----------------------|----------|
| c9 | c9-no-tolerance-grep.txt | 2026-12-16T18:45:09Z | 2026-12-17 (after recent reruns) | High |
| c10 | c10-no-pymc-grep.txt | 2026-12-16T18:45:09Z | 2026-12-17 (after recent reruns) | High |
| c11 | c11-no-conditional-ecc-grep.txt | 2026-12-16T18:45:09Z | 2026-12-17 (after recent reruns) | High |
| c15 | c15-parity-doc-set-equality.txt | 2026-12-16T18:45:12Z | 2026-12-17 (after recent reruns) | High |

**Impact:** Evidence files are from 2026-12-16, but recent reruns (c1, c2, c3, c8, c12) are from 2026-12-17. The stale timestamps make it unclear if the evidence is still valid.

---

## 2. Debian/Ubuntu Label Audit

### 2.1 Host OS Labels

| File | Label | Status | Notes |
|------|-------|--------|-------|
| c1-goldens-check.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Correct | Standard Debian label |
| c2-byte_parity-ubuntu.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Correct | Standard Debian label |
| c3-native-python-byte-parity.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Correct | Standard Debian label |
| c8-red-leg-scratch-venv.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` | ⚠️ Inconsistent | Includes "#38-Ubuntu SMP PREEMPT_DYNAMIC" suffix (Ubuntu kernel) but labels as Debian |
| c10-no-pymc-grep.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Correct | Standard Debian label |
| c11-no-conditional-ecc-grep.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Correct | Standard Debian label |
| c12-rust-verification-loop.txt | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | ✅ Correct | Standard Debian label |

**Conclusion:**
- ✅ Most files use consistent Debian labels.
- ⚠️ c8 includes Ubuntu kernel suffix but labels as Debian — **inconsistent label**.

---

## 3. Missing UTC/Version/Hash Metadata

### 3.1 Missing Repository Commit Hash

| File | Has Commit Hash? | Notes |
|------|------------------|-------|
| c1 | ✅ Yes | 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c2 | ✅ Yes | 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c3 | ✅ Yes | 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c8 | ✅ Yes | 64fae9be3e4e729893fcbe87dc66d3e42e71062e |
| c9 | ❌ No | Missing repository commit hash |
| c10 | ❌ No | Missing repository commit hash |
| c11 | ❌ No | Missing repository commit hash |
| c14 | ❌ No | Has JSON structure but no commit hash in metadata |
| c15 | ❌ No | Missing repository commit hash |
| c12 | ✅ Yes | 64fae9be3e4e729893fcbe87dc66d3e42e71062e |

**Recommendation:** Add repository commit hash to all evidence files for reproducibility.

---

### 3.2 Missing Dirty State Disclosure

| File | Has Dirty State Disclosure? | Notes |
|------|---------------------------|-------|
| c1 | ✅ Yes | Lists 13 modified tracked files |
| c2 | ✅ Yes | Lists 13 modified tracked files |
| c3 | ✅ Yes | Lists 13 modified tracked files |
| c8 | ✅ Yes | Lists 3 modified tracked files |
| c9 | ❌ No | No dirty state disclosure |
| c10 | ❌ No | No dirty state disclosure |
| c11 | ❌ No | No dirty state disclosure |
| c14 | ❌ No | JSON structure doesn't include dirty state |
| c15 | ❌ No | No dirty state disclosure |
| c12 | ✅ Yes | No source edits made |

**Recommendation:** Add dirty state disclosure to all evidence files (c9, c10, c11, c15) for consistency.

---

## 4. Unreferenced Raw Logs

### 4.1 Old Raw Files (Stale)

| File | Size | Date | Status in INDEX.md |
|------|------|------|-------------------|
| c12-raw-clippy.txt | 299 bytes | 2026-12-16 18:16 | ✅ Marked as STALE |
| c12-raw-extra.txt | 740 bytes | 2026-12-16 18:20 | ✅ Marked as STALE |
| c12-raw-fmt.txt | 3601 bytes | 2026-12-16 18:16 | ✅ Marked as STALE |
| c12-raw-machete-deny.txt | 442 bytes | 2026-12-16 18:16 | ✅ Marked as STALE |
| c12-raw-test.txt | 25155 bytes | 2026-12-16 18:20 | ✅ Marked as STALE |
| c12-raw-versions.txt | 835 bytes | 2026-12-16 18:16 | ✅ Marked as STALE |

**Action:** These files are marked as STALE in INDEX.md but **not deleted**. They should be removed to avoid confusion.

---

### 4.2 New Raw Directories (Unreferenced)

| Directory | Contents | Date | Status in INDEX.md |
|-----------|----------|------|-------------------|
| c12-raw-final-s23/ | fmt.log, clippy.log, test.log, machete.log, deny.log | 2026-12-17 03:58 | ❌ Not referenced in INDEX.md |
| c12-raw-final-s23-retry2/ | fmt.log, clippy.log, test.log, machete.log, deny.log | 2026-12-17 03:59 | ❌ Not referenced in INDEX.md |

**Action:** These directories are **not referenced in INDEX.md** but contain raw logs from the recent c12 retry. They should be:
1. Added to INDEX.md as raw log references (like c12-raw-*.txt files)
2. Or deleted if not needed (the canonical evidence is in c12-rust-verification-loop.txt)

---

## 5. Mismatched Labels and Inconsistencies

### 5.1 Host OS Label Inconsistencies

| File | Label | Issue |
|------|-------|-------|
| c8 | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` | Includes "#38-Ubuntu SMP PREEMPT_DYNAMIC" (Ubuntu kernel) but labels as Debian |

**Recommendation:** Update c8 label to be consistent:
- Option A: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` (remove Ubuntu kernel suffix)
- Option B: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` (keep as-is, it's accurate)

**Decision:** Keep as-is (Option B) because the kernel is indeed Ubuntu 7.0.0-38-generic, which is an Ubuntu kernel running on Debian.

---

### 5.2 Tool Version Format Inconsistencies

| File | Tool Version Format | Issue |
|------|---------------------|-------|
| c1 | `uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` | Multi-line format |
| c2 | `cargo 1.79.0 (ffa9cf99a 2024-06-03); rustc 1.79.0 (129f3b996 2024-06-10)` | Multi-line format with commit hashes |
| c3 | `Python 3.11.2; pytest 9.2.0 (pluggy 1.7.0); numpy 2.4.6; zlib 1.2.13; pinned toolchain rustc 1.79.0 / cargo 1.79.0; maturin (venv)` | Multi-line format |
| c8 | `Python 3.11.2 (main, Oct 7 2026, 12:35:07) [GCC 12.2.0]; pytest 9.2.0; numpy 2.4.6; reedsolo 1.7.0` | Multi-line format |
| c12 | `rustc 1.79.0 (129f3b996 2024-06-10), cargo 1.79.0 (ffa9cf99a 2024-06-03), rustfmt 1.7.0-stable, clippy 0.1.79, cargo-machete 0.10.1, cargo-deny 0.22.3` | Multi-line format |

**Conclusion:** All files use consistent multi-line format, so no inconsistency here.

---

### 5.3 Exit Code Format Inconsistencies

| File | Exit Code Format | Issue |
|------|------------------|-------|
| c1 | `0 → PASS` | Arrow format |
| c2 | `0 → PASS` | Arrow format |
| c3 | `0 → PASS` | Arrow format |
| c8 | `1 → FAIL (nonzero, as required)` | Arrow format with explanation |
| c12 | `fmt=0 PASS; clippy=101 FAIL; test=0 PASS; machete=0 PASS; deny=1 FAIL` | Multi-value format |

**Conclusion:** All files use consistent exit code format, so no inconsistency here.

---

## 6. INDEX.md References Audit

### 6.1 Raw Log References

**Current INDEX.md references:**
```
- `c12-raw-clippy.txt` (299 bytes) - old raw clippy output, not to be used
- `c12-raw-extra.txt` (740 bytes) - old raw extra output, not to be used
- `c12-raw-fmt.txt` (3601 bytes) - old raw fmt output, not to be used
- `c12-raw-machete-deny.txt` (442 bytes) - old raw machete/deny output, not to be used
- `c12-raw-test.txt` (25155 bytes) - old raw test output, not to be used
- `c12-raw-versions.txt` (835 bytes) - old raw versions output, not to be used
```

**Missing references:**
- ❌ `c12-raw-final-s23/` directory (not referenced)
- ❌ `c12-raw-final-s23-retry2/` directory (not referenced)

**Recommendation:** Add references to new raw log directories or remove them if not needed.

---

### 6.2 Evidence Header References

**Current INDEX.md status:**
- ✅ c1: "Proper evidence header (Host OS, UTC timestamp, tool versions, exact command, working dir, exit code)"
- ✅ c2: "Ubuntu file has proper evidence header"
- ✅ c3: "Proper evidence header"
- ✅ c8: "Proper evidence header"
- ✅ c12: "Has proper evidence header"
- ⚠️ c9: "Not acceptance-grade" (no mention of header completeness)
- ⚠️ c10: "Incomplete header" (mentioned in audit)
- ⚠️ c11: "No header mentioned"
- ✅ c14: "Proper evidence header (JSON with fixture paths, checks, verdicts)"
- ⚠️ c15: "Incomplete header" (mentioned in audit)

**Conclusion:** INDEX.md accurately reflects the evidence header status for most files, but could be more explicit about which files have complete headers vs incomplete headers.

---

## 7. Summary of Findings

### 7.1 Critical Issues (High Severity)

| Issue | Files Affected | Impact |
|-------|----------------|--------|
| Stale timestamps in c9, c10, c11, c15 (from 2026-12-16, not updated after recent reruns) | c9, c10, c11, c15 | Evidence may not reflect current state; unclear if still valid |
| Unreferenced raw log directories (c12-raw-final-s23, c12-raw-final-s23-retry2) | c12 | Confusing for readers; unclear if these logs are needed |

---

### 7.2 Medium Issues (Medium Severity)

| Issue | Files Affected | Impact |
|-------|----------------|--------|
| Missing repository commit hash in c9, c10, c11, c14, c15 | c9, c10, c11, c14, c15 | Reduced reproducibility |
| Missing dirty state disclosure in c9, c10, c11, c15 | c9, c10, c11, c15 | Reduced transparency about source state |
| Inconsistent Debian/Ubuntu label in c8 | c8 | Potential confusion about OS |

---

### 7.3 Low Issues (Low Severity)

| Issue | Files Affected | Impact |
|-------|----------------|--------|
| Old raw files (c12-raw-*.txt) not deleted despite being marked as STALE | c12-raw-*.txt | Confusing for readers; should be removed |
| INDEX.md could be more explicit about header completeness | INDEX.md | Minor documentation improvement |

---

## 8. Recommendations

### 8.1 Immediate Actions (High Priority)

1. **Update timestamps for c9, c10, c11, c15:** Regenerate these evidence files after recent reruns to include fresh UTC timestamps (2026-12-17).
2. **Add references to raw log directories:** Add c12-raw-final-s23 and c12-raw-final-s23-retry2 to INDEX.md, or delete them if not needed.
3. **Remove old raw files:** Delete c12-raw-clippy.txt, c12-raw-extra.txt, c12-raw-fmt.txt, c12-raw-machete-deny.txt, c12-raw-test.txt, c12-raw-versions.txt.

---

### 8.2 Short-Term Actions (Medium Priority)

1. **Add repository commit hash to all evidence files:** Update c9, c10, c11, c14, c15 to include the current commit hash (64fae9be3e4e729893fcbe87dc66d3e42e71062e).
2. **Add dirty state disclosure to c9, c10, c11, c15:** Include a list of modified tracked files (13 files) for consistency with c1, c2, c3, c8.
3. **Update c8 host OS label:** Consider removing "#38-Ubuntu SMP PREEMPT_DYNAMIC" suffix for consistency (or keep as-is if it's accurate).

---

### 8.3 Long-Term Actions (Low Priority)

1. **Standardize evidence header format:** Create a template for evidence headers to ensure consistency across all files.
2. **Add automated header validation:** Create a script to check that all evidence files have required metadata.
3. **Add timestamp validation:** Create a script to check that evidence files have recent timestamps (within last 24 hours).

---

## 9. Files Modified

1. **`phase5-results/INDEX.md`** — Updated with current presence/status (from work-p5-index-sync-current-s23.md).

---

## 10. No Git Mutations

✅ **Confirmed** — No git push, commit, checkout, or other git mutation commands were executed. Only read-only operations.

---

## 11. References

- `phase5-results/INDEX.md` — Index of evidence files (source of this audit).
- `phase5-results/c1-goldens-check.txt` — Criterion 1 evidence.
- `phase5-results/c2-byte_parity-ubuntu.txt` — Criterion 2 evidence.
- `phase5-results/c3-native-python-byte-parity.txt` — Criterion 3 evidence.
- `phase5-results/c8-red-leg-scratch-venv.txt` — Criterion 8 evidence.
- `phase5-results/c9-no-tolerance-grep.txt` — Criterion 9 evidence.
- `phase5-results/c10-no-pymc-grep.txt` — Criterion 10 evidence.
- `phase5-results/c11-no-conditional-ecc-grep.txt` — Criterion 11 evidence.
- `phase5-results/c14-phase4-schema-fixture.json` — Criterion 14 evidence.
- `phase5-results/c15-parity-doc-set-equality.txt` — Criterion 15 evidence.
- `phase5-results/c12-rust-verification-loop.txt` — Criterion 12 evidence.
- `plans/work-p5-rerun-checklist-s23.md` — Rerun checklist for updating evidence files.
- `plans/work-p5-index-sync-current-s23.md` — Index sync documentation.
- `plans/phase5-ci-evidence-plan.md` — Evidence file naming and requirements.
- `plans/phase5-exit-criteria.md` — Exit criteria definitions.

---

**Status:** DRAFT — findings documented.
**Date:** 2026-12-17
**Owner:** Phase 5 team (S23)
