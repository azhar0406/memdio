# P6 C4 Validator Route Draft Verification (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY verification.
**Purpose:** Verify the route options, authorization gates, and write locations specified in `plans/phase6-c4-validator-route-draft-s24.md` against the a-priori sources.

---

## 1. Source Reconciliation

The draft identifies the following sources, which are verified as follows:
- `plans/work-p6-c4-consolidated-fix2-s24.md`: **Confirmed Absent**. The draft correctly notes its absence and uses `plans/work-p6-c4-consolidated-fix-s24.md` as the base.
- `plans/work-p6-c4-validator-options-s24.md`: **Present**. Verified as a compressed options note.
- `plans/phase6-c4-execution-checklist-fix-s24.md`: **Present**. Confirmed as the only currently APPROVED C4 checklist.

---

## 2. Route Option Audit

### 2.1 Route 1: Corrected Embedded Validator
- **Proposed:** Maintain the validator within the approved checklist but issue a corrected version.
- **Verification:** Consistent with the approved checklist structure (§3, :150–231). Requires a plan-document edit authorization since it modifies an APPROVED artifact.
- **Authorization Gate:** A0 $\rightarrow$ Maintainer Prep $\rightarrow$ Independent Review $\rightarrow$ C4 Supervisor Acceptance.

### 2.2 Route 2: Standalone Validator Package
- **Proposed:** Create `plans/phase6-c4-validator/validator.py` and `plans/phase6-c4-validator/tests/`.
- **Verification:** Aligns with the "roles" proposed in `work-p6-c4-consolidated-fix-s24.md` (independent maintainer, separate verifier, and supervisor acceptance).
- **Write Locations:** Explicitly limited to the two proposed paths. No other directory creation or edits are authorized. a-priori Correct.
- **Authorization Gate:** A0 $\rightarrow$ Prep $\rightarrow$ Independent Review $\rightarrow$ Acceptance.

### 2.3 Route 3: Independent Supplement
- **Proposed:** Fully specify a supplement to the embedded validator.
- **Verification:** Matches the second path in the options note. The draft correctly notes the high authorization burden (full signoff reconciliation).
- **Status:** Correctly assessed as the least recommended route due to ambiguity.

---

## 3. Authorization Gates and Constraints

### 3.1 Gate A0 (The Primary Blocker)
The draft asserts that the C4 supervisor/plan owner must first record role-holder names and approve assignments. 
- **Verification:** Consistent with `work-p6-c4-consolidated-fix-s24.md` (Section 4.3), which states that validator preparation is "explicitly unassigned pending authorization".
- **Verdict:** Correct. The validator gate is fundamentally **BLOCKED** until A0 is satisfied.

### 3.2 Frozen Inputs and Evidence
The draft requires `plans/phase-plan.md` and `plans/stale-claims-recheck.md` to be frozen at capture HEAD.
- **Verification:** Necessary to prevent drift between validator runs and source changes.
- **Evidence Requirements:** Correctly requires HEAD, sha256 of inputs, and the validator's own sha256.

---

## 4. Drift Analysis

| Item | Draft Claim | Source Fact | Drift |
|---|---|---|---|
| Consolidated Fix | Cites `...-fix2-s24.md` as absent | `...-fix-s24.md` exists | ✅ None |
| Authorization | Claims Gate A0 is the blocker | Consolidated fix §4.3 confirms unassigned status | ✅ None |
| Route 1 Path | Edits approved checklist | Approved checklist contains validator | ✅ None |
| Route 2 Paths | `plans/phase6-c4-validator/` | Proposed roles require neutral paths | ✅ None |
| Write locations | No others authorized | Fixed a-priori scope | ✅ None |

**Conclusion:** `plans/phase6-c4-validator-route-draft-s24.md` is **factually accurate** and consistent with all cited sources. It correctly identifies the current state as **BLOCKED** pending a formal authorization record (Gate A0) and presents neutral options without claiming unauthorized implementation authority.
