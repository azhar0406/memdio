# Phase 6 — C7 Ops-docs Owner (Deferred Plan, FIX s24)

**Plan version:** s24 fix of `plans/phase6-c7-deferred-plan-s24.md`
**Date:** 2026-12-17 · **Status:** DEFERRED — C7 remains outside the current C1–C6 execution window.
**Mode:** READ-ONLY. No source edit, no commit, no push/tag/release, no Git mutation, no benchmark,
no remote/credential/destructive action, and no checker/script development was performed. This is a
corrective planning document, not an execution authorization.

**Governing sources (exact):**
- `plans/review-phase6-c7-deferred-plan-s24.md` — required changes 1–4 + "Verification performed".
- `plans/phase6-ops-docs.md` — §4.3 sweep design (L128–152), §6 entry/exit (L183–203), §7 W1–W8
  (L204–217), §8 risks R2/R6/R7 (L221–233).
- `decisions.md` — D-001 (L6–16; CLOSED, Mac locale ruling), USER RULINGS (L58–64), D-003
  planning-only hold (L26–28), Pending instance/push items (L30–35).
- `plans/phase6-execution-plan.md` C7 cell (L185–190) and DAG; `plans/phase6-user-gated-items.md`
  U1–U5 (L9–13); `plans/phase-plan-r4.md` (L12, L41 — INFERRED/unapproved caveat).
- Verified live facts: `v0.2.0` = **Phase 0** release (`status.md` L412); `scripts/doc_drift_sweep.py`
  and `docs/release/` are **absent**; sibling inputs at `plans/release-cut-workflow.md` (P7),
  `plans/phase0-risk-register.md` (P8), `plans/stale-claims-inventory.md` (P11),
  `plans/evidence-index.md` (P12) exist.

---

## 0. Corrected disposition at a glance

C7 is deferred because **conjunctive entry gates are not all met** and because D-003 places every
worker in planning-only mode. It is **not** blocked by D-001 (already CLOSED) and **not** by
completion of C1–C6. Nothing in this document authorizes execution, source edits, commits, remote
access, or any gate relaxation. A change to any gate or file set needs explicit user/supervisor
approval in a durable record.

---

## 1. [RC1] Corrected gate facts, status, and dependencies

Each gate below is stated with its **actual** status and dated evidence. All entry gates are
**conjunctive** — every one must be satisfied before C7 may be scheduled; none is relaxed by time.

| # | Gate (ops-docs §6 entry) | Actual status (corrected) | Evidence |
|---|---|---|---|
| 1 | **Phase 1 release event/evidence** — E6 four runs PASS and tag cut via P7 workflow under user authorization | **UNMET.** The released artifact `v0.2.0` is **Phase 0**, not Phase 1. C7 must reference the real Phase 1 release event, not invent an artifact inside not-yet-created `docs/release/`. | `status.md` L412 "Phase 0 RELEASED: v0.2.0…"; ops-docs §6 entry 1; no Phase 1 tag/run recorded |
| 2 | **D-001 ruled by user** | **SATISFIED (CLOSED).** D-001 is the Mac BOX 3.1(c) **locale** ruling, ACCEPTED with `LC_ALL=C sort` run 2 as GREEN. It is **not** a "blocking claim correctness" issue and is not a current blocker. Its content consequence (runbook §D locale rules / ops.md) is a drafting input, not an unresolved decision. | `decisions.md` L6–16, L59; ops-docs §6 entry 2, §4.3 (LC_ALL=C lesson) |
| 3 | **Plan approval** — Phases 1–6 approved AND this ops-docs/C7 plan reviewed | **PARTIAL / verify separately.** USER RULINGS (L63) approves "Phases 1–6 as written in `phase-plan-r4.md`" (INFERRED where marked), but `phase-plan-r4.md` L12/L41 still carries an "unapproved until user accepts / INFERRED" caveat. Separately, ops-docs §6 entry 3 requires *this plan reviewed via R4* (`backlog.md` L36) — that specific review is **not confirmed here**. Do not claim all plan approval is settled; the reconciliation of the two records is itself a review item. | `decisions.md` L63; `plans/phase-plan-r4.md` L12, L41; ops-docs §6 entry 3 |
| 4 | **Sibling inputs landed and reviewed** — P7 release-cut workflow, P8 risk register, P11 stale-claims inventory, P12 evidence index | **LANDING STATUS:** P7/P8/P11/P12 files exist (`plans/release-cut-workflow.md`, `plans/phase0-risk-register.md`, `plans/stale-claims-inventory.md`, `plans/evidence-index.md`); "reviewed" status per ops-docs §6 entry 4 must still be confirmed. These P-inputs — **not C1–C6** — are the siblings that gate C7. | ops-docs §6 entry 4 (L189), §7 W4/W7; file presence verified |
| 5 | **D-003 planning-only hold lifted + remote/credential/destructive actions individually authorized** | **UNMET.** D-003 forbids source changes, remote access, benchmarks, commits; U1–U5 keep push/tag/release/PyPI local-only; lifecycle rehearsal and any instance action (e.g. `qolohnofwe` disposition) need separate USER approval. | `decisions.md` L26–28, L30–35; `plans/phase6-user-gated-items.md` L5, L9–13; ops-docs §6 entry 5, §8 R6 |

**DAG relationship (corrected).** C7 is an **independent branch** of the DAG; it does **not** depend
on C1–C6 completion and consumes none of their outputs as a gate. The old §1 item 4 and §7 table
asserting a C1–C6 dependency are withdrawn. C7 gates only on the P-inputs (P7/P8/P11/P12) and the
release/approval/hold gates above. It writes no C1–C6 file, so branch independence is preserved.

**Dated-basis note.** Gate statuses are as verified on 2026-12-17 and are time-sensitive; a future
scheduling decision must re-capture dated evidence for each before treating any gate as met.

---

## 2. File ownership (corrected; no unilateral scope)

Per `plans/phase6-execution-plan.md` C7 cell (L185–190), C7 may edit **only** these six files:

| File | Purpose | Status today |
|---|---|---|
| `docs/release/runbook.md` | Runbook §A–§F (merge output + diff audit) | Absent (`docs/release/` does not exist) |
| `docs/release/release-state.md` | Live-ledger release truth table | Absent |
| `docs/release/ops.md` | Remote-host lifecycle, env-server, Mac SSH, locale rules | Absent |
| `docs/release/README.md` | Index/overview of release docs | Absent |
| `docs/release/evidence-index.md` | Evidence index (consumes P12) | Absent |
| `scripts/doc_drift_sweep.py` | Drift-sweep tool (W4) | **Absent** — its creation is a **gated, separately approved** execution task, not "can be done now" |

- **Removed from C7 scope:** "Update `docs/history/`" and any archive/script promotion work. Root
  scatter archive moves (W6) and `scripts/a37.py` promotion (W5) belong to separately approved
  owners/tasks, not C7's file set. The old §3 "disjoint" note is corrected to match the plan exactly.
- No file in `docs/history/`, `plans/`, `status.md`, `backlog.md`, `decisions.md`, or `README.md`
  content is owned by C7. The root `README.md` is a **Tier-1 sweep target** (§4), not a C7 write
  target; its performance-provenance fix has its own owner.
- C7 may not promote a draft script to `scripts/` or commit anything while the D-003 hold stands.

---

## 3. [RC2] No unilateral waivers / no "execute now"

The following instructions from the original plan are **withdrawn in full**:

- §3 "scripts/doc_drift_sweep.py … Can be developed now (not gated)" — **removed**. Script creation,
  commit, and `docs/release/` population are execution-phase (W4/W1–W8) actions, all under the hold.
- Step 1 "Commit script to `scripts/` (not gated, can be done now)" — **removed**. A deferred plan
  may *draft* commands and file layouts, but must not authorize source edits or commits.
- §6 Risk 1/2 mitigations permitting execution with "even if incomplete" release or "D-001
  unresolved — claims pending" — **removed**. An incomplete Phase 1 release, an unmet gate, or
  pending sibling input does not permit early execution or softened claims.
- §9 "relax gating conditions" after 4 weeks — **replaced**: time elapsed is only a reason to
  **re-review evidence and re-confirm the gates with dated records**, never to relax a user gate.

**Standing rule.** All §1 entry criteria remain **conjunctive**. Any amendment to a gate, file set,
or authorization — including lifting the D-003 hold or authorizing remote/credential/destructive
actions — requires an explicit user/supervisor decision recorded durably (e.g. in `decisions.md`).
This document neither grants nor implies any such approval.

---

## 4. [RC3] Verification + acceptance aligned to ops-docs §§6–7

### 4.1 Verification command (future acceptance, not a current result)

```bash
python3 scripts/doc_drift_sweep.py        # exit 0 = Tier-1 clean
```

- `scripts/doc_drift_sweep.py` is **currently absent**; exit 0 is a **future acceptance criterion**,
  not a verified result. Do not claim it now.
- **Tier 1 = `docs/release/*` PLUS root `README.md`** (ops-docs §4.3 "Scope tiers") — the original
  plan's "all files in `docs/release/`" was incomplete.
- The sweep is fail-closed with three exit outcomes (ops-docs §4.3): **0 clean**, **1 STALE
  findings**, **2 tool error** (missing path / unreadable file); it consumes a sweep manifest and
  P11 seed claims, performs hash/HEAD-pin/wheel/status/cross-reference/secret checks under `LC_ALL=C`.
- Runbook §A–§F reproducibility is not a bare script exit: it requires an **authorized clean-checkout
  dry run** and the §3.3 **semantic-preservation diff audit** of the four source runbooks.

### 4.2 Work breakdown W1–W8 (ops-docs §7) — dependencies and evidence

| W-task | Depends on | Evidence / gate |
|---|---|---|
| W1 runbook merge plan + HEAD-pin policy decision brief | Entry 1–3 | Approved section mapping + **R2 HEAD-pin (user/supervisor decision)** resolved, not inferred |
| W2 apply merge → `runbook.md` + independent diff audit | W1 approved | §3.3 diff audit proving executable-block union semantically unchanged (modulo decided HEAD-pin), second-agent reviewed |
| W3 `release-state.md` + `README.md` from live ledger/handoff truth | W2 | Live-ledger release state; supersession banners |
| W4 sweep manifest + `doc_drift_sweep.py` + first full sweep report | W2, P11 | Sweep manifest, fail-closed sweep/report (exit 0 on Tier 1 including root README) |
| W5 `a37.py` promotion + registry schema + `ops.md` | Entry 5, D-001 | Authorized lifecycle rehearsal; secret-free registry; D-001 locale rule folded into §D/ops |
| W6 root-scatter archive moves + banners | W3 | **User-approved** D5-method disposition (separate owner, not C7) |
| W7 evidence index rebuild | W3, P12 | `evidence-index.md` covering session-3 artifacts + all 17 task dirs; `DELIVERABLES-INDEX.md` bannered |
| W8 authorized lifecycle rehearsal + final release-state audit | W4, W5 | Rehearsal 404 + `list`-empty confirmation; **fresh independent final release-state audit** indexed |

### 4.3 Acceptance — all eight ops-docs §6 exit criteria

C7 sign-off is **not** "five files exist and a script exits 0". Every criterion below must hold,
each mechanically checked and independently reviewed:

1. **Single runbook path:** `docs/release/runbook.md` §A–§F reproduces a release from a clean
   checkout in an **authorized** dry run; diff audit proves semantic preservation of four runbooks.
2. **Sweep green:** `doc_drift_sweep.py` exit 0 on **Tier 1 (`docs/release/*` + root `README.md`)** —
   no STALE pins/hashes/status claims; HELD items carry expiry conditions; report archived.
3. **Root scatter resolved:** the §2.1 seven files archived with reference checks (or bannered
   canonical versions per triage); root holds only shipped set + session state. *(W6, separate owner.)*
4. **Evidence index current:** `evidence-index.md` covers session-3 artifacts and all 17 task dirs;
   `DELIVERABLES-INDEX.md` bannered superseded.
5. **Lifecycle automation verified:** §5.2 rehearsal passed with 404 + empty-`list` confirmation;
   registry exists; `qolohnofwe` disposition resolved by **user decision**.
6. **No secrets persisted:** secret scan clean over `docs/release/`, `scripts/`, registries,
   rehearsal artifacts (redaction `<REDACTED>`).
7. **README claims honest:** every performance number sourced to a ≥5-repeat median+IQR Phase-4
   report or marked unverified/removed.
8. **Final release state audit:** fresh independent audit confirms 1–7 and is indexed.

---

## 5. Guarded execution checklist (draft only — NOT authorized now)

Every item is a future requirement adopted by the execution plan; none may be performed under the
current hold. The ordered preconditions are the conjunctive §1 gates plus W1–W8 dependencies.

**Pre-execution (all must be independently re-verified with dated evidence):**
- [ ] Phase 1 release event/evidence exists (E6 four runs PASS; P7 tag cut under user authorization).
- [ ] Gate 3 approval gap reconciled — Phases 1–6 INFERRED/unapproved caveat vs USER RULINGS, and
      **this ops-docs/C7 plan reviewed** (R4), both recorded.
- [ ] P7/P8/P11/P12 sibling inputs landed **and reviewed**.
- [ ] **D-003 planning-only hold lifted by supervisor**, and each remote/credential/destructive
      action separately user-authorized (U1–U5, lifecycle, `qolohnofwe`).
- [ ] C7 owner (Dev G) assigned and available.

**Execution (only after the above, under an approved execution task):**
- [ ] W1–W8 executed in dependency order; each W-task ends with an inbox report and two-agent review.
- [ ] Draft contents of §A–§F fold in the **already-CLOSED** D-001 locale rule (runbook §D / ops.md)
      as a drafting input; no claim is held hostage to an "unresolved D-001".
- [ ] Run the fail-closed sweep; confirm Tier-1 exit 0; archive the drift report.
- [ ] Satisfy all eight §4.3 acceptance criteria, including the independent final audit.

**Post-execution:**
- [ ] Report results to the supervisor; do **not** mark C7 **DONE** before the required independent
      review (R4 pattern) and explicit user sign-off.

---

## 6. Publishing and review guards (restored)

- **No push / tag / GitHub Release / PyPI action is implied by C7 completion.** Local commits, if
  any, remain on the branch and are governed by `plans/phase6-user-gated-items.md`:
  U1 push, U2 merge to `main`, U3 tag, U4 Release, U5 PyPI each require a **separate explicit user
  approval**; default is local-only (`decisions.md` L62 "Push / tag / release — NOT AUTHORIZED").
- C7 may not be marked **DONE** until (a) all eight §6 exit criteria pass, (b) an independent
  reviewer confirms them, and (c) the user signs off. "Notify user / mark DONE" is not a unilateral
  post-action.
- The U8/N1–N3 residual items and any untracked-evidence commit scope remain user-authorized
  separately; C7 does not absorb them.

---

## 7. Re-evaluation trigger (time = re-review, never relaxation)

Re-open this deferred plan for a **fresh evidence review** when any of the following occurs:
- Phase 1 release event/evidence is recorded (E6 four runs PASS + P7 tag under authorization);
- The gate-3 approval gap is reconciled and **this C7/ops-docs plan passes R4 review**;
- P7/P8/P11/P12 sibling inputs are **reviewed**, not merely present;
- The **D-003 hold is lifted** and needed remote/credential/destructive actions are authorized;
- The user explicitly authorizes C7 execution and names the owner.

If no trigger occurs within four weeks, re-check the **same conjunctive gates** with dated evidence.
Elapsed time never relaxes, drops, or auto-satisfies a gate; any change requires an explicit,
durably recorded user/supervisor decision.

---

## 8. Conclusion

C7 stays **DEFERRED** on genuinely unmet gates: the Phase 1 release event (v0.2.0 is Phase 0),
the gate-3 approval/review gap, P-input review confirmation, and the D-003 planning-only hold plus
per-action authorizations. D-001 is **CLOSED** and is not a blocker; C1–C6 completion is **not** a
dependency. C7 remains an independent DAG branch gated on P7/P8/P11/P12. No execution, source edit,
commit, remote/credential/destructive action, publishing step, or gate waiver is authorized here.

**Status:** DEFERRED — awaiting Phase 1 release evidence + approval/review reconciliation + sibling
input review + D-003 hold lift and per-action user authorizations. C7 is not DONE.

---

## 9. Change map (review → this fix)

| Required change | Where addressed |
|---|---|
| RC1 correct gate facts/deps: D-001 CLOSED, Phases 1–6 approval nuance, v0.2.0=Phase 0, siblings=P7/P8/P11/P12 not C1–C6, add D-003 + per-action auth | §1 table, §0, §8 |
| RC2 remove unilateral waivers / "execute now"; time ≠ relaxation; conjunctive | §3, §7 |
| RC3 align to ops-docs §§6–7: W1–W8, all 8 exit criteria, Tier 1 incl README, absent-script future gate, authorized dry run + diff audit | §4.1–4.3, §5 |
| RC4 restore ownership (5 docs + script, no docs/history) and publishing/U1–U5 guards; not DONE before independent+user review | §2, §6, §5 post |

---

*Prepared as the s24 fix of `plans/phase6-c7-deferred-plan-s24.md`. Read-only: no source edit, no
Git mutation, no execution authorization.*
