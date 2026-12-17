# Phase 6 — C4 Execution Checklist (session 24)

**Status:** DRAFT (Awaiting Supervisor Execution Order)
**Basis:** `plans/work-phase6-c4-prep-fix-s23.md` (approved prep), `plans/work-phase6-c4-addendum-draft-s23.md` (approved text), `plans/phase6-c4-d5-live-map-s23.md` (occurrence map).
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. Execution Gate (Blocking Requirements)

Per `plans/work-phase6-c4-addendum-draft-s23.md:§7`, C4 **must not execute** the following edits until the supervisor records the decisions in `decisions.md` and updates the execution plan:

1. **Mechanism Approval:** Dated supersession addendum approved in place of row 9's rewrite.
2. **Boundary Approval:** Widened C4 boundary approved ("D5 row + its adjacent dated addendum block").
3. **Ownership Assignment:** `plans/stale-claims-recheck.md` §4 amendment assigned to an independent owner (not C4).
4. **Execution Plan Amendment:**
   - Row 9 replacement text applied (supersession addendum wording).
   - Check 2 wording updated (resolved by addendum or archived).
   - Row 10 owner cell amended from `C4/C3` to `C3`.
5. **Row-10 BUMP Confirmation:** Supervisor confirmation of the no-op/BUMP for row 10.

---

## 2. Ordered Execution Sequence

Once the gate is open, perform these steps exactly.

### Step 1: D5 Supersession Addendum (The Primary Edit)
**Target:** `plans/phase-plan.md`
**Insertion Point:** Immediately **after the Phase 0 table's last row** (pre-insertion L57) and **before the `## Blocked...` heading** (pre-insertion L59).
**Action:** Insert the following text verbatim:

```
> **D5 supersession — 2026-12-17 (Phase 6 C4).** The D5 statements in this section are superseded:
> the D5 row above ("READY, NOT DELETED", pre-insertion L55), the "D5 — delete 3 byte-identical
> root duplicates" item in the user-authorization table (pre-insertion L63), and the "D5 deletion"
> work-order step (pre-insertion L86). The three root
> duplicates `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md` and
> `manifest-pending-recheck.md` were deleted from the repo root and are **verified absent in this
> checkout**; `.cao-tasks/20261205-phase0-resume/` (the historical copy location named by the older
> text) is also absent from this checkout. Governing policy: `decisions.md` D-006 (L44–47: superseded
> root artifacts are moved, not deleted); the authorization table above classes this deletion as
> `destructive` and `user-only`, so the user's authorisation is the deletion authority. Historical record of the deletion and of the copies:
> `status.md:159`; the copy statement is also quoted in `plans/stale-claims-recheck.md` §4.
> The pointer `d5-deletion-readiness-20261211.md` is an **unavailable historical citation** (not
> present in this checkout); the preserved evidence is the two tracked records named here.
> Historical text above is preserved unrewritten per `plans/phase6-ops-docs.md` L101/L126.
```

### Step 2: Row-10 Disposition (No-op)
**Target:** `plans/review-phase-plan-r4-staleness-20261212.md`
**Action:** **No edit.** Log as a BUMP (no-op) per the analysis in `plans/work-phase6-c4-addendum-draft-s23.md:§5`. The text already reflects the corrected 8-file count and flags the "11 live" claim as stale.

### Step 3: Stale-Claims Recheck Reference
**Target:** `plans/stale-claims-recheck.md`
**Action:** **No edit by C4.** C4 records that the D5 entry is "resolved by addendum; recheck entry pending independent amendment" in the final C4 report. The actual amendment must be performed by the assigned independent owner.

---

## 3. Validation & Gate

After Step 1, execute the following fail-closed validator. **Any failure (exit 1/2) blocks the C4 gate.**

```bash
# P1: Three root duplicates absent
# P2: Task-dir copies absent
# P3: All four historical D5 lines (L55, L63, L75, L86) preserved exactly once
# P4: Exactly one dated addendum containing 'D5 supersession', 'verified absent', and 'D-006'
# P5: Exactly four whole-word D5 lines (no drift)
# P6: Recheck resolution via addendum marker OR mapping-decision id
# P7: No unqualified "copies remain" assertions in the addendum
# P8: Correct filenames (e4-auth, e6-gate, manifest-pending) present in addendum
```

**C4 Final Delivery Gate:**
- Validator returns **exit 0** (all 8 predicates PASS).
- Stale-claims no-op for row 10 is logged.
- All edits are localized to the approved boundary.
- Execution-plan row 9 is marked as resolved by addendum.
- Strict link checker `python3 scripts/check_relative_links.py --root . --strict` is run (result recorded, but not claimed green; current baseline is FAIL=86).

---

## 4. Grounding
- **D5 Lines Map:** `plans/phase6-c4-d5-live-map-s23.md` (lines 55, 63, 75, 86).
- **Addendum Text:** `plans/work-phase6-c4-addendum-draft-s23.md:§2`.
- **Policy:** `plans/phase6-ops-docs.md` L101/L126 (No rewrites, only addenda).
- **Authority:** `decisions.md` D-006 (L44–47).
