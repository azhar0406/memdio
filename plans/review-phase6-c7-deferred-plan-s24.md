# Review — Phase 6 C7 deferred plan, session 24

**Verdict: CHANGES_REQUESTED.** Keeping C7 outside the current C1–C6 execution window is correct, but the plan misstates which gates are already satisfied, invents a C1–C6 dependency, omits the planning-only hold, and repeatedly authorizes execution or gate relaxation without approval.

## Required changes

1. **Correct the gate facts and dependencies** (`plans/phase6-c7-deferred-plan-s24.md` §§1–2, 7, and conclusion).
   - D-001 is **CLOSED by USER — ACCEPTED** in `decisions.md` USER RULINGS; it is the Mac locale-ruling decision, not an unresolved “blocking claim correctness” issue. Do not make it a current blocker or prescribe content for its unresolved state.
   - Phases 1–6 were approved as written in `plans/phase-plan-r4.md`; verify separately whether the specific C7/ops-docs plan review and any current execution approval remain outstanding rather than claiming all plan approval is unconfirmed.
   - The v0.2.0 evidence is the Phase 0 release. Do not invent a requirement for a Phase 1 artifact inside C7's own not-yet-created `docs/release/`; record the actual Phase 1 release event/evidence required by `phase6-ops-docs.md` §6.
   - “Sibling inputs” are P7 release-cut workflow, P8 risk register, P11 stale-claims inventory, and P12 evidence index—not completion of C1–C6. Preserve C7 as an independent DAG branch while gating on the actual P-inputs.
   - Add the omitted D-003 planning-only hold lift and separate authorization for remote/credential/destructive actions. Base the current deferral on the gates that are actually unmet, with dated evidence for each.

2. **Remove every unilateral gate waiver and “execute now” instruction** (§3, Step 1, §6, §9).
   - `scripts/doc_drift_sweep.py` cannot be developed/committed “now” while C7 and the ops-docs W-tasks are under the planning-only hold. A deferred plan may draft commands, but must not authorize source edits or commits.
   - An incomplete release, unresolved D-001, or pending sibling inputs does not permit early execution. Time delays (two/four weeks) are reasons to re-review evidence, never to relax user gates automatically. All entry criteria remain conjunctive; any amendment needs explicit user/supervisor approval.

3. **Align the execution checklist and acceptance with `phase6-ops-docs.md` §§6–7 instead of a generic five-document outline.**
   - Include the W1–W8 dependencies and evidence: approved runbook merge/HEAD-pin decision, semantic diff audit, live-ledger release state, sweep manifest plus fail-closed sweep/report, authorized lifecycle rehearsal, user-approved root-scatter disposition, P12-based evidence-index rebuild, and fresh independent final release-state audit.
   - Acceptance must cover all eight ops-docs exit criteria, including root scatter, lifecycle/404-list verification, secret scan, README performance provenance, evidence-index coverage, and independent audit—not only file existence and a zero script exit.
   - Tier 1 is `docs/release/*` **plus root `README.md`**. `scripts/doc_drift_sweep.py` is currently absent, so its exit 0 is a future acceptance criterion, not a verified current result. The runbook §A–§F check requires an authorized clean-checkout dry run and semantic-preservation audit.

4. **Restore file ownership and publishing guards.**
   - Remove “Update `docs/history/`” from C7's post-actions: C7 may edit only its five `docs/release/` files and `scripts/doc_drift_sweep.py` under the execution plan; any additional archive/script promotion work needs its separately approved owner/task.
   - No push/tag/release/PyPI action is implied by C7 completion. Keep the U1–U5 user gates and local-only publishing rules from `plans/phase6-user-gated-items.md`; do not mark C7 DONE before the required independent and user reviews.

## Verification performed

Read `decisions.md` D-001/USER RULINGS, `plans/phase6-execution-plan.md` C4–C7 and DAG, `plans/phase6-user-gated-items.md`, and `plans/phase6-ops-docs.md` §§4.3 and 6–8. Confirmed `v0.2.0` exists and the detailed status identifies it as Phase 0; confirmed `scripts/doc_drift_sweep.py` and `docs/release/` are absent. No source files or Git state were modified.
