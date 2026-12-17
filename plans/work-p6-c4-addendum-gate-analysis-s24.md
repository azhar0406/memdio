# WORK — P6 C4 addendum gate analysis (session 24)

**Task:** compile the exact current required execution gates for the D5 addendum and where circularity arises, from `plans/review-work-p6-c4-addendum-verify-fix-s24.md` (CHANGES_REQUESTED) and the APPROVED `plans/phase6-c4-execution-checklist-fix-s24.md`.
**Mode:** READ-ONLY. No source edit, Git mutation, benchmark or execution.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Host:** Debian GNU/Linux 12, x86_64.

## 0. Result

C4's execution gate is **closed**. The gate set now has two layers: the older five-item gate quoted from draft §7, and newer prerequisites from `phase6-c4-execution-checklist-rewrite-fix-s24.md:12-46`. The newer layer is stricter, and C5 as amendment owner is **circular**. Nothing in this analysis authorizes execution.

## 1. Layer 1 — five-item gate (approved checklist fix §1; draft §7 L192-203)

1. Mechanism approval: dated supersession addendum approved in place of row 9's rewrite; record the missing D5 decision id without inventing one.
2. Boundary approval: "D5 row + its adjacent dated addendum block".
3. Ownership: `plans/stale-claims-recheck.md` §4 amendment assigned to an independent owner (draft says "plan owner or C5").
4. Execution-plan amendment: row 9 replacement text, check 2 wording, row 10 owner `C4/C3` → `C3`.
5. Row-10 BUMP/no-op confirmation, and the strict link gate recorded red (recorded, not waived, never claimed green).

Status: none recorded (`decisions.md` has no C4 addendum entry). The approved checklist is DRAFT pending a supervisor execution order.

## 2. Layer 2 — newer prerequisites (rewrite-fix §1/§2, not yet satisfied)

| # | Prerequisite | Source |
|---|---|---|
| G0 | An **actual D5-specific authorization record**, or an explicit decision resolving what evidence constitutes it. `user-only` (phase-plan L63), D-006 and `status.md:159` are explicitly **not** proof. | rewrite-fix §1 |
| G0b | Approval of the **exact addendum text** if the authorization resolution changes it. | rewrite-fix §1 last paragraph |
| G1 | Execution-plan amendments reviewed and approved *before* C4 work (row 9 dated-addendum, §3 check 2, row 10 → C3). | rewrite-fix §2 step 1 |
| G2 | Independent **non-C5** owner for the stale-claims amendment (C5 depends on C4). | rewrite-fix §2 step 4 |
| G3 | Dependency confirmation (C1/C2/C3) and a fresh preflight re-grep with stop-on-drift. | rewrite-fix §2 step 2 |
| G4 | Corrected validators with positive/negative/access-error tests, all ACTIVE stale-claim dispositions, narrative check and strict link check before sign-off. | rewrite-fix §2 step 6 |

The approved checklist fix is one revision older than rewrite-fix and quotes only Layer 1 as "blocking requirements". The review of the addendum-verify work says the document presents items 1-5 as sufficient, which they no longer are.

## 3. Where circularity arises

- **C4 → C5 → C4:** Layer 1 item 3 and draft §7 allow C5 to own the `stale-claims-recheck.md` §4 amendment, but the execution plan has `C4 → C5 → C6` (`phase6-execution-plan.md:191`). C4 completion would then depend on C5, which depends on C4.
- **P7 validator vs E3 edit:** `P7` is a whole-file predicate on `plans/phase-plan.md` and the recheck's stale "copies remain" clause lives in `stale-claims-recheck.md`; scoping P7 to the addendum to hide that clause was rejected (approved checklist §3.2). The E3 amendment must be done by someone else while C4's validator still reads the unamended file.
- **Authorization evidence:** the addendum's verbatim text says "the user's authorisation is the deletion authority" while no D5 decision id exists; a validator that checks for the text would pass on an assertion rather than a record (rewrite-fix §1). Requiring the record first, then text approval, then insertion avoids validating the claim against itself.
- **Gate item 4 vs step 1:** the execution-plan amendment is listed inside the C4 gate but must precede C4 execution; if it is treated as a C4 deliverable, C4 would amend the plan that authorizes C4.

## 4. Non-circular order (proposed, not an approval)

0. Supervisor/decision owner records D5 authorization evidence and mechanism/scope approvals → 1. Plan owner amends `phase6-execution-plan.md` and it is reviewed → 2. Independent non-C5 owner assigned and accepts → 3. C4 preflight re-grep → 4. C4 inserts the approved block → 5. Independent owner amends the recheck → 6. C4/verifier runs the full check set and records dispositions.

## 5. Open items

- Whether the addendum text must be re-approved after the authorization resolution.
- Who takes the stale-claims amendment (plan owner acceptance or another independent owner).
- Whether the strict link gate must be green or only recorded red for C4 (currently recorded red: exit 2, `OK=531 WARN=0 FAIL=359` at 09:16Z).

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c4-addendum-gate-analysis-s24.md` | This analysis (new) |
| `plans/review-work-p6-c4-addendum-verify-fix-s24.md`, `plans/phase6-c4-execution-checklist-fix-s24.md`, `plans/review-phase6-c4-execution-checklist-fix-s24.md`, `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md`, `plans/phase6-execution-plan.md`, `plans/work-p6-c4-addendum-verify-fix-s24.md` | Read only |

Read-only. No edit of checked documents, no Git mutation.
