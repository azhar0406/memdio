# Independent re-review — Phase 6 C5 precondition 4 link baseline (s40, round 2)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3c0b5996` (replacement for recycled `98422d76`)  
**Artifacts reviewed:**

- `plans/c5-link-baseline-s40.json`
- `plans/work-p6-c5-link-baseline-s40.md`
- prior findings: `plans/review-p6-c5-link-baseline-s40.md`

Both R1 CHANGES_REQUESTED items are closed. The report and JSON now distinguish selected route A and
separate C6 ownership from execution authorization. Every one of the 62 original owning source paths
has a nonempty candidate source-side action, action class, remediation group, and C6 owner stream;
the former `SKIP_DIRS` and unresolved archive/exclusion alternatives are gone. The original 392-
finding capture remains intact and distinguishable from the later 395-failure drift.

This review was read-only except for this new R2 output file. The R1 review and developer artifacts
were not edited. Approval covers the precondition-4 baseline documentation only; it does not
authorize remediation, retirement/removal, exclusions, C5 execution, or C5 acceptance. The strict
gate remains RED.

## R1 item 1 — route and owner reconciliation: CLOSED

Report §7.1 (`plans/work-p6-c5-link-baseline-s40.md:163-181`) is a dated post-capture reconciliation
that preserves the original 09:37Z capture and records:

- **v1797758855 closed A:** source-side retirement/repairs under approved ownership, checker policy
  unchanged, no broad exclusion, no `SKIP_DIRS`/exception inventory, no FAIL→WARN downgrade;
- **v1797759190 closed A:** C5 drafts first, the separate C6 verification/remediation stream completes
  repairs before C5 acceptance, and a green absolute strict gate gates acceptance;
- **selection versus authorization:** route A is selected, but the baseline grants no source edit,
  retirement/removal, checker change, exclusion, or downgrade authorization.

Report §9 lines 249–259 repeats the same current state, including `Execution authorized by this
document = none`, original `FAIL=392`, later `FAIL=395`, and no authorized exclusions/downgrade.

The JSON mirrors this in `post_capture_reconciliation`, `remediation_inventory.status`,
`authorized_route`, and `gate_state`. Independent parsing confirmed:

```text
selected route: A — source-side retirement/repairs; decisions.md v1797758855 closed A
owner:          C6 verification/remediation stream; decisions.md v1797759190 closed A
execution_authorized_by_this_document: False
exclusions_authorized: none
no_broad_cao_tasks_exclusion: True
no_fail_to_warn_downgrade: True
exit2_json_not_a_clean_gate: True
```

The old wording is retained only in explicitly named historical fields:

```text
original_capture_status_historical
original_capture_authorized_route_historical
original_capture_c5_precondition_4_historical
```

This resolves the former stale unqualified “no route selected” status without falsely claiming that
this baseline authorizes execution.

## R1 item 2 — complete owner-grouped source-side actions: CLOSED

The JSON contains exactly 62 unique `remediation_inventory.by_source_path` rows. Independent parsing
of the embedded original primary stdout recovered 392 unique findings and 62 owning paths. Comparing
each path's count, kind counts, and target counts against every submitted row found:

```text
embedded_findings: 392
unique_embedded_findings: 392
source_paths_actual/submitted: 62 / 62
unique_submitted_paths: 62
source_set_exact: True
extra_submitted: []
finding_count_sum: 392
mapping_or_metadata_problems: []
all_owner_streams_C6: True
forbidden_candidate_SKIP_DIRS: []
archive_acceptance_candidates: []
```

Every row has all four required nonempty mapping fields:

- `remediation_group`
- `candidate_action_class`
- `candidate_source_action`
- `owning_remediation_stream`

The mapping partitions the original findings exactly:

| Remediation group | Owning paths | Findings | Candidate action |
|---|---:|---:|---|
| Root `plans/` | 9 | 102 | retire/repair stale links; fix the typo where applicable |
| Snapshot tree `source-snapshot-s24/tree` | 7 | 86 | source-side snapshot-tree retirement under approved ownership |
| Snapshot tree `source-snapshot-final-s24/tree` | 7 | 86 | source-side snapshot-tree retirement under approved ownership |
| Nested snapshot tree | 7 | 86 | source-side snapshot-tree retirement under approved ownership |
| Scratch root `.pytest-tmp/full` | 8 | 8 | source-side scratch-root retirement under approved ownership |
| Scratch root `.pytest-tmp/full2` | 8 | 8 | source-side scratch-root retirement under approved ownership |
| Scratch root `.pytest-tmp/full3` | 8 | 8 | source-side scratch-root retirement under approved ownership |
| Scratch root `.pytest-tmp/full4` | 8 | 8 | source-side scratch-root retirement under approved ownership |
| **Total** | **62** | **392** | **all mapped to C6** |

The action-class census independently reconciles to 32 scratch rows, 21 snapshot rows, seven live
link-retirement rows, one live typo row, and one live link-plus-typo row. Report §8.1–§8.3 accurately
summarizes the same nine live paths, three snapshot trees, and four scratch roots. No checker edit,
`SKIP_DIRS`, archive-acceptance alternative, or FAIL→WARN candidate remains. Actual removal/retirement
is explicitly conditional on approved ownership and is not authorized by this review.

## Original capture and drift remain distinguishable

All five original capture attestations still verify: stdout SHA-256 matches, physical stdout line
counts match, and exit codes remain 2. Parsed original totals are unchanged:

```text
primary / primary-json / strict: OK=595 WARN=0 FAIL=392, 987 targets
C3 strict:                      OK=595 WARN=0 FAIL=392
C3 archive-warn:                OK=595 WARN=6 FAIL=386
```

The 392 identities parsed from the current embedded original stdout were compared with the
independent pre-correction raw JSON rerun:

```text
original capture identities:       392
independent raw identities:        392
missing from refreshed artifact:     0
extra in refreshed artifact:         0
```

`post_capture_verification` separately records 991 targets and 595→596 OK / 392→395 FAIL drift, with
+3 findings and zero removed in the separate validator stream. It does not substitute the later 395
findings into the original baseline.

## Fresh acceptance reruns

Commands rerun at 2026-12-20T11:05:13Z through 11:05:19Z:

```text
$ python3 scripts/check_relative_links.py --root .
exit_code=2 stderr_len=0
Scanned 7728 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395

$ python3 scripts/check_relative_links.py --root . --strict
exit_code=2 stderr_len=0
Scanned 7728 Markdown files, 991 relative link(s).
OK=596  WARN=0  FAIL=395

$ python3 scripts/c3_link_gate.py --root . --mode strict --json <external-json>
exit_code=2 stderr_len=0
OK=596  WARN=0  FAIL=395
live_fail=395 live_warn=0 archive_downgraded_warn=0 archive_native_warn=0

$ python3 scripts/c3_link_gate.py --root . --mode archive-warn \
    --manifest plans/c3-archive-manifest.json --json <external-json>
exit_code=2 stderr_len=0
OK=596  WARN=6  FAIL=389
live_fail=389 live_warn=0 archive_downgraded_warn=6 archive_native_warn=0
```

These reproduce the report's post-capture counts. The scanned-file total is 7,728 at this later
capture, which the report already documents as concurrent drift from its 7,727-file run; target and
OK/WARN/FAIL counts are unchanged. No result is represented as green.

Additional acceptance checks:

```text
$ python3 -m json.tool plans/c5-link-baseline-s40.json > /dev/null
json_tool_rc=0

$ git diff --check
diff_check_rc=0

$ git diff --exit-code -- scripts/check_relative_links.py scripts/c3_link_gate.py
checker_diff_rc=0

$ git status --short -- plans/c5-link-baseline-s40.json plans/work-p6-c5-link-baseline-s40.md
?? plans/c5-link-baseline-s40.json
?? plans/work-p6-c5-link-baseline-s40.md
```

The refreshed artifact hashes at 2026-12-20T11:03:59Z were:

```text
c3f0dcd043088e10375107b4e2e32019df1802955cfcada622a0ee58493cf115  plans/c5-link-baseline-s40.json
93a875642cbd28cd8c02cd52b7e54440d0a9b994388c8ce63a13e2aaa0a752a9  plans/work-p6-c5-link-baseline-s40.md
```

The scoped status shows exactly the two declared developer outputs. Other shared-worktree changes
belong to separate streams and are not attributed to this baseline correction. This R2 review file is
a separate review-stream output.

## Acceptance matrix

| R2 requirement | Result |
|---|---|
| JSON parses | PASS — `json.tool` exit 0 |
| Dated report/JSON reconciliation | PASS |
| Route A and separate C6 order/owner | PASS |
| Route selection distinguished from execution authorization | PASS |
| Exact 62 original source paths | PASS — zero missing/extra |
| Every row has candidate source-side action/class/group | PASS — 62/62 |
| Every row owned by C6 stream | PASS — 62/62 |
| Per-path count/kind/target metadata | PASS — all 392 findings reconcile |
| Three snapshot trees and four scratch roots covered | PASS |
| No `SKIP_DIRS`/archive/exclusion/downgrade candidate | PASS |
| Original 392 capture preserved and attested | PASS |
| Later 395 drift separate and reproducible | PASS |
| Strict gate not called green | PASS — all fresh strict runs exit 2 |
| Checker policy unchanged | PASS — diff exit 0 |
| Exactly two declared developer outputs | PASS within shared-worktree evidence |
| `git diff --check` | PASS — exit 0 |

Both R1 findings are independently verified closed. **No further changes are required for this
precondition-4 baseline submission.** C5 acceptance remains blocked until the separate C6 stream
completes approved source-side remediation and a fresh absolute strict gate returns exit 0 with
`FAIL=0 WARN=0`.
