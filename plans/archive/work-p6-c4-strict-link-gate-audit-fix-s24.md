# P6 C4 strict-link gate audit — corrected (s24 fix)

**Task:** resolve the CHANGES_REQUESTED item in `plans/review-work-p6-c4-strict-link-gate-audit-s24.md`
(gate authority and precedence) against `plans/work-p6-c4-strict-link-gate-audit-s24.md` (96 lines,
7,012 B, sha256 `ec922edb27acb6126f8be7e13bfded36a35d2a6c77bed1c6620f60dd108a9428` — replaced by this
file). It supersedes that audit where they differ.

**Correction in one sentence:** the prior audit treated the consolidated note's zero-warning rule as a
controlling delivery condition and called the approved checklist's strict invocation "consistent" with
it; both statements are withdrawn. The consolidated note is a recommendation whose own review is
CHANGES_REQUESTED, the approved checklist requires a strict run but not a strict **pass**, the approved
execution plan states the zero-broken condition with the **non-strict** command, and the strict
zero-warning requirement exists only in unapproved revisions. The precedence/acceptance decision is
**unresolved**, so C4 remains blocked and neither candidate rule may be claimed as the approved final
criterion.

**Mode:** READ-ONLY. No checker, plan, source, decision or evidence file was edited; no Git mutation.
Runs performed: the two whole-root checker modes, once each, read-only, output captured outside the
repository. This file is the only write.

**Capture:** 2026-12-17T11:44Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

---

## 1. Source identity and actual status

| Document | Size / lines / sha256 | Review status | What it can establish |
|---|---|---|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | 305 lines, 18,034 B, `e7ade60d…8f2` | **APPROVED** (`plans/review-phase6-c4-execution-checklist-fix-s24.md`, `fc3852ec…e06`, `:3–6`) | The approved C4 checklist content. Approval scope: it closes the eight items of `review-phase6-c4-execution-checklist-s24.md`; it does not approve later revisions or any execution order. Its link rule is *run strict, record, do not claim green* (`:273–291`) |
| `plans/phase6-execution-plan.md` | 276 lines, `6ee16d97…860` | plan of record for the DAG | Final checks "must pass to sign off" (`:134`); check 1 is **zero broken relative links** via `python3 scripts/check_relative_links.py` → `missing=0` (`:136`), and C4's chunk verification uses the same **non-strict** command (`:170`) |
| `plans/work-p6-c4-consolidated-fix-s24.md` | 170 lines, 20,228 B, `666c9cf1…c89` | **CHANGES_REQUESTED** (`plans/review-p6-c4-consolidated-fix-s24.md`, `eb533ec0…53b`, `:3`) | A **recommendation** only; it says so itself (`:1–3`) and records C4 as blocked (`:16–20,163`). Its strict zero-warning delivery rule (`:147–155,163`) is a proposal, not approved authority |
| `plans/work-p6-c4-consolidated-fix2-s24.md` | 177 lines, 24,091 B, `83681699…360` | **no review yet** | The consolidated note's corrected revision (written 2026-12-17T11:42Z); still a planning recommendation, and its link-rule text is carried from the same unapproved chain. It does not authorize a criterion |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | `40f8cb21…ab7` | **CHANGES_REQUESTED** (`review-…-rewrite-fix-s24.md`, `:3–8`) | Later checklist revision; not approved |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` / `…-fix3-s24.md` | `5bf274ad…186` review / `b16ce472…fac` | **CHANGES_REQUESTED** (fix2 review, `:3,12–14`); **no review of fix 3 found** | Later revisions; fix 3 records C4 blocked with link semantics unresolved; neither is an approved executable checklist |
| `plans/work-p6-c4-linkgate-approved-note-s24.md` | 116 lines, `67d7df81…862` | analysis APPROVED | Approves the **analysis/measurements only**; no owner, policy, waiver or remediation (`:16–21`) |

**Consequence:** there is no single approved document that states the C4 link delivery criterion for
the current tree. Approval of the intermediate checklist covers evidence capture; the plan's final
check uses the non-strict command; the strict **zero-warning pass** condition appears only in the
consolidated/rewrite chain, all of whose members are unreviewed or CHANGES_REQUESTED.

## 2. Strict versus non-strict semantics (unchanged; re-verified)

`scripts/check_relative_links.py:13–16,208–224,274–276`:

| Mode | Exit success condition | Effect of warnings |
|---|---|---|
| Non-strict: `python3 scripts/check_relative_links.py --root .` | Exit 0 if there are no broken links (`FAIL=0`). | Reported, but do not cause a nonzero exit. |
| Strict: `python3 scripts/check_relative_links.py --root . --strict` | Exit 0 only if `FAIL=0` **and** `WARN=0`. | Any warning exits 2, like a broken link. |

Usage errors exit 3. A run that exits 2 is evidence of a failed condition, not a pass. Recording a
run, or obtaining a validator exit 0, cannot substitute for the link acceptance condition.

Read-only capture at 2026-12-17T11:44:07Z (both modes, whole root): exit **2**, `Scanned 2434
Markdown files, 890 relative link(s). OK=531 WARN=0 FAIL=359`. The counts are a time-bound observation,
not a baseline. The two modes agree here only because `FAIL>0` dominates; the modes differ exactly
when `FAIL=0` and `WARN>0`.

## 3. The three candidate link rules (no approved single winner)

| Rule | Source and status | What it actually requires |
|---|---|---|
| **P — plan rule** | `plans/phase6-execution-plan.md:134–136,167–170`, plan of record | `python3 scripts/check_relative_links.py` (non-strict) → `missing=0`; "Each must pass to sign off" (`:134`). Warnings are tolerated by the command |
| **C — checklist rule** | `plans/phase6-c4-execution-checklist-fix-s24.md:273–291`, APPROVED | Run the **exact strict** command immediately before the C4 report; capture stdout, exit code and UTC; record them; **do not claim green**, do not fix, do not waive. The C4 final delivery bullet requires the run and its record — it does **not** state that the run must pass (`:290`) |
| **S — strict-pass rule** | `work-p6-c4-consolidated-fix-s24.md:147–155,163` (recommendation, CHANGES_REQUESTED) and the rewrite-fix chain (all CHANGES_REQUESTED or unreviewed) | Strict `FAIL=0, WARN=0` must pass before signoff; a red run is not passing; a waiver needs separate authorization |

Two distinctions the prior audit blurred:

- **A strict invocation is not a strict-pass requirement.** Rule C satisfies itself by running and
  recording the strict command; rule S adds a pass condition that no approved document states.
- **A plan amendment is not a criterion decision.** Rule P's command is non-strict, but substituting
  the non-strict command for the checklist's strict invocation changes what is being observed; and a
  WARN-tolerant acceptance condition is a change to the acceptance criterion itself, which requires the
  authority that owns that criterion — not a plan edit, a checker-policy owner, or a remediation owner
  (`review-phase6-c4-execution-checklist-rewrite-fix2-s24.md:3,12–14`).

## 4. What the consolidated note can and cannot do

- It **cannot** supersede the approved checklist. Its own §1–3 call it a recommendation, not an
  authorization or execution order, and its review is CHANGES_REQUESTED.
- It **cannot** establish the controlling no-warning criterion. That sentence (`:153`) is the
  unapproved proposal S, not a statement of approved plan text.
- It **can** be used as a correct statement of the *risk*: under rule C the run is red and recorded;
  under rule P the signoff check fails while `FAIL>0`; under rule S the gate fails outright. On the
  current tree every candidate rule blocks C4, which is why the conservative conclusion survives
  regardless of which rule is eventually chosen.

The same limit applies to its fix 2: correcting review history and the validator path does not convert
the note into an authorization, and fix 2 has no review yet.

## 5. The unresolved precedence/acceptance decision (new, explicit)

**Decision needed (not made here):** which link rule governs C4 signoff on the current tree —

- (P) the execution plan's non-strict zero-broken check,
- (C) the approved checklist's strict run plus record (no pass requirement), or
- (S) a strict zero-warning pass, possibly with a separately approved WARN-tolerant or scope-limited
  replacement.

Rules are not interchangeable: P tolerates `WARN>0`; C is compatible with a red run; S rejects both
warnings and failures. The choice, and any WARN-tolerant or scope-limiting variant (L1/L3), must be
recorded as a decision by the authority that owns the acceptance criterion, in the designated decision
record, with its exact command, scope and pass condition. Until that record exists:

- do **not** claim the strict zero-warning rule is the approved final criterion;
- do **not** claim a WARN-tolerant non-strict result is an approved replacement;
- do **not** treat a strict invocation, a recorded red run, or a validator exit 0 as a link pass;
- do **not** sign off C4 on any link evidence that has not been measured against the eventually
  recorded rule.

This audit does not name that authority and grants no authority of its own.

## 6. Outstanding gates (revised)

1. **Precedence/acceptance decision (new, blocking).** Record which of P/C/S governs, with exact
   command, scope and acceptance owner, before link evidence is used for signoff.
2. **Remediation owner/scope.** Independent, authorized pre-C4 owner with exact file scope, or an
   approved dependency/ownership amendment that removes the C4/C6 cycle. C6 is read-only and
   downstream (`phase6-execution-plan.md:179–183,191`) and is not an implementation owner. The approved
   analysis is not an owner assignment (`work-p6-c4-linkgate-approved-note-s24.md:16–21`).
3. **L3 remains a gate relaxation.** A baseline-relative/exclusion scope needs the criterion-owner's
   explicit decision and a recorded plan/waiver amendment; a strict run over an altered scope is not
   the original whole-root strict run.
4. **L1 remains a criterion change.** `FAIL=0, WARN=100` exiting 0 non-strict is not a strict pass and
   cannot be treated as one without the decision in item 1.
5. **Evidence after a decision.** Capture exact command and flags, root/cwd, UTC, checker
   version/hash, stdout/stderr, exit code and counts. Under S require `FAIL=0, WARN=0`/exit 0; under an
   authorized variant record its decision ID and report the outcome as policy-qualified, never as a
   strict pass.

## 7. Conclusion (corrected)

1. The approved checklist and the execution plan impose **different link obligations**: run-and-record
   strict (C) versus non-strict zero-broken (P). Neither approved document requires a strict **pass**.
2. The zero-warning strict pass (S) is a proposal confined to the consolidated/rewrite chain, whose
   reviews are CHANGES_REQUESTED or absent; it is not controlling authority.
3. Therefore the precedence/acceptance decision is **unresolved**, and no document establishes the
   C4 link criterion for the current tree.
4. On the current tree every candidate rule fails (`FAIL=359`), so **C4 remains blocked** under any
   reading. A fresh-but-red run, a strict invocation, or a plan edit changes nothing.
5. This audit grants no authority, selects no rule, assigns no owner and makes no gate change.

*What cannot validate this audit: a plan amendment alone, a checker-policy label, a named remediation
owner, an APPROVED analysis note, a non-strict exit 0, or a strict invocation without a passing result.
Only the recorded criterion-owner decision plus contemporaneous evidence measured against that exact
rule can settle the gate.*
