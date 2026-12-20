# Independent review — Phase 6 C5 precondition 4 link baseline (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `98422d76`  
**Artifacts reviewed:**

- `plans/c5-link-baseline-s40.json`
- `plans/work-p6-c5-link-baseline-s40.md`

The baseline capture itself is accurate and internally consistent. Independent reruns and raw-JSON
comparisons reproduce all 392 submitted finding identities, all 62 per-source records, the parent
classification, snapshot/canonical duplicate analysis, and the warning lists. The checker policy is
unchanged, no exclusion is claimed as authorized, and the strict gate is correctly reported RED.

Approval is nevertheless blocked by the remediation section. It still says no route is selected even
though decision v1797758855 is closed A, and it gives concrete source-side candidate actions only for
the nine live `plans/` files. Snapshot and scratch findings retain unresolved disposition choices,
including a checker `SKIP_DIRS` option, contrary to the selected source-only/unchanged-checker route.
The report and JSON must be reconciled with the closed decisions and provide source-side candidate
handling for every owning source group.

This review was read-only except for this output file. No baseline artifact, checker, source, plan,
test, or validator was edited.

## Required changes

### 1. Reconcile route/owner status with the closed C5 opening decisions

The work report currently states:

```text
plans/work-p6-c5-link-baseline-s40.md:155-156
Status: candidate inventory only. No remediation route is selected or authorized by this
document. The absolute strict gate must pass ... before C5 acceptance.

plans/work-p6-c5-link-baseline-s40.md:192
C5 precondition 4 | baseline captured; route NOT authorized; absolute strict gate RED
```

The JSON likewise records:

```text
remediation_inventory.status:
candidate inventory only; no remediation or exclusion authorized by this document

remediation_inventory.authorized_route:
none recorded in this document; absolute strict gate must pass before C5 acceptance
```

That may describe the baseline's original capture instant, but it is stale as current governing
status. `decisions.md:389-397` closes **v1797758855 as A**: source-side retirement/repairs under
approved ownership, checker policy unchanged, absolute strict gate required. `decisions.md:399-408`
closes **v1797759190 as A**: C5 drafts first, the separate C6 verification/remediation owner completes
repairs before C5 acceptance, and strict green gates acceptance. The developer also voted for A.

**Required:** add a dated post-capture reconciliation in both the report and JSON identifying the
selected route and separate C6 ownership. Distinguish **route selection** from **execution
authorization**: this baseline need not authorize any edit, and must continue to state that no
exclusion or FAIL→WARN downgrade is authorized. Do not leave the unqualified current-status claim
that no route is selected. Preserve the original capture records as historical evidence.

### 2. Make the candidate remediation inventory completely source-side and owner-grouped

Section 8.1 is conforming for live files: it lists nine owning `plans/` paths and 102 findings with
source-side retirement/repair actions. The JSON's `by_source_path` data also correctly contains all
62 source paths. However, the actual candidate-action guidance stops there:

```text
plans/work-p6-c5-link-baseline-s40.md:177-180
Remediation of the live sources does not automatically fix snapshot copies ...
A remediation route must decide how snapshot copies are treated (retire the snapshot trees, or
accept them as historical/archive).

plans/work-p6-c5-link-baseline-s40.md:184-186
A remediation route may scope them out via checker SKIP_DIRS or remove the scratch directories,
but no such exclusion is authorized here.
```

These are unresolved route choices, not a completed **candidate source-side remediation inventory
grouped by owning source path** for the full baseline. The `SKIP_DIRS` possibility directly conflicts
with closed route A's unchanged checker policy. “Accept them as historical/archive” does not explain
how the absolute strict gate reaches zero without an exclusion, and neither snapshot nor scratch
section assigns concrete candidate action classes to their owning source paths.

**Required:** replace these alternatives with decision-A-compatible candidate actions for all parent
groups and owning source paths, including the three snapshot trees and four scratch roots. The
JSON's existing 62-row `by_source_path` inventory can be extended with a candidate source-side action
and owning remediation stream per row, or the report can provide an exact path-to-action mapping for
those rows. Remove the `SKIP_DIRS` candidate and any unresolved archive/exclusion route. Any actual
source retirement/removal remains subject to approved ownership; this review does not authorize it.

After correction, rerun JSON validation, the plain/strict and C3 gate checks, and `git diff --check`.
Keep the original 392-finding capture distinguishable from any later 395-failure repository drift.

## Capture identity and embedded-output integrity: PASS

Final reviewed artifact hashes:

```text
dbafdd6fd97c2638736b2d6282c60e5376abf5c4c779c3866cb4c3cff252d1cf  plans/c5-link-baseline-s40.json
d10599d69a7c908a7243818e3ecd5e0ea5cbc41e2346686ed07e3ae7ae914b89  plans/work-p6-c5-link-baseline-s40.md
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a  scripts/c3_link_gate.py
```

The submitted JSON identifies:

```text
generated_at_utc: 2026-12-20T09:51:40Z
cwd:              /home/node/work/memdio
branch:           phase6-archive
HEAD:             6942817a9326aef21821532e5dcf4c9c1c8c9f4c
status capture:   2026-12-20T09:37:32Z
status entries:   27 = 6 modified + 21 untracked
```

Independent `git rev-parse` returned the same branch and HEAD at review time. Parsing the embedded
status list returned exactly 27 entries and the declared 6/21 status-code partition. The six modified
entries are `decisions.md`, `status.md`, and four `phase5-results/` files; they are separate-stream
changes, not checker edits.

All five embedded captures have matching stdout/stderr SHA-256 attestations and declared physical
line counts. Their parsed summaries are:

```text
check_relative_links --root .          exit 2  OK=595 WARN=0 FAIL=392  395 stdout lines
check_relative_links --root . --json   exit 2  OK=595 WARN=0 FAIL=392  395 stdout lines
check_relative_links --root . --strict exit 2  OK=595 WARN=0 FAIL=392  395 stdout lines
c3_link_gate --mode strict             exit 2  OK=595 WARN=0 FAIL=392  395 stdout lines
c3_link_gate --mode archive-warn       exit 2  OK=595 WARN=6 FAIL=386  397 stdout lines
```

The primary capture declares 7,689 scanned Markdown files and 987 targets; the C3 wrapper declares
7,690 files with the same 987 targets. The submitted primary stdout contains 392 parseable, unique
finding lines. Independent raw-JSON comparison found the full finding set equal: zero missing and
zero extra identities.

## Independent checker reruns and concurrent drift: PASS with drift documented

Commands rerun at 2026-12-20T10:32:21Z through 10:32:29Z:

```text
$ python3 scripts/check_relative_links.py --root .
exit_code=2
Scanned 7725 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395

$ python3 scripts/check_relative_links.py --root . --json <external-json>
exit_code=2
OK=596  WARN=0  FAIL=395

$ python3 scripts/check_relative_links.py --root . --strict --json <external-json>
exit_code=2
OK=596  WARN=0  FAIL=395

$ python3 scripts/c3_link_gate.py --root . --mode strict --json <external-json>
exit_code=2
OK=596  WARN=0  FAIL=395
live_fail=395 live_warn=0 archive_downgraded_warn=0 archive_native_warn=0

$ python3 scripts/c3_link_gate.py --root . --mode archive-warn \
    --manifest plans/c3-archive-manifest.json --json <external-json>
exit_code=2
OK=596  WARN=6  FAIL=389
live_fail=389 live_warn=0 archive_downgraded_warn=6 archive_native_warn=0
```

Every command had empty stderr. The numerical drift from 392 to 395 is caused by exactly three new
broken identities and zero removed identities:

```text
plans/phase6-c5-validator/tests/fixtures/v3_rewrite_ok/archive/rw.md:3  ../../target.md
plans/phase6-c5-validator/tests/fixtures/v4_old_present/plans/test.md:3  target.md
plans/phase6-c5-validator/tests/fixtures/v4_unresolved/plans/test.md:3  ../nonexistent.md
```

These belong to the separate validator stream. Neither baseline output file has a checker diagnostic.
The drift therefore does not invalidate the original capture, but a future acceptance run must use a
fresh capture rather than treating 595/392 as current green evidence.

## Classification, source inventory, duplicates, and warnings: PASS

### Per-parent classification

Independent grouping of the 392 raw findings exactly matches the JSON:

```text
root plans/                                      102
.pytest-tmp/scratch                               32
phase5-results/source-snapshot-s24/tree           86
other                                            172
total                                            392

other = final-s24 mirror                          86
      + nested source-snapshot-s24 tree           86
```

There are 62 distinct owning source files. The nine live `plans/` counts also match exactly:
29, 25, 15, 14, 9, 4, 3, 2, and 1, in the same paths as report §8.1. The target-category totals match:
355 `.cao-tasks`, five typo targets, and 32 scratch/other findings.

For every one of the 62 source paths, the submitted `by_source_path` record matches the independently
computed parent group, finding count, kind counts, and target counts. There are no missing, extra, or
mismatched source records. Required change 2 concerns missing action guidance for non-live groups,
not incorrect inventory data.

### Canonical identities and snapshots

After mapping the three snapshot prefixes to their live relative paths and normalizing the four
scratch roots, independent analysis found:

```text
canonical distinct identities:       110
multiplicity distribution:          94 identities × 4; 16 identities × 1
snapshot findings per tree:          86 findings in 7 files
identities matching live per tree:   86
snapshot-only identities per tree:    0
live-only identity set:              exact match to JSON (16 identities)
```

The JSON's list ordering for live-only identities is not sorted, but set equality is exact and no
ordering requirement exists; this is not a defect.

### Warning lists

The primary checker warning list is empty in both the submitted and fresh JSON (`WARN=0`). The six
submitted archive-warn entries exactly match the independent earlier capture and remain unchanged in
the fresh run:

```text
plans/phase3-abi3-decision.md                       3
plans/phase3-remote-runbook-mac.md                  2
plans/archive/work-p6-merge-map-check-j-s26.md      1
total                                               6
```

Archive-warn is evidence only: it remains exit 2 and does not authorize downgrading live failures.

## Checker policy, stream scope, and repository hygiene: PASS

```text
$ git diff --exit-code -- scripts/check_relative_links.py scripts/c3_link_gate.py
checker_diff_rc=0

$ git status --short -- plans/c5-link-baseline-s40.json plans/work-p6-c5-link-baseline-s40.md
?? plans/c5-link-baseline-s40.json
?? plans/work-p6-c5-link-baseline-s40.md

$ git diff --check
diff_check_rc=0
```

Thus both checkers are unchanged from `HEAD`, the scoped output set is exactly the two declared
untracked files, and whitespace validation passes. Other shared-worktree artifacts belong to other
streams and are not attributed to this baseline stream.

The report correctly says no broad `.cao-tasks` exclusion, no FAIL→WARN downgrade, and no treatment
of exit-2 JSON as a clean gate. Required changes 1–2 must preserve those prohibitions while removing
the contradictory scratch `SKIP_DIRS` possibility.

## Acceptance matrix

| Requirement | Result |
|---|---|
| Branch/HEAD/capture working-tree identity recorded and internally consistent | PASS |
| Embedded output hashes, counts, lines, and exit codes | PASS |
| Independent plain/JSON/strict and C3 strict/archive-warn reruns | PASS — current drift documented |
| Exact 392-finding identity baseline | PASS |
| Per-parent and per-source classification | PASS — 392 findings, 62 sources |
| Duplicate/snapshot analysis | PASS — 110 canonical identities |
| Primary/archive warning lists | PASS — 0 and exact 6 |
| Candidate source data grouped by source path | PASS |
| Candidate source-side actions for every owning group | **FAIL — live files only; snapshots/scratch unresolved** |
| Route status reconciled to closed decision A | **FAIL — report/JSON still say no route selected** |
| No checker exclusion claimed authorized | PASS as a prohibition, but scratch `SKIP_DIRS` candidate must be removed |
| Checker policy unchanged | PASS |
| Strict gate RED, not green | PASS — exit 2 |
| Exactly two declared stream outputs | PASS within shared-worktree evidence |
| `git diff --check` | PASS — exit 0 |

The numerical and structural baseline is sound. The two remediation-governance corrections above
must be closed and the checks rerun before precondition-4 documentation can be approved. This review
does not authorize remediation, exclusions, C5 execution, or C5 acceptance.
