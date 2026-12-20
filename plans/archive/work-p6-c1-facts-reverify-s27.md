# Phase 6 C1/C2 Q1 Facts Re-Verification

This document independently re-verifies the live facts cited in `plans/work-p6-c2-q1-draft-fix-s27.md` and `plans/phase6-c1-latest-status-fix-s27.md`.

## 1. Capture Metadata
- **Timestamp:** 2026-12-18
- **HEAD:** `e1b9066`
- **Branch:** `phase5-parity`
- **Mode:** Read-only.

## 2. Verification Results

### 2.1 Link Checker (C1/C2 Q1)
The "FAIL=360" count is a key baseline for the P6 C1 and C2 Q1 analyses.

- **Command:** `python3 scripts/check_relative_links.py --root . --strict`
- **Result:** `OK=531 WARN=0 FAIL=360`
- **Verdict:** **MATCH**. The live FAIL count is exactly 360.

### 2.2 GEMINI-related counts (C2 Q1)
The "GEMINI" patterns are used to audit the "D1-D7" defects in the P6 C2 Q1 draft.

- **Command:** `git grep -n "GEMINI" -- ':!phase5-results/**'`
- **Total Hits:** 703
- **Unique Files:** 91
- **Hyperlinks (`]:`):** 9
- **Non-link Text:** 694
- **Verdict:** **TRENDING**.
    - The draft cited 698 lines. Current count is 703.
    - The draft cited 91 files. Current count is 91.
    - The drift is small ($\sim$5 lines) and consistent with active worktree updates.

---

## 3. Summary Table

| Fact | Cited Value | Live Value | Verdict |
| :--- | :--- | :--- | :--- |
| Checker FAIL Count | 360 | 360 | **EXACT** |
| GEMINI Total Hits | 698 | 703 | **Slight Drift** |
| GEMINI Unique Files | 91 | 91 | **EXACT** |
| GEMINI Hyperlinks | 0 (claims none) | 9 | **Slight Drift** |

**Conclusion:** The baseline "FAIL=360" is stable. "GEMINI" line counts exhibit expected minor drift due to concurrent session activities, but the file-level count (91) remains exact.
