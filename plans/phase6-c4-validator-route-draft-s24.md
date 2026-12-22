# P6 C4 validator-owner route draft (s24)

**Task:** draft read-only validator-owner route options with authorization gates, write locations
and frozen-artifact requirements from `plans/work-p6-c4-consolidated-fix2-s24.md` (absent, see §1),
`plans/work-p6-c4-validator-options-s24.md` and the approved C4 checklist.
**Mode:** READ-ONLY. This file is the only write. **No implementation authority is claimed**: this
draft does not authorize creating, editing or accepting any validator, and it does not select an
option.
**Capture:** 2026-12-17T10:2xZ · branch `phase5-parity` · HEAD moving.

## 1. Sources actually on disk

- `plans/work-p6-c4-consolidated-fix2-s24.md` — **does not exist** at capture. The existing base is
  `plans/work-p6-c4-consolidated-fix-s24.md` (170 lines, 09:17:05) with review
  `plans/review-p6-c4-consolidated-fix-s24.md` (CHANGES_REQUESTED, 09:31:37). Read instead.
- `plans/work-p6-c4-validator-options-s24.md` (7 lines, 09:34:07) — a compressed options note; its
  two paths are expanded in §3.
- The only **APPROVED** C4 checklist is `plans/phase6-c4-execution-checklist-fix-s24.md` (305 lines;
  review `plans/review-phase6-c4-execution-checklist-fix-s24.md`: APPROVED). Every later rewrite
  (fix2 08:58, fix3 09:42) is CHANGES_REQUESTED. The approved checklist contains the embedded
  validator (§3, `:150–231`).

## 2. Established facts (from the sources)

- The validator is **embedded** in the approved checklist (`checklist-fix:161–231`); there is **no
  standalone script** on disk (`find` for `*validate*c4*`/`*c4*valid*` outside the snapshot: none).
- Exit codes: 0 all predicates pass, 1 predicate failure (list printed), 2 IO/usage error. Absence
  is `os.path.lexists` False, never inferred from a failed command.
- The consolidated fix's proposed roles: (1) preparation/fixture testing by an independent plan
  maintainer appointed by the C4 supervisor/plan owner (not the executor, not C5/C6); (2)
  independent review by a separate verifier; (3) acceptance by the C4 supervisor/decision owner.
- The consolidated-fix review's RC2 says Gate 4 still offers "correct or independently supplement"
  while `:120` and the final gate require a corrected validator and forbid signoff on an unmodified
  or partially tested one. **One path must be chosen.**

## 3. Route options (neutral; none selected)

Common to all routes:

- **Precondition (authorization gate A0):** the C4 supervisor/plan owner records real role-holder
  names and approves the assignment in the designated authorization record. Until then the
  **validator gate is BLOCKED**.
- **Frozen inputs:** `plans/phase-plan.md` and `plans/stale-claims-recheck.md` at the capture HEAD,
  byte-exact; any future edit to them invalidates prior validator results and requires a re-run
  at the new bytes. Record HEAD, sha256 of both, and the validator's own sha256 with every result.
- **Required fixtures:** positive, negative, missing-path, access-error, malformed/stale date,
  altered/duplicate/misplaced addendum, wrong section/decision ID, unrelated-substring.
- **Evidence per run:** command, tool version, fixture, stdout, stderr, exit status.

### Route 1 — corrected embedded validator (the only one consistent with the approved checklist)

- **What:** keep the validator in the checklist (§3) but produce a *corrected* version, reviewed
  and accepted; do not create a standalone script.
- **Write locations (only if explicitly authorized):** none new; corrections to the checklist are
  plan-document edits requiring the plan owner's authorization.
- **Authorization gates:** A0, then maintainer preparation, then independent review, then C4
  supervisor acceptance.
- **Pros:** matches the approved artifact and the final gate; no ownership ambiguity.
- **Cons:** edits the approved checklist, so its approval must be re-established after the change.

### Route 2 — standalone validator package (the consolidated fix's path)

- **What:** `plans/phase6-c4-validator/validator.py` plus `plans/phase6-c4-validator/tests/`
  (fixtures and a test-results report), prepared by the appointed maintainer.
- **Write locations:** exactly those two paths; the authorization must state whether anything else
  is allowed. **No edits or directory creation are authorized until the record is approved.**
- **Authorization gates:** A0 → preparation → independent review → acceptance. A missing
  assignment, path authorization, review, fixture or acceptance record ⇒ **BLOCKED**.
- **Pros:** testable independently, fixtures preserved, no edit to the approved checklist.
- **Cons:** the checklist's approved text still refers to the embedded validator; the plan must be
  amended so the gate points at the standalone script (a plan-owner decision).

### Route 3 — independent supplement (the options note's second path)

- **What:** fully specify a supplement to the embedded validator.
- **Status:** the options note itself says this requires reconciling **all** signoff language
  across the review history and formal approval of the supplement's scope; that was not achieved.
- **Assessment:** heaviest authorization burden and the most ambiguous; it is a valid option only
  if the plan owner explicitly approves its scope. Not recommended by the sources.

## 4. Comparison

| | Route 1 | Route 2 | Route 3 |
|---|---|---|---|
| Consistent with approved checklist text | yes | needs plan amendment | partially |
| New paths | none | 2 authorized paths | supplement doc |
| Fixture/test artifacts | in plan | preserved in `tests/` | must be specified |
| Authorization burden | re-approval of edit | A0 + path scope | full signoff reconciliation |
| Blocking condition today | none beyond A0 | A0 | unresolved scope |

## 5. What this draft does not do

It does not assign roles, create directories, edit the checklist, approve a validator, or claim
that the authorization record exists. The C4 validator gate remains **BLOCKED** pending A0.

*Read-only; no source, plan, evidence or git state was modified.*
