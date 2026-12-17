# P6 C4 Approved Checklist Diff (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY comparison.
**Objective:** Compare the approved `plans/phase6-c4-execution-checklist-fix-s24.md` with the later "rewrite" variants and identify the authoritative source for execution.

---

## 1. Document Lineage and Versions

| File | Role | Status |
|---|---|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | **Approved Baseline** | Authoritative for the core C4 execution gate and a-priori requirements. |
| `plans/phase6-c4-execution-checklist-rewrite-s24.md` | Rewrite Draft | Superseded by fix variants. |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | Rewrite Fix 1 | **CHANGES_REQUESTED** (consolidated review). |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` | Rewrite Fix 2 | **CHANGES_REQUESTED** (consolidated review). |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | Rewrite Fix 3 | **CHANGES_REQUESTED** (following the rewrite-fix chain). |

---

## 2. Key Differences

### 2.1 Execution Gate (The "C4-Gate")
- **Original Fix (`...-fix-s24.md`):** Defines a strict a-priori gate including the validator exit 0, 5 pre-simulation results, and a recorded link-checker run with timestamp. It explicitly blocks final sign-off on "red strict links" and notes that the absolute gate is owned by C6.
- **Rewrite Variants (`...-rewrite-fix*.md`):** Attempt to refine the checklist and the delivery gates. However, as noted in `plans/review-p6-c4-consolidated-fix-s24.md`, these variants retain conflicting review-history and validator-path instructions. They fail to provide a complete, non-circular execution path (e.g., dependency on C5 authorization).

### 2.2 D5 Handling
- **Original Fix:** focuses on the a-priori coordinates (L55/L63/L75/L86) and the validator's ability to detect drift.
- **Rewrite Fixes:** Attempt to introduce more detailed D5-specific authorization gaps and failure-mode simulations, but these are currently under review and not yet approved.

---

## 3. Authoritative Source for Execution

The **only authoritative source for C4 execution is `plans/phase6-c4-execution-checklist-fix-s24.md`**.

Any moves toward "rewrite" variants are currently blocked by `CHANGES_REQUESTED` verdicts. Execution of the C4 addendum must follow the gates defined in the `...-fix-s24.md` baseline, specifically:
1. Validator returns **exit 0**.
2. 5 results from Step 0 are recorded.
3. Row-10 no-op is logged.
4. Edits are localized to the approved 14-line block.
5. Execution-plan row 9 is marked resolved.
6. Link checker run and recorded (not claimed green).

---

## 4. Current Open RCs

The "rewrite" chain is currently hindered by the following open Review Changes:
- **C4 Consolidated Review:** `CHANGES_REQUESTED` due to conflicting review-history and validator-path instructions.
- **C4 Addendum Verification:** `CHANGES_REQUESTED` due to a malformed hash string in the `prep §1.3` table row.
- **C4 D5 Line Recheck:** Pending final confirmation of the a-priori map versus the actual file tail.

**Conclusion:** C4 remains **BLOCKED** pending the resolution of these reviews and the formal authorization of the D5 supersession via a non-circular owner.
