# P6 C4 Link-Gate Ownership — Corrected Status Note (s24)

**Purpose:** correct the earlier ownership summary using the actual fix2 review and its
acceptance-gate finding. This read-only note preserves verified historical measurements and
proposals; it approves no owner, remediation, waiver, or gate change. C4 remains **BLOCKED**.

**Review chain:**
- `plans/work-p6-c4-linkgate-analysis-s24.md` was approved as an accurate defect/measurement
  analysis by `plans/review-p6-c4-linkgate-analysis-s24.md`. That approval did not authorize a
  remediation, select an owner, or change the acceptance criterion.
- The prior summary `plans/work-p6-c4-linkgate-approved-note-s24.md` received
  `plans/review-linkgate-approved-note-s24.md` = **CHANGES_REQUESTED**.
- The relevant checklist revision is `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md`;
  its actual review, `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`, is
  **CHANGES_REQUESTED**. Its link-gate dependency analysis is substantially improved, but the
  non-strict L1 acceptance semantics remain unresolved. Do not describe fix2 as approved or say
  RC1 is fully closed.

## Verified historical link-gate facts

At the retained capture (2026-12-17 08:56Z; 2,111 Markdown files), the checker run recorded
`OK=531 WARN=0 FAIL=359`, exit 2. The categorized failures were:

| Historical category | Count | Recorded explanation |
|---|---:|---|
| Committed evidence-snapshot copies under `phase5-results/**/tree/**` | 258 | 86 per each of three scanned snapshot/tree layers. These are committed copies, not disposable live links. |
| Links to absent, gitignored `.cao-tasks/20261205-phase0-resume/...` session artifacts | 100 | 21 distinct targets across eight tracked `plans/` files; `.cao-tasks/` is absent and skipped by the checker walker. |
| Actual filename typo | 1 | `plans/phase3-linux-targets.md:320`: `phase3-wheel极matrix.md` should be `phase3-wheel-matrix.md`. |

The fix2 review independently confirmed `OK=531 WARN=0 FAIL=359` and the 258 + 100 + 1
classification. These are **historical, time-bound** values, not a current expected count. The
review notes a later scan had more Markdown files while retaining the same failure/target totals;
any future gate evidence must state its own UTC capture, exact command/flags, scan scope, and
counts.

The dependency facts also remain: C6 is read-only and downstream of C4/C5; it cannot own link
remediation. C3's existing edit set does not include the checker or the typo file, and its move
authority does not imply edit authority. C4 cannot self-remediate its own precondition without
circularity. These facts justify an independently authorized pre-C4 route; they do not decide what
the acceptance criterion permits.

## Gate semantics — unresolved acceptance-owner decision

The fix2 proposal's L1 policy would repair the typo and treat the remaining 100 historical
`.cao-tasks` targets as warnings while excluding snapshot-tree copies. Its stated result is
`FAIL=0, WARN=100`, exit 0 **only for the non-strict command**. Under `--strict`, warnings cause
failure; with `WARN=100`, strict cannot pass. Thus non-strict L1 is **not** merely another way to
prove the existing strict gate: substituting it changes the acceptance semantics.

The controlling checklist requires zero broken links and specifies `--strict`. Before any
non-strict, warning-tolerant `FAIL=0, WARN=100` route can replace that gate, the **acceptance-
criterion owner** must explicitly decide and record that this alternative is acceptable. A plan
owner's command amendment, checker-policy decision, named link-remediation owner, or task assignment
alone does not authorize changing the criterion. The fix2 review identifies the user as the owner
of the acceptance rule (while the supervisor may record a plan-owner amendment); no user decision
is recorded here. Alternatively, leave L1 blocked until its policy can satisfy the unchanged strict
zero-broken/no-warnings criterion.

Keep L3 separate: its baseline-relative/exclusion route is an explicit relaxation of the approved
gate and independently requires a recorded decision from the acceptance-criterion owner. Do not
merge L3's approval requirement into L1 as though L1 were already accepted, and do not describe
either route as selected. L2 remains nonviable as recorded: rewriting historical links does not
resolve the 258 snapshot-tree failures, and rewriting committed evidence would be inappropriate.

## Ownership proposals (not assignments)

- **L1 proposal:** before C4, authorize an independent link-remediation owner for the exact typo
  path and a checker-policy owner for exclusions/warnings, fixtures, and policy documentation;
  amend the plan to state the exact gate command and evidence. In addition to those permissions,
  the non-strict `FAIL=0, WARN=100` result requires the acceptance-owner decision above. Without
  that decision, L1 remains blocked or must be revised to pass the unchanged strict gate.
- **L2 proposal:** keep C4 blocked pending an authorized phase-level waiver naming target classes,
  decision ID, and post-policy evidence. No waiver is recorded.
- **L3 proposal:** baseline-relative gate change with explicit excluded scope and baseline digest;
  this is a gate relaxation and requires acceptance-owner approval. No approval is recorded.
- **Rejected proposal:** do not create placeholder `.cao-tasks` files; that would fabricate
  historical session evidence and would not remove the snapshot-tree failures.

Validator ownership/testing is a separate C4 blocker, not cured by a link-gate decision. The
previous note's verified finding remains: validator maintenance, independent review, pre-use test
matrix, write scope, and acceptance responsibility must be explicitly assigned; an unmodified
validator's exit 0 alone is supporting evidence, not sufficient acceptance. Other independent C4
prerequisites (including D5 authorization and plan amendments) remain governed by their own
approved records.

## Bottom line

1. The analysis is approved as an accurate record; it approves **no** remediation owner or route.
2. The actual fix2 checklist review is **CHANGES_REQUESTED**. It keeps C4 blocked and specifically
   requires the L1 non-strict `FAIL=0, WARN=100` semantics to be reconciled with the governing
   strict/zero-broken criterion. The dependency problem is documented, but the link-gate acceptance
   question is **unresolved**.
3. Before non-strict L1 can replace strict acceptance, obtain and record an explicit decision from
   the acceptance-criterion owner. Otherwise keep L1 blocked until it passes the unchanged strict
   gate. Keep L3 separately labeled as a gate relaxation requiring that owner's approval.
4. No route, owner, waiver, non-strict acceptance, or C4 signoff is approved or recorded by this
   note. C4 remains **BLOCKED**.

**References:** `plans/review-linkgate-approved-note-s24.md`;
`plans/work-p6-c4-linkgate-approved-note-s24.md`;
`plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`;
`plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md:115–172`;
`plans/work-p6-c4-linkgate-analysis-s24.md`.

**Read-only:** this note only was written. No checker, source, plan, evidence, or Git state was
modified; no tests, builds, or benchmarks were run.
