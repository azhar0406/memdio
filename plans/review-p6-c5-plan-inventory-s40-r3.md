# Independent re-review — Phase 6 C5 plan inventory (s40, round 3)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifacts reviewed:**

- `plans/c5-top-level-plan-inventory-s40.tsv`
- `plans/work-p6-c5-plan-inventory-s40.md`
- prior findings: `plans/review-p6-c5-plan-inventory-s40-r2.md`

All three R2 CHANGES_REQUESTED items are closed. The printed role and disposition partitions now
sum to the actual 3,055 TSV rows; the `stale-claims-inventory.md` KEEP_LIVE rationale accurately
describes the audit and is supported by the protected recheck; and the SELF-sentinel/external-
attestation scheme verifies against the final bytes. Independent field-count, path, hash, line,
tracking, disposition, frozen-row, and whitespace checks pass. **No further changes are required for
this inventory submission.**

This review was read-only except for this output file. The inventory, work report, prior reviews,
plans, scripts, tests, and validators were not edited. Approval covers the stated capture boundary;
it does not authorize C5 execution, which remains stopped pending manifest revision/approval.

## R2 item 1 — partition count corrected: CLOSED

The report now declares `role RESERVED = 2`, matching the TSV exactly. Independent counts are:

```text
role MOVE_SRC:             160
role RESERVED:               2
role LIVE_PROTECTED:         6
role EXTRA_UNCLASSIFIED:  2887
role sum:                 3055
actual TSV data rows:     3055

disposition ARCHIVE:              160
disposition RESERVED:               2
disposition KEEP_LIVE:              9
disposition ARCHIVE_IN_REVISION: 2877
disposition DEFER_PENDING_OWNER:    7
disposition sum:                 3055

TRACKED:   3038
UNTRACKED:   17
sum:       3055
```

Thus both the role and disposition predicates partition every row exactly once, and every printed
count reconciles. The extra-only class partition also reconciles:
`2877 ARCHIVE_IN_REVISION + 3 KEEP_LIVE + 7 DEFER_PENDING_OWNER = 2887 extras`.

### Capture enumeration and digest

The TSV has 3,056 records including its header and 3,055 unique decoded data paths. Sorting those
paths and hashing their newline-joined representation (with no additional trailing newline)
reproduces the report's capture digest exactly:

```text
TSV path-set SHA-256:
70d0bf07917ee3b697ace28b27c462468b484e38d4aab86682b0c256984527a3

report postscript enumeration SHA-256:
70d0bf07917ee3b697ace28b27c462468b484e38d4aab86682b0c256984527a3
```

At review time, the live directory contained one additional file,
`plans/work-p6-c5-validator-s40.md`. Its mtime is **2026-12-20 10:18:12 UTC**, after the inventory's
final capture boundary at **10:14:25 UTC**. Excluding that sole later file reconstructs exact equality
with the TSV set; no TSV path is absent from the live tree. This supports the report's 3,055-file
capture-boundary claim and does not represent a stale submitted capture.

## R2 item 2 — stale-claims rationale corrected and supported: CLOSED

The TSV row now records:

```text
path:       plans/stale-claims-inventory.md
role:       EXTRA_UNCLASSIFIED
class:      KEEP_LIVE
disposition:
read-only stale-claims audit whose findings drive the LIVE_PROTECTED recheck register
plans/stale-claims-recheck.md §3; keep live as the audit source while the recheck stream
is active; owner-reviewed KEEP_LIVE
```

Independent source checks support this wording:

- `plans/stale-claims-inventory.md:1` titles the file **“Stale Claims Inventory — memdio”**.
- Its line 5 declares planning-only/read-only audit mode, and line 7 records its P11 audit origin.
- `plans/stale-claims-recheck.md:3` explicitly defines its scope as re-verification of
  `plans/stale-claims-inventory.md` claims against live files.
- Recheck §3 (`plans/stale-claims-recheck.md:62-72`) is a concrete claim-from-inventory
  re-verification, and the document contains further ACTIVE claim checks.
- The inventory's own `plans/stale-claims-recheck.md` row is `LIVE_PROTECTED / KEEP_LIVE` and calls
  it the live independent-owner recheck register.

The former copied “live user-gate register” rationale is absent. The new rationale matches the
actual file and its live audit-source relationship.

## R2 item 3 — SELF sentinels and final external attestations: CLOSED

Exactly two rows have `SELF` in both the SHA-256 and line fields: the TSV and its work report. Both
are flagged `SELF_REFERENTIAL_EXTERNAL_ATTESTATION`; no partial or unflagged sentinel row exists.

### TSV final-byte attestation

```text
$ sha256sum plans/c5-top-level-plan-inventory-s40.tsv
04f5b01e582e759cde47f9653148ce0e7874c6aab1da70279f2340c3befbfb94

$ wc -lc plans/c5-top-level-plan-inventory-s40.tsv plans/work-p6-c5-plan-inventory-s40.md
 3056 971939 plans/c5-top-level-plan-inventory-s40.tsv
  103   8584 plans/work-p6-c5-plan-inventory-s40.md
```

These values exactly match the postscript: 971,939 bytes, 3,056 newline-terminated physical lines,
and SHA-256 `04f5b01e…fb94`.

### Report-body attestation

```text
$ head -c 6997 plans/work-p6-c5-plan-inventory-s40.md | sha256sum
0b5c765969ca394f0e6341690f29a8e51afa8a73ae80578c49d66b5bc30028e5  -
head_sha_rc=0,0
```

The first 6,997 bytes contain exactly 92 newline-terminated lines, end with a newline, and are
immediately followed by the Postscript. This matches the report's body digest, byte count, and line
count. The full report is 8,584 bytes and 103 lines; its full-file SHA-256 during review was
`0c0ed8b1e7d12d779c01798321c316c6a5b234215e696458354b2759516dbf62`.

## Independent acceptance checks

### TSV parsing and quoted paths

```text
$ awk -F'\t' 'NR==1{if(NF!=11) exit 1} NR>1 && NF!=11 {print "bad line", NR; exit 1}' \
    plans/c5-top-level-plan-inventory-s40.tsv
awk_rc=0

records including header: 3056
field_count_distribution: {11: 3056}
unique_decoded_paths: 3055
quote_errors: []
noncanonical_shlex_quotes: 0
control_char_paths: 0
```

Every `path_quoted` value POSIX-`shlex` decodes to exactly one path and equals canonical
`shlex.quote(path)`. Both space-containing review filenames round-trip exactly. Exact quoted Git
checks returned their paths with exit 0:

```text
$ git ls-files --error-unmatch -- 'plans/review-d13-lazy-imports-20261212 2.md'
plans/review-d13-lazy-imports-20261212 2.md
exit=0

$ git ls-files --error-unmatch -- 'plans/review-phase2-ci-fix-20261212 2.md'
plans/review-phase2-ci-fix-20261212 2.md
exit=0
```

### Non-self hashes and line counts

The reviewer recomputed SHA-256 and physical line counts for every non-self row against current
bytes:

```text
nonself_rows_checked:       3053
nonself_hash_mismatches:       0
nonself_line_mismatches:       0
```

### Tracking state and per-row Git evidence

An independent NUL-safe `git ls-files -z -- plans` returned exit 0. Comparing all direct children
against the TSV found:

```text
tracking_state_mismatches:   0
ls_files_exit_mismatches:    0
ls_files_output_mismatches:  0
```

All 3,038 tracked rows have exit 0 and exact path output. All 17 untracked rows have exit 1 and the
exact recorded flattened `git ls-files --error-unmatch` error text.

### Dispositions and destinations

```text
extra rows:                              2887
extra rows with a disallowed class:         0
blank fields anywhere in TSV:               0
extras without NOT_IN_FROZEN_MANIFEST:       0
non-extras with NOT_IN_FROZEN_MANIFEST:      0
archive destination collisions:              0
duplicate archive targets:                   0
extra KEEP_LIVE rows with keep proposal:    3/3
extra DEFER rows with owner condition:      7/7
```

All extras have a concrete class and nonempty proposed disposition. The report correctly preserves
the execution stop until a reviewed manifest revision absorbs or explicitly defers every extra.

### Frozen manifest reconciliation

Independent parsing of `plans/phase6-c5-prep-s23.md` §2 recovered exactly rows 1–160. Every source,
destination, scope, role, and drift flag reconciles:

```text
parsed_frozen_rows: 160
inventory_known_set_exact: True
frozen_mapping_or_flag_problems: []
tracking_drift_rows: [54, 67, 112, 127, 138, 157, 158, 159, 160]
sha_changed_rows: []
line_changed_rows: []
```

The nine tracking changes are correctly flagged, and no frozen row has content drift.

### Repository hygiene and stream scope

```text
$ git diff --check
(no output)
diff_check_rc=0

$ git status --short -- plans/c5-top-level-plan-inventory-s40.tsv plans/work-p6-c5-plan-inventory-s40.md
?? plans/c5-top-level-plan-inventory-s40.tsv
?? plans/work-p6-c5-plan-inventory-s40.md
```

Scoped status shows exactly the two expected developer outputs. R1/R2/R3 reviews and concurrent s40
artifacts belong to separate streams; shared-worktree evidence does not attribute them to this
inventory stream.

## Later concurrent drift — not a defect in this capture

After the 10:14:25 UTC capture boundary, `plans/work-p6-c5-validator-s40.md` appeared at 10:18:12 UTC.
The immediate pre-R3-output enumeration therefore returned:

```text
$ find plans -maxdepth 1 -type f | wc -l
3056
find_rc=0
current_not_in_tsv: ['plans/work-p6-c5-validator-s40.md']
tsv_not_current: []
```

This is subsequent concurrent work, not evidence against the submitted capture. It is a new extra to
absorb or defer at the next required refresh before C5 execution. Creation of this R3 review is also
subsequent review-stream drift and is not attributed to the developer.

## Acceptance matrix

| R3 requirement | Result |
|---|---|
| RESERVED count corrected | PASS — actual and printed value 2 |
| Role partition sums to actual rows | PASS — 3,055 = 3,055 |
| Disposition partition sums to actual rows | PASS — 3,055 = 3,055 |
| Enumeration/digest valid at capture boundary | PASS — later file postdates capture |
| stale-claims rationale accurate and supported | PASS |
| Exactly two flagged SELF rows | PASS |
| Final TSV SHA-256/bytes/lines | PASS |
| Final report-body `head -c N` digest/lines | PASS |
| Eleven-field parsing and canonical path quoting | PASS — awk exit 0 |
| All non-self hashes and line counts | PASS — 3,053/3,053 |
| All tracking states/exits/output | PASS — 3,055/3,055 |
| Extra dispositions and no archive collisions | PASS |
| Frozen 160-row reconciliation | PASS |
| `git diff --check` | PASS — exit 0 |
| Only two developer inventory outputs | PASS within shared-worktree evidence |
| C5 remains stopped pending manifest revision | PASS |

All R2 findings are independently verified closed. The Phase 6 C5 precondition-3 inventory submission
is **APPROVED**, subject to the normal future capture-refresh requirement when later concurrent files
are to be executed upon.

## Tooling note

The pre-task `memdio decode` of the developer's REV3 note failed with a CRC mismatch
(`0x63989384` versus `0x977f907a`, exit 1). The review therefore relied on direct artifact and
repository evidence; no memory content was used as proof. This tooling failure did not block any
required independent check.
