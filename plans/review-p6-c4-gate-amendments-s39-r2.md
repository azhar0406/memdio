# Re-review — P6 C4 gate amendments (s39, round 2)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Scope:** Read-only verification that both CHANGES_REQUESTED items in
`plans/review-p6-c4-gate-amendments-s39.md` are resolved. No source file was edited by this review.

## Prior findings closed

### 1. Exact P6 marker — resolved

`plans/stale-claims-recheck.md:91` now contains the exact case-sensitive text
`Resolved by dated supersession`; §4 also contains `supersession addendum`. The approved P6
`amended` expression therefore evaluates to true. This matches
`plans/phase6-c4-execution-checklist-fix-s24.md:217-220` and
`plans/phase6-c4-prep-s23.md:226-229`.

```text
exact_P6_marker_present: True
supersession_addendum_present: True
approved_P6_amended_expression: True
```

### 2. Premature insertion claim — resolved

The amendment now says `pending insertion` by the C4 executor and uses the conditional wording
`once the C4 executor inserts the supersession addendum` (`plans/stale-claims-recheck.md:91-95`).
It no longer says the addendum was inserted or that the historical clause is already superseded.
The old completed-resolution wording is absent.

```text
pending_insertion_present: True
conditional_once_inserts_present: True
premature_inserted_in_phase_plan_claim: False
old_completed_resolution_wording: False
phase-plan_D5_supersession_markers: 0
```

This is consistent with C4 retaining ownership of the future Step 1 insertion and with this
independent stream leaving `plans/phase-plan.md` untouched.

## Other acceptance evidence

- The execution-plan amendment is intact: row 9 still exactly matches the approved prep proposal,
  check 2 retains the dated-supersession-addendum wording, and row 10 remains owned by `C3`.
- The recheck change remains an addition-only blockquote after the historical L86 sentence; the
  historical lines are not rewritten.
- The path-scoped tracked diff contains only `plans/phase6-execution-plan.md` and
  `plans/stale-claims-recheck.md`.
- `plans/phase-plan.md` and `plans/review-phase-plan-r4-staleness-20261212.md` both have empty
  diffs. The phase plan retains one `READY, NOT DELETED` occurrence.
- The new amendment is English; citations and Markdown punctuation introduce no non-English prose.
- `plans/work-p6-c4-gate-amendments-s39.md` accurately records the fix-2 marker and
  pending-insertion corrections.

## Commands, outputs, and exit codes

### Diff and protected-file checks

```text
$ git diff --check
(no output)
rc=0

$ git diff --check -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
(no output)
rc=0

$ git diff --stat -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
 plans/phase6-execution-plan.md |  6 +++---
 plans/stale-claims-recheck.md  | 11 +++++++++++
 2 files changed, 14 insertions(+), 3 deletions(-)
rc=0

$ git diff --name-only -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
plans/phase6-execution-plan.md
plans/stale-claims-recheck.md
rc=0

$ git diff --numstat -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
3	3	plans/phase6-execution-plan.md
11	0	plans/stale-claims-recheck.md
rc=0

$ git diff --exit-code -- plans/phase-plan.md plans/review-phase-plan-r4-staleness-20261212.md
(no output)
rc=0
```

Execution-plan content checks:

```text
row9_exactly_matches_prep_proposal: True
row10_owner_C3: True
check2_addendum_wording: True
phase-plan_READY_NOT_DELETED_count: 1
```

### Relative-link acceptance command

The exact command was rerun with stdout/stderr captured in memory:

```text
$ python3 scripts/check_relative_links.py --root .
Scanned 7676 Markdown files, 987 relative link(s).
OK=595  WARN=0  FAIL=392
exit_code=2
plans/phase6-execution-plan.md: diagnostic_lines=0
plans/stale-claims-recheck.md: diagnostic_lines=0
```

The required baseline is unchanged at **OK=595 WARN=0 FAIL=392**, with zero diagnostics from either
changed file. Exit 2 is the known pre-existing repository-wide link state and is not represented as
a green global gate.

All requested re-review criteria pass; no changes are required.
