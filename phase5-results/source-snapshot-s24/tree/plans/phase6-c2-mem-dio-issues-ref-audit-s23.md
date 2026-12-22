# Reference Audit: memdio-issues.md (session 23)

**Date:** 2026-12-17 · **Mode:** READ-ONLY audit.
**Objective:** Inventory all live references to `memdio-issues.md` / `memdio-issues` to inform the disposition decision for C2.

---

## 1. Reference Inventory

**Total Unique Files:** 15
**Total Line Matches:** 35

### 1.1 Active Decision & Execution Docs
These files are currently used for governing the Phase 6 consolidation and status. References here are high-priority for updates.

| File | Lines | Context / Intent |
|---|---|---|
| `plans/phase6-execution-plan.md` | 7 | Disposition options (A/B), reference counts (75), and C2 ownership. |
| `plans/phase6-docs-consolidation-plan.md` | 5 | Evaluation of static vs live status; move targets. |
| `plans/phase6-docs-merge-map.md` | 2 | Explicit keep/move options and associated ref-update counts. |
| `plans/phase6-chunk-precheck.md` | 3 | User rulings Q2 (keep-or-move) as a C2 blocker. |
| `plans/phase6-consolidation-dryrun.md` | 3 | Root doc inventory and proposed move commands. |
| `status.md` | 2 | Audit results on ref counts (Developer 36037b27). |
**Subtotal:** 6 files / 22 lines.

### 1.2 Historical & Record Docs
These files are point-in-time records or archived phase plans. References here are largely a matter of historical context.

| File | Lines | Context / Intent |
|---|---|---|
| `plans/phase-plan-r3.md` | 2 | Discussion of root `.md` counts (11 live). |
| `plans/phase-plan-r4.md` | 1 | Discussion of root `.md` counts. |
| `plans/phase-plan-r5.md` | 1 | Discussion of root `.md` counts. |
| `plans/phase6-stale-claims-20261212.md` | 2 | Identification of root set membership. |
| `plans/review-phase-plan-r4-staleness...` | 2 | Verification of root set counts. |
| `plans/review-phase6-chunk-precheck...` | 1 | Verification of existence at root. |
| `plans/review-phase6-consolidation...` | 2 | Size check (376 B) and disposition sign-off. |
| `plans/review-r11-phase-plan-r3.md` | 1 | Root count verification. |
| `plans/review-r12-phase-plan-r4.md` | 1 | Root count verification. |
**Subtotal:** 9 files / 13 lines.

---

## 2. Findings & Observations

- **Central Topic:** `memdio-issues.md` is a core subject of the "Root Docs" cleanup. It is the only file other than `GEMINI.md` and `README.md` with a pending disposition ruling (Q2).
- **Consistency:** All active docs agree that the choice is between **(A) Keep at root as live tracker** or **(B) Move to `docs/history/` if it's static archival content**.
- **Scale of Impact:** There are ~75 references to this file across the project. A move would require a modest but necessary sweep of updates in `plans/` and potentially other root docs.
- **Current State:** Verified present at root, approximately 376 bytes.

---

## 3. Disposition Options

Based on the audit, the following options are available for the C2 owner:

- **Option A (Keep):** Leave at root. This preserves its role as a top-level issue tracker. No file moves; no link updates.
- **Option B (Archive):** `git mv memdio-issues.md docs/history/memdio-issues.md`. This treats the document as a historical record. Requires updates to ~75 references.
- **Option C (Consolidate):** Merge content into `backlog.md` or `decisions.md` and delete the original. This reduces root clutter further.

**Recommendation:** Since the file is very small (376 B) and primarily lists historical issues, Option B is the most consistent with the D-006 "move-not-delete" and "clean root" goals.
