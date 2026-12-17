# Phase 6 — C7 Ops-docs Owner (Deferred Plan)

**Plan Version:** s24
**Date:** 2026-12-17
**Status:** DEFERRED (gated on external conditions)

---

## 1. Why C7 is Deferred

C7 is intentionally **excluded from the current executable window** (Round 1–4) because it is gated on **external conditions** that cannot be satisfied by the current development team. The gating conditions are:

1. **Phase 1 Release completion** — The project must have a released Phase 1 artifact that can be referenced in ops documentation.
2. **D-001 Resolution** — The D-001 issue (blocking claim correctness) must be resolved before ops docs can be finalized.
3. **User Plan Approval** — The current consolidation plan must be approved by the user before C7 can proceed.
4. **Sibling Input Availability** — All earlier chunks (C1–C6) must have completed and their outputs must be reviewed/landed.

Unlike C1–C6, which are internal work that can be executed in parallel or sequentially, C7 depends on **external deliverables** and **user decisions** that are outside the control of the current round's developers.

---

## 2. Prerequisite Paths Absent

### 2.1 External Gate: Phase 1 Release
- **Requirement:** A published Phase 1 release artifact exists in `docs/release/` or equivalent location.
- **Current State:** Not satisfied. Phase 1 has not been released.
- **Impact:** Without a release artifact, ops docs cannot reference concrete release information (version numbers, changelogs, deployment procedures).

### 2.2 External Gate: D-001 Resolution
- **Requirement:** D-001 issue (blocking claim correctness) is resolved.
- **Current State:** Not satisfied. D-001 remains unresolved.
- **Impact:** Claims in ops docs (e.g., "all features are documented") cannot be verified until the underlying data is corrected.

### 2.3 Plan Approval
- **Requirement:** User approval of the current consolidation plan.
- **Current State:** Not confirmed.
- **Impact:** C7 may execute with incorrect assumptions about what ops docs should contain.

### 2.4 Sibling Input Availability
- **Requirement:** C1–C6 outputs are landed/reviewed and available for C7 to consume.
- **Current State:** Partially satisfied (C1–C6 have not yet completed in this round).
- **Impact:** C7 may reference outdated or incomplete information from sibling chunks.

---

## 3. File Set Managed by C7

C7 owns the following **disjoint** file set:

| File | Purpose | Status |
|------|---------|--------|
| `docs/release/runbook.md` | Operational procedures for running the project | Pending Phase 1 release |
| `docs/release/release-state.md` | Current release status and versioning info | Pending Phase 1 release |
| `docs/release/ops.md` | High-level operations documentation | Pending Phase 1 release |
| `docs/release/README.md` | Index/overview of release documentation | Pending Phase 1 release |
| `docs/release/evidence-index.md` | Index of evidence supporting claims in ops docs | Pending Phase 1 release |
| `scripts/doc_drift_sweep.py` | Drift detection tool for canonical docs | Can be developed now (not gated) |

**Note:** C7 does **not** touch files owned by C1–C6. This ensures no cross-contamination between chunks.

---

## 4. Verification Command

```bash
python3 scripts/doc_drift_sweep.py
```

Expected behavior:
- **Exit code:** 0 (success)
- **Tier-1 canonical docs:** All files in `docs/release/` pass drift checks
- **Reproducibility:** `runbook.md` sections A–F can be reproduced from a clean checkout

---

## 5. Guarded Execution Checklist

When the gating conditions are satisfied, execute C7 in this order:

### Pre-Execution Checks
- [ ] **Phase 1 Release exists** — Verify `docs/release/` contains release artifact (e.g., `phase1-v1.0.0.md` or equivalent).
- [ ] **D-001 Resolved** — Confirm D-001 issue is marked resolved in tracking system.
- [ ] **Plan Approved** — User has approved the current consolidation plan (or specific C7 plan).
- [ ] **Sibling Outputs Landed** — C1–C6 outputs are merged/reviewed and available.
- [ ] **C7 Owner Available** — Dev G is assigned and available to execute C7.

### Execution Steps

#### Step 1: Prepare `scripts/doc_drift_sweep.py`
- [ ] Create or verify the drift-sweep script exists.
- [ ] Configure `SKIP_DIRS` to exclude `venv/`, `.venv/`, and other non-project directories.
- [ ] Test script on a clean checkout (should pass).
- [ ] Commit script to `scripts/` (not gated, can be done now).

#### Step 2: Draft Ops Docs (if not already present)
- [ ] Write `docs/release/runbook.md` with sections A–F:
  - [ ] Section A: Prerequisites (Phase 1 release, D-001, plan approval)
  - [ ] Section B: Installation/Setup (reference Phase 1 release notes)
  - [ ] Section C: Running the Project (commands, environment variables)
  - [ ] Section D: Monitoring/Logging (reference Phase 1 observability docs)
  - [ ] Section E: Troubleshooting (common issues, resolution paths)
  - [ ] Section F: Maintenance (ongoing ops tasks)
- [ ] Write `docs/release/release-state.md`:
  - [ ] Current version (Phase 1 release number)
  - [ ] Release date
  - [ ] Known issues (D-001, if unresolved)
  - [ ] Links to changelog, documentation, and evidence
- [ ] Write `docs/release/ops.md`:
  - [ ] High-level architecture overview
  - [ ] Deployment procedures (reference Phase 1 release)
  - [ ] Security considerations
  - [ ] Compliance requirements
- [ ] Write `docs/release/README.md`:
  - [ ] Index of all release docs
  - [ ] Quick start guide
  - [ ] Links to external resources
- [ ] Write `docs/release/evidence-index.md`:
  - [ ] List of claims in ops docs
  - [ ] Evidence supporting each claim (links to Phase 1 release, D-001 resolution, etc.)
  - [ ] Verification status (verified/unverified/deferred)

#### Step 3: Verify Against Drift Sweep
- [ ] Run `python3 scripts/doc_drift_sweep.py` — should exit 0.
- [ ] Review any warnings or failures — fix if necessary.
- [ ] Re-run verification until exit 0.

#### Step 4: Cross-Reference Validation
- [ ] Verify all links in ops docs are valid (no broken internal links).
- [ ] Verify all references to Phase 1 release are accurate.
- [ ] Verify all references to D-001 resolution are correct.
- [ ] Verify all sibling chunk outputs (C1–C6) are correctly referenced.

#### Step 5: Final Review
- [ ] User review of `docs/release/` files.
- [ ] Confirm all gating conditions are still satisfied.
- [ ] Sign-off on C7 completion.

### Post-Execution Actions
- [ ] Commit all `docs/release/` files to the repository.
- [ ] Update `docs/history/` if archiving old ops docs.
- [ ] Notify user that C7 is complete and gating conditions have been met.
- [ ] Update Phase 6 tracking to mark C7 as **DONE**.

---

## 6. Risk Mitigation

### Risk 1: Phase 1 Release Delayed
- **Mitigation:** C7 can be executed earlier if a release artifact exists (even if incomplete). Ops docs can reference "Phase 1 (in progress)" status.
- **Trigger for Re-evaluation:** If Phase 1 release is delayed > 2 weeks, revisit gating conditions.

### Risk 2: D-001 Not Resolved
- **Mitigation:** Ops docs can explicitly state "D-001 unresolved — claims pending resolution". Use `evidence-index.md` to track status.
- **Trigger for Re-evaluation:** If D-001 is not resolved by the time Phase 1 releases, re-evaluate gating conditions.

### Risk 3: Sibling Outputs Incomplete
- **Mitigation:** C7 can reference "pending" or "incomplete" sibling outputs. Use `evidence-index.md` to track dependencies.
- **Trigger for Re-evaluation:** If any sibling chunk is not done by the time C7 executes, delay C7.

---

## 7. Dependencies on Other Chunks

C7 is **independent** in the DAG (does not depend on C1–C6), but it **consumes** outputs from them:

| Chunk | Output Consumed by C7 | How It's Used |
|-------|----------------------|---------------|
| C1 (Docs Archivist) | `docs/README.md` | Reference in `docs/release/README.md` |
| C2 (Root-docs Maint.) | `README.md` | Reference in `docs/release/ops.md` |
| C3 (Plans Librarian) | `plans/` structure | Reference in `docs/release/evidence-index.md` |
| C4 (Claim Corrector) | Corrected claims | Basis for ops doc claims |
| C5 (Audit-Trail Scribe) | Audit trail | Reference in `docs/release/ops.md` |
| C6 (Verification) | Verification results | Used to validate ops doc claims |

**Note:** C7 does **not** write to any file owned by C1–C6, ensuring no merge conflicts.

---

## 8. Acceptance Criteria for C7

When all gating conditions are satisfied and C7 completes, the following must hold:

1. **All gating conditions met:**
   - [ ] Phase 1 release exists.
   - [ ] D-001 resolved.
   - [ ] Plan approved.
   - [ ] Sibling outputs landed.

2. **File set complete:**
   - [ ] `docs/release/runbook.md` exists and is complete.
   - [ ] `docs/release/release-state.md` exists and is accurate.
   - [ ] `docs/release/ops.md` exists and is complete.
   - [ ] `docs/release/README.md` exists and is complete.
   - [ ] `docs/release/evidence-index.md` exists and is complete.
   - [ ] `scripts/doc_drift_sweep.py` exists and passes verification.

3. **Verification passes:**
   - [ ] `python3 scripts/doc_drift_sweep.py` exits 0.
   - [ ] No broken links in ops docs.
   - [ ] All claims in ops docs are supported by evidence (via `evidence-index.md`).

4. **User approval:**
   - [ ] User reviews and approves `docs/release/` files.
   - [ ] User signs off on C7 completion.

---

## 9. Re-evaluation Trigger

Re-evaluate this deferred plan when **any** of the following occurs:

- **Phase 1 release** is published (even if incomplete).
- **D-001** is marked resolved.
- **User** explicitly approves C7 execution.
- **Sibling outputs** (C1–C6) are confirmed complete.
- **C7 owner** (Dev G) is available and assigned.

If none of these triggers occur within **4 weeks** of this plan, the plan should be revisited to determine whether gating conditions are realistic or should be relaxed.

---

## 10. Conclusion

C7 is **deferred** because it depends on **external deliverables** (Phase 1 release, D-001 resolution) and **user decisions** (plan approval) that are outside the control of the current development team. The gating conditions are intentional and necessary to ensure ops docs are accurate and complete.

Once the gating conditions are satisfied, C7 can be executed following the guarded execution checklist above. The checklist ensures that C7 is completed systematically, with risk mitigation and validation at each step.

**Status:** DEFERRED — awaiting Phase 1 release + D-001 resolution + user approval.
