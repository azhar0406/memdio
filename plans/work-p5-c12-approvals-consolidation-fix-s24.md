# P5 C12 Approvals Consolidation Fix (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY reconciliation.
**Purpose:** Reconcile all C12 approved and pending reviews based on the latest `approval-claims-check` and live review states.

---

## 1. Reconciled Approval Set (The "C12-Approved" Set)

The following family terminals are verified **APPROVED**:

| ID | Review File | Verdict | Target Work File | MTime (UTC) | Scope / Significance |
|---|---|---|---|---|---|
| **A1** | `review-p5-c12-evidence-header-check-fix2-s24.md` | **APPROVED** | `plans/work-p5-c12-evidence-header-check-fix2-s24.md` | 08:41:41Z | Terminal approval for evidence headers and inventory. Covers loop, raw dirs, and line ranges. |
| **A2** | `review-work-p5-c12-replayability-check-fix-s24.md` | **APPROVED** | `plans/work-p5-c12-replayability-check-fix-s24.md` | 09:35:45Z | Terminal approval for replayability. Requires dirty worktree or matching 12 hashes. |

**Total APPROVED:** 2.

---

## 2. Reconciled Pending Set (CHANGES_REQUESTED)

The following items are currently **OPEN** and unresolved:

| # | Review File | Target Work File | Status / Note |
|---|---|---|---|
| 1 | `review-p5-c12-finish-s24.md` | `work-p5-c12-finish-s24.md` | **CR** $\rightarrow$ superseded by `finish-fix-s24.md`. |
| 2 | `review-p5-c12-finish-fix-s24.md` | `work-p5-c12-finish-fix-s24.md` | **CR**. No later fix exists; no further review performed. |
| 3 | `review-p5-c12-versions-reconcile-s24.md` | `work-p5-c12-versions-reconcile-s24.md` | **CR** $\rightarrow$ fix exists (`-fix-s24.md` 09:35Z) but is **unreviewed**. |

**Total Pending:** 3 unique deliverables. (The original 6 CRs are now 3, as the header and replayability families are closed by A1/A2).

---

## 3. Discrepancy and Stale Claim Resolution

### 3.1 Toolchain Evidence (RC1 Resolution)
The review `review-p5-c12-finish-s24.md` (06:50Z) requested a toolchain 1.79. This is now **obsolescent**. The live state uses `rustc 1.85.0` (pinned), and the loop evidence (07:46Z) confirms this version. While the review file remains marked **CR**, its RC1 is effectively satisfied by later evidence.

### 3.2 Provenance Gaps
- `work-p5-c12-versions-reconcile-fix-s24.md` has a provenance gap (mtime `07:45:19Z` exceeds the run window). This remains an open item and is carried into any final-check calculations.

### 3.3 Head Drift
Captured HEAD `0aee456` is the latest identified state. All APPROVED verdicts (A1, A2) were re-measured live and are independent of specific HEAD snapshots.

---

## 4. Final Consolidation Summary

**LATEST STATUS (2026-12-17):**
- **APPROVED (2):** Evidence-headers (A1), Replayability (A2).
- **PENDING (3):** Finish-fix a-priori, Versions-reconcile-fix (unreviewed).
- **CLOSED (3):** Original header-check and replayability checks (superseded by A1/A2).

**C12 Verdict:** **PENDING**. The criterion cannot be called PASS until the `finish` and `versions-reconcile` families are approved.
