# Phase 6 — Phase 2 Work-Item Outline Scaffold (s24)

**Mode:** Read-only planning outline. This document does not authorize edits, moves, tests,
publication, or remote work. It records dependencies and an outline for follow-up planning only.

**Terminology guard:** “Phase 2” here means the requested planning/work-outline stage for Phase 6;
it is **not** the project roadmap’s “Phase 2 — Restore Python CI to green.” The latter is an
existing, separate project phase (see `plans/phase2-python-ci.md` and `plans/phase-plan-r5.md`).
The P6 execution plan calls its workstreams **chunks C1–C7**, not Phase 1/Phase 2 work packages.
No new P6 chunk or dependency is created by this scaffold.

## 1. Grounding and current decision context

Sources consulted:

- `plans/phase6-execution-plan.md` — scope, acceptance checks, ordered C1–C7 ownership/DAG, and
  user-gated decisions.
- `plans/phase6-docs-consolidation-plan.md` — broader consolidation success criteria and open
  workflow questions.
- `plans/work-p6-readiness-gate-table-s24.md` and its review — current P6 readiness compilation;
  its captured review states/counts are point-in-time, not permanent expectations.
- `plans/work-phase6-execution-sequence-fix2-s24.md` — additional/current blocker constraints,
  including C2 user rulings, C3 frozen-manifest requirement, absolute C6 gate, and C7 hold.
- `plans/phase1-gate-execution.md`, `plans/phase2-python-ci.md`,
  `plans/phase2-failure-inventory.md`, `plans/phase-plan-r5.md`, and `backlog.md` — distinguish
  existing project Phase 1/2 plans and evidence from the P6 C1–C7 work.

**State to carry forward:** the approved P6 readiness table records **0 READY, C1–C6 BLOCKED,
C7 HOLD**. The sequence-fix2 blocker register independently says the absolute strict-link gate
is still red, C3 has no approved frozen move manifest, C2 rulings are outstanding, and C7 is
blocked/deferred. Re-check live reviews and approvals before any later execution; do not copy
point-in-time counts or verdicts as timeless facts.

The phrase “Phase 1 approval” requires care. The project plan/backlog report the project Phase 1
release cut as complete (`v0.2.0`), while P6 C7 specifically requires its own Phase 1 release
event/evidence; the approved P6 gate table notes that `v0.2.0` is a **Phase 0** release, not that
C7 prerequisite. `decisions.md` D-009 authorizes E6 runs; it is not blanket approval for C7 or a
generic Phase 1 release. Before C7, verify the exact missing release evidence and obtain the
specific C7 execution approval rather than inferring either from the project Phase 1 label.
D-001 is recorded closed/accepted; do not list it as an open blocker. C7 also needs its separate
plan/review/approval and the other prerequisites in §3.

## 2. Phase 2 outline objective and boundaries

**Objective:** turn the existing P6 C1–C7 plan into a reviewed, executable work queue only after
each chunk’s prerequisites, ownership boundaries, and approval gates are met; retain the plan’s
acceptance checks and fail-closed behavior.

**In scope for this outline:** work-item sequencing, dependency tracking, approval/evidence
checkpoints, and identifying execution-readiness gaps. The plan does not recalculate a live
inventory, amend source plans, approve user decisions, or claim any chunk is ready.

**Out of scope / do not infer:**

- The existing Python CI repair work (project Phase 2) is separate. Its current plan describes
  dependency/environment choices, `Server.list_tools` investigation, test-matrix validation, and
  regression protection. `backlog.md` records prior results, including a local suite and review
  tasks, but this is not a P6 C1–C7 gate or deliverable.
- No benchmark, remote host action, destructive deletion, file move, source change, push, PR,
  tag, release, or external publication is authorized by this outline.
- Do not treat an approved checklist or a plan review as execution authorization. The readiness
  table explicitly keeps even some checklist-approved chunks blocked.
- Preserve disjoint ownership and frozen-input requirements; do not replace them with a dynamic
  `find`, count, broad script, or inferred approval.

## 3. Proposed work-item outline (existing chunks only)

### Work item A — readiness and authority checkpoint (before execution rounds)

- Reconcile the current execution-plan/review set and approved readiness table against the live
  tree. Record date/time, governing source versions, latest verdicts, and the outstanding gate for
  each chunk; treat counts and review state as time-bound.
- Confirm the authority and exact approval for each gated action. Preserve D-006’s default to
  archive/move rather than delete; deletion of non-owned files remains user-gated. Keep this
  round local-only: no push/PR absent explicit user authorization.
- Confirm whether C7’s Phase 1 release event/evidence prerequisite is actually satisfied under
  `phase6-ops-docs.md` §6, separately from Phase 0 evidence, D-009’s E6 authorization, and the
  project backlog’s Phase 1 release statement.
- **Exit:** a refreshed gate table with named evidence and no implied approvals. This checkpoint
  does not itself unblock any chunk.

### Work item B — C1, docs archivist (first round; currently BLOCKED)

- **Planned scope:** add `docs/README.md`; move the four specifically listed legacy plans into
  `docs/history/legacy-plans/`; perform the plan-prescribed path/reference preflight.
- **Required prerequisites:** resolve the current strict-link-gate blocker; review/accept the
  latest README-reference inventory; confirm the exact source/destination set and spelling;
  confirm execution authorization for the moves and any required deletion exception. Do not
  create/recreate the absent `GEMINI.md` or touch C2/C3/C4/C7-owned paths.
- **Acceptance evidence:** approved exact move list and README content; path/reference checks from
  the governing C1 checklist; no unapproved scope expansion. Record actuals for C5.

### Work item C — C2, root-docs maintainer (first round; BLOCKED and user-gated)

- **Planned scope:** handle only the approved dispositions for `GEMINI.md`, `memdio-issues.md`,
  and the README performance-table source/status, plus their scoped references and distinct
  C2 verification commands.
- **Hard gate:** obtain and record the user’s Q1/Q2/Q5 rulings. Current evidence says no rulings
  are recorded. `GEMINI.md` is absent/ignored: record its disposition only; do not edit or recreate
  it. Keep all specified outcomes/options and consequences explicit until a ruling is recorded.
- **Other gates:** resolve latest CHANGES_REQUESTED/unreviewed C2 option/disposition documents;
  retain the separate C2 relative-link, install dry-run, and reference-consistency checks. Do not
  claim those checks pass without a fresh run and captured result.
- **Acceptance evidence:** recorded user rulings, reviewed disposition, authorization for any
  non-owned deletion, and successful C2-specific checks; actuals flow to C5.

### Work item D — C3, plans librarian (first round; currently BLOCKED)

- **Planned scope:** `plans/README.md` and only the approved leaf moves into `plans/archive/`.
- **Hard gate:** produce and review one explicit frozen, per-file manifest (source, destination,
  owner, scope/status, and required hash/revision evidence). Also resolve restructure depth,
  collisions/untracked files, protected live controls/work products, and reference-rewrite
  authorization. Dynamic `find` output or candidate counts are inventory, never approval.
- **Acceptance evidence:** approved manifest and exact preflight, scoped reference checks, and a
  reconciled actual move log. No execution until merge-map/checklist review and all required
  authorizations are clear.

### Work item E — C4, claim corrector (second round; currently BLOCKED)

- **Dependency:** C1, C2, and C3 completed and reviewed; C4 does not start from partial or
  inferred upstream completion.
- **Planned scope:** reconcile the D5 row through the explicitly approved addendum mechanism and
  correct only authorized stale claims in kept-live docs; do not edit README or archived files.
- **Hard gates:** resolve the D5-specific authorization and plan amendments, stale-recheck
  predicates and unavailable citation, all live D5 statements, C3/C4 ownership/no-op conflict,
  and independent E3-owner/supervisor gates identified by current reviews. Latest checklist
  changes requested/unreviewed status must be cleared.
- **Acceptance evidence:** approved exact edit boundary, occurrence-aware checks against the
  live tree, resolved/superseded active claims with citations, and an auditable record. No
  archived source rewriting.

### Work item F — C5, audit-trail scribe (third round; currently BLOCKED)

- **Dependency:** C4 after C1–C3, but C5 is not mechanically unblocked merely because C4 is done;
  its own approvals and validators must pass.
- **Planned scope:** write/update the authorized consolidation summary and reference manifest
  from actuals, not planned moves.
- **Required inputs:** complete C1/C3 and contingent C2 actuals, untracked moves, approved
  reference edits, exceptions, execution dates, destination/summary path, and tested fail-closed
  validators. Resolve the flat-vs-`phase0/` summary-path conflict and filename spelling hold.
- **Acceptance evidence:** consistent inventory/no-overlap checks and validator results over the
  complete actual record; latest required reviews approved. Preserve C6 ownership/order boundary.

### Work item G — C6, verification engineer (fourth round; currently BLOCKED)

- **Dependency:** C1–C5 prerequisites complete and accepted, plus C6-specific D1–D7 decisions and
  scope/order resolution.
- **Hard acceptance gate:** strict checker exit 0, `FAIL=0`, and `WARN=0`; reject new identities.
  “No new failures” or a lower failure count is diagnostic, not success. The current gate table
  records an exit-2 failure (its exact counts are point-in-time, not an expected baseline).
- **Preconditions:** resolve C6 read-only vs checker-edit/remediation ownership, `.cao-tasks`
  policy, actual repairs, authorized tests/snapshot treatment, and the latest checklist/test-matrix
  review gaps. Execute verification only against the authorized frozen input set, then preserve
  commands, full outputs, and evidence paths.

### Work item H — C7, ops-docs owner (separate deferred branch; currently HOLD)

- **Planned scope:** ops/release docs and `scripts/doc_drift_sweep.py` only under the separate C7
  ownership boundary; not C1–C6 sign-off work.
- **Hard gates before starting:** Phase 1 release event/evidence as defined in
  `phase6-ops-docs.md` §6; specific C7 execution approval after the C7 plan review is accepted;
  P7/P8/P11/P12 sibling inputs landed **and reviewed**; D-003 planning-only hold lifted by the
  proper authority; applicable user-only/publishing and remote-action guards satisfied.
- D-001 is already accepted/closed, not an outstanding dependency. C7 is independent of C1–C6;
  do not falsely make their completion a C7 prerequisite or claim C7 completion authorizes
  push/tag/release/PyPI. The current gate table says C7 is HOLD; plan approval alone is not a go.

## 4. Dependency order and gate summary

```text
Readiness/authority checkpoint
      ├── C1 ─┐
      ├── C2 ─┼──> C4 ──> C5 ──> C6
      └── C3 ─┘

C7: separate branch; independently gated by Phase 1 release evidence,
    specific execution approval, reviewed P7/P8/P11/P12 inputs, and D-003 hold lift.
```

| Gate / item | Current scaffold state | Must be evidenced before execution |
|---|---|---|
| C1 | BLOCKED | strict-link prerequisite, reviewed inventory, authorized exact move list and preflight |
| C2 | BLOCKED / user-gated | recorded Q1/Q2/Q5 rulings, reviewed dispositions, explicit action authority and separate checks |
| C3 | BLOCKED | reviewed frozen per-file manifest, restructure-depth/collision/untracked policy, rewrite authorization |
| C4 | BLOCKED | C1–C3 accepted; D5/recheck/ownership/authorization conflicts resolved and current checklist approved |
| C5 | BLOCKED | complete upstream actuals, path/spelling conflict resolved, executable validators and approval |
| C6 | BLOCKED | C1–C5 accepted, D1–D7 and scope/order resolved, strict exit 0 / FAIL=0 / WARN=0 |
| C7 | HOLD / DEFERRED | distinct Phase 1 release evidence, specific C7 execution approval, reviewed siblings, D-003 hold lifted |

**No execution authorization is implied.** Reassess this table immediately before a future work
round; use the governing newest approved checklist/review and capture changes to status rather
than treating this scaffold as the source of truth.

## 5. Existing project Phase 1/2 plans — relevance and non-conflation

- The project Phase 1/release material describes E6/release evidence and release actions. The
  phase-plan sequencing records a hard Phase 1 entry edge for E6, a later release cut, and
  authorization of each release act. `phase1-gate-execution.md` also identifies out-of-scope
  Python CI issues and disallows treating its planning pass as having run live gates. Re-read the
  authoritative phase-plan, decisions, and release evidence for the exact C7 prerequisite; do not
  equate E6 authorization, Phase 0 release, project Phase 1 completion, and C7 execution approval.
- Project Phase 2 is **Python CI green-up**, not the P6 sequence. `phase-plan-r5.md` states entry
  is Phase 1 artifacts or explicit pull-forward, and exit is full pytest green in the 3.11–3.13
  CI matrix, zero collection errors without masking, Rust-workflow non-regression, documented
  `Server.list_tools` root cause/fix, and individual authorization for main/cross-branch pushes.
  `phase2-python-ci.md` provides older detailed fix/test ideas; its hypotheses are not authoritative
  over corrected phase-plan-r5 criteria. `phase2-failure-inventory.md` reports that expected
  collection errors did not reproduce in its captured environment. The backlog records prior
  local verification/reviews; none of these outcomes waive P6 C1–C7 gates.

## 6. Read-only handoff checklist

- [ ] Review this scaffold against the latest approved P6 execution plan and gate table.
- [ ] For each C1–C7 work item, link its current governing checklist/review and record latest
      verdict, required approvals, and evidence before assigning execution.
- [ ] Reconcile Phase 1 release evidence and approval language with the C7 entry criteria; retain
      unresolved conditions as blockers rather than filling gaps by inference.
- [ ] Keep the project Phase 2 Python CI line separate from this P6 chunk work queue.
- [ ] Do not start work while a mandatory gate, user ruling, authorization, or review is open.

