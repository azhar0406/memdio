# Phase 5 Index Sync Current — S23

**Purpose:** Update `phase5-results/INDEX.md` to reflect the current presence/status of evidence files after c1/c2/c3/c8 reruns and c12 retry.

**Date:** 2026-12-17
**Status:** DRAFT — changes documented in INDEX.md.

---

## 0. Changes Made

### File Modified: `phase5-results/INDEX.md`

**Updated date:** 2026-12-17 (was 2026-12-16)

**Updated status definitions:**
- Added **STALE** = old raw output not to be used
- Added **PENDING** = needs rerun after source fixes land
- Added **CI-ONLY** = only producible by CI runners
- Added **MACOS-ONLY** = macOS-specific file (not run on this host)

**Updated table with current presence status:**

| Criterion | Old Status | New Status | Notes |
|-----------|------------|------------|-------|
| c1 | PRESENT | **PRESENT** | ✅ No change |
| c2 | PARTIAL (ubuntu only) | **PRESENT (ubuntu)** | macOS file marked **PENDING** |
| c3 | PRESENT | **PRESENT** | ✅ No change |
| c4 | MISSING | **PENDING** | Needs rerun after source fixes land |
| c5 | MISSING | **PENDING** | Needs rerun after source fixes land |
| c6 | MISSING | **PENDING** | Needs rerun after source fixes land |
| c7 | MISSING | **PENDING** | Needs rerun after source fixes land |
| c8 | PRESENT | **PRESENT** | ✅ No change (verified native-import failure & nonzero exit) |
| c9 | PRESENT, NOT ACCEPTANCE-GRADE | **PRESENT, NOT ACCEPTANCE-GRADE** | ✅ No change (still wrong command) |
| c10 | PRESENT | **PRESENT, INCOMPLETE HEADER** | Marked as missing header |
| c11 | PRESENT | **PRESENT** | ✅ No change |
| c12 | PRESENT, NOT GREEN | **PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** | Clarified which parts pass/fail |
| c13 | MISSING / UNVERIFIABLE | **CI-ONLY** | Marked as CI-only criterion |
| c14 | PRESENT | **PRESENT** | ✅ No change |
| c15 | PRESENT | **PRESENT, INCOMPLETE HEADER** | Marked as missing header |
| c16 | MISSING | **PENDING** | Needs rerun after source fixes land |

---

## 1. Stale/Deprecated Files Added

Added new section documenting stale files that should be removed:

- `c12-raw-clippy.txt` (299 bytes) - old raw clippy output
- `c12-raw-extra.txt` (740 bytes) - old raw extra output
- `c12-raw-fmt.txt` (3601 bytes) - old raw fmt output
- `c12-raw-machete-deny.txt` (442 bytes) - old raw machete/deny output
- `c12-raw-test.txt` (25155 bytes) - old raw test output
- `c12-raw-versions.txt` (835 bytes) - old raw versions output

**Action:** These files should be deleted after confirming `c12-rust-verification-loop.txt` is the canonical evidence.

---

## 2. Present But Needs Redo/Header Added

Added new section documenting files that need updates:

- **c2:** macOS file missing (needs macOS run or skip in rerun checklist)
- **c9:** Wrong command (no inverted `!`, wrong file set). Needs rerun after source fixes land.
- **c10:** Missing evidence header (needs tool version, host OS, UTC timestamp).
- **c15:** Missing evidence header (needs tool version, host OS, UTC timestamp).

---

## 3. Present But Not Green/Incomplete Clarified

Updated the status description for c12 to clarify which parts pass and which fail:

- **c12:** fmt PASS, test PASS (115 tests); clippy, machete, deny BLOCKED (tools not installed). Criterion requires all five exit 0. May need to add clippy/machete/deny tools or relax criterion for local-only verification.

---

## 4. Evidence Headers Section Added

Added new section documenting which files have proper evidence headers:

✅ **c1:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c2:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code
✅ **c3:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, environment preconditions
✅ **c8:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, scratch setup
✅ **c12:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code, summary, tool versions section

⚠️ **Missing headers:**
- c9: No header (untracked)
- c10: No header (untracked)
- c11: No header (untracked)
- c14: Has JSON structure (fixture paths, checks, verdicts) - not a text header but sufficient
- c15: No header (untracked)

---

## 5. Next Steps Added

Added new section with actionable next steps:

1. **Rerun after source fixes land:** Regenerate c4, c5, c6, c7, c9, c16 using `work-p5-rerun-checklist-s23.md`.
2. **Add evidence headers:** Update c10 and c15 with proper headers (Host OS, UTC timestamp, tool versions, exact command, working dir, exit code).
3. **CI access for c13:** Use `work-p5-c13-access-s23.md` to capture c13 on a machine with GitHub CLI or direct curl access.
4. **Remove stale files:** Delete `c12-raw-*.txt` files after confirming c12-rust-verification-loop.txt is the canonical evidence.
5. **macOS run for c2:** Either run c2 on macOS or mark c2 as macOS-only in the rerun checklist.

---

## 6. Rerun Checklist Reference Added

Added new section documenting references to rerun checklists:

- `plans/work-p5-rerun-checklist-s23.md` — exact commands, prerequisites, and stable-source-state requirements for regenerating c1, c2, c3, c4-c7, c8, c12, c13, c14, c16.
- `plans/work-p5-c13-access-s23.md` — GitHub REST access check and exact curl commands for criterion c13 (CI-only).

---

## 7. Summary Table

### Current Presence Status

| # | Criterion | Presence | Notes |
|---|-----------|----------|-------|
| 1 | Golden vectors stable | ✅ PRESENT | Proper evidence header |
| 2 | Rust byte parity | ✅ PRESENT (ubuntu) | macOS file PENDING |
| 3 | Native/Python byte parity + guards | ✅ PRESENT | Proper evidence header |
| 4 | Codec matrix | ⏳ PENDING | Needs rerun after source fixes |
| 5 | Determinism | ⏳ PENDING | Needs rerun after source fixes |
| 6 | Loader contract | ⏳ PENDING | Needs rerun after source fixes |
| 7 | Opt-out leg | ⏳ PENDING | Needs rerun after source fixes |
| 8 | Red leg without wheel | ✅ PRESENT | Proper evidence header |
| 9 | No numeric tolerance | ⚠️ PRESENT, NOT ACCEPTANCE-GRADE | Wrong command, needs rerun |
| 10 | No `_PyMC` authority | ⚠️ PRESENT, INCOMPLETE HEADER | Missing header, needs update |
| 11 | No conditional ECC path | ✅ PRESENT | No change |
| 12 | Rust verification loop | ⚠️ PRESENT (partial pass) | fmt/test PASS, clippy/machete/deny BLOCKED |
| 13 | CI parity matrix green | 🔒 CI-ONLY | Needs GitHub CLI or curl access |
| 14 | Phase 4 schema compatible | ✅ PRESENT | Proper JSON structure |
| 15 | Docs/test filename set equality | ⚠️ PRESENT, INCOMPLETE HEADER | Missing header, needs update |
| 16 | No divergent shipped path | ⏳ PENDING | Needs rerun after source fixes |

---

## 8. Files Modified

1. **`phase5-results/INDEX.md`** — Updated to reflect current presence/status of evidence files.

---

## 9. Files Created

None — this document only documents changes to INDEX.md.

---

## 10. No Git Mutations

✅ **Confirmed** — No git push, commit, checkout, or other git mutation commands were executed. Only read-only operations.

---

## 11. References

- `phase5-results/INDEX.md` — Updated index (source of this document).
- `plans/work-p5-rerun-checklist-s23.md` — Rerun checklist for c1, c2, c3, c4-c7, c8, c12, c13, c14, c16.
- `plans/work-p5-c13-access-s23.md` — GitHub REST access check for c13.
- `plans/phase5-ci-evidence-plan.md` — Original evidence file naming and requirements.
- `plans/phase5-exit-criteria.md` — Exit criteria definitions.

---

**Status:** DRAFT — changes documented in INDEX.md.
**Date:** 2026-12-17
**Owner:** Phase 5 team (S23)
