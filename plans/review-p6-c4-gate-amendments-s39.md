# Review — P6 C4 gate amendments (s39)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Scope:** Read-only review of the two tracked documentation amendments described in
`plans/work-p6-c4-gate-amendments-s39.md`. No source file was edited by this review.

## Required changes

### 1. Make the §4 amendment satisfy the approved P6 amendment marker

`plans/stale-claims-recheck.md:91` currently says **“resolved by the dated supersession
addendum”**. Both approved validator texts instead require the exact, case-sensitive marker
`Resolved by dated supersession` together with `supersession addendum`:

- `plans/phase6-c4-execution-checklist-fix-s24.md:217-220`
- `plans/phase6-c4-prep-s23.md:226-229`

The current standalone validator retains that requirement at
`plans/phase6-c4-validator/validator.py:171-180`. The submitted wording therefore leaves the
`amended` expression false. Change §4 to include the approved exact marker (and retain
`supersession addendum`), or obtain a separately approved validator/marker change; silently
using different wording does not meet the approved acceptance contract.

### 2. Remove the premature assertion that the phase-plan addendum is already inserted

`plans/stale-claims-recheck.md:91-94` says the entry “is resolved” by an addendum “inserted” in
`plans/phase-plan.md`. The current phase plan has **zero** `D5 supersession` markers, its four
historical D5 lines remain at L55/L63/L75/L86, and `git diff --exit-code -- plans/phase-plan.md`
returns 0. This is also consistent with the required scope that this stream leave
`plans/phase-plan.md` untouched; C4 owns the Step 1 insertion.

Rephrase the amendment as pending/conditional on the C4 Step 1 insertion rather than claiming a
completed insertion/resolution. Coordinate this wording with required change 1 so the exact P6
marker is present without asserting early completion. If that cannot be expressed truthfully
before C4 lands, hold the resolution wording until the addendum is applied. Do not expand this
stream to edit `plans/phase-plan.md`.

## Evidence that the other requested amendments are correct

- **Approved execution-plan edits:** row 9 is byte-for-byte the proposed replacement in
  `plans/phase6-c4-prep-s23.md:99-103`; check 2 now requires resolution **by a dated supersession
  addendum**; row 10's owner is `C3`, with no row-10 `C4/C3` cell remaining. These match
  `decisions.md:342-350` and checklist §1 items 1–5.
- **Historical recheck text preserved:** the recheck diff is an addition-only 10-line blockquote
  after L86. The historical claim, verification, status, and corrected sentence at L76–L86 are not
  rewritten. The amendment identifies the stale `copies remain` clause, records the task directory
  as absent in this checkout, and references the addendum, checklist, prep, execution plan, and the
  named supervisor decision.
- **Current absence facts:** all three named root duplicates and
  `.cao-tasks/20261205-phase0-resume` return `lexists=False`.
- **Protected files untouched:** both `plans/phase-plan.md` and
  `plans/review-phase-plan-r4-staleness-20261212.md` have empty diffs. The phase plan still has one
  `READY, NOT DELETED` occurrence and zero `copies remain` occurrences, consistent with checklist
  §3.2's whole-file P7 rule.
- **Language:** the added amendment and execution-plan edits are English. Section-sign characters
  in citations are not non-English prose.
- **Stream file set:** the path-scoped tracked diff contains only
  `plans/phase6-execution-plan.md` and `plans/stale-claims-recheck.md` (13 insertions,
  3 deletions). The worktree is shared and contains other streams' modifications, so an unscoped
  stat is not evidence of this stream's ownership.

## Commands, outputs, and exit codes

### Diff hygiene and file set

```text
$ git diff --check
(no output)
rc=0

$ git diff --check -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
(no output)
rc=0

$ git diff --stat -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
 plans/phase6-execution-plan.md |  6 +++---
 plans/stale-claims-recheck.md  | 10 ++++++++++
 2 files changed, 13 insertions(+), 3 deletions(-)
rc=0

$ git diff --name-only -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
plans/phase6-execution-plan.md
plans/stale-claims-recheck.md
rc=0

$ git diff --numstat -- plans/phase6-execution-plan.md plans/stale-claims-recheck.md
3	3	plans/phase6-execution-plan.md
10	0	plans/stale-claims-recheck.md
rc=0
```

For transparency, unscoped `git diff --stat` returned rc=0 but listed eight modified tracked files:
the two review targets plus `decisions.md`, `status.md`, and four `phase5-results/` files. Those
additional files are concurrent/other-stream work in the shared worktree, not attributed to this
amendment stream. The path-scoped stat above is the applicable two-file acceptance evidence.

### Approved wording and protected files

```text
row9_exactly_matches_prep_proposal: True
row10_owner_C3: True
row10_owner_C4_C3_remaining: False
check2_addendum_wording: True

$ git diff --exit-code -- plans/phase-plan.md plans/review-phase-plan-r4-staleness-20261212.md
(no output)
rc=0

phase-plan D5 supersession markers=0
phase-plan READY, NOT DELETED count=1
phase-plan copies remain count=0
```

### P6 and current-state checks

```text
contains supersession addendum: True
contains exact approved marker Resolved by dated supersession: False
approved P6 amended expression: False
contains actual lowercase wording: True

e4-auth-runbook-path-consistency-review.md: lexists=False
e6-gate-run-checklist-draft.md: lexists=False
manifest-pending-recheck.md: lexists=False
.cao-tasks/20261205-phase0-resume: lexists=False
```

### Relative-link acceptance command

The exact command was run with stdout/stderr captured in memory (no output file created):

```text
$ python3 scripts/check_relative_links.py --root .
Scanned 7675 Markdown files, 987 relative link(s).
OK=595  WARN=0  FAIL=392
exit_code=2
plans/phase6-execution-plan.md: diagnostic_lines=0
plans/stale-claims-recheck.md: diagnostic_lines=0
```

Thus the requested `OK=595 WARN=0 FAIL=392` baseline is preserved, with **0 new FAIL/WARN
diagnostics from either changed file**. Exit 2 reflects the pre-existing repository-wide broken
links; this review does not claim the global link gate is green.

## Review tooling note

One prior-memory lookup (`memdio decode ccdb1ac0-d38e-4c9a-a8eb-66f20e1b40df`) failed with a CRC
mismatch. The review continued using the repository's authoritative files and fresh command output;
the failed memory decode was not used as evidence.
