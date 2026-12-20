# Independent review — Phase 6 C5 precondition 3 inventory (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifacts reviewed:**

- `plans/c5-top-level-plan-inventory-s40.tsv`
- `plans/work-p6-c5-plan-inventory-s40.md`
- governing requirements: `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §3 and §6

The TSV is structurally sound, its two space-containing paths round-trip safely, all 3,048 stored
tracking states match current Git state, all 160 frozen rows reconcile, and every non-self row's
hash and line count matches current bytes. However, the inventory no longer equals the current
top-level set, both self-referential output rows contain stale hashes and line counts, and 123
extras have only a request for future classification rather than a concrete reviewed/proposed
keep/archive/defer disposition. These are required corrections, not merely an execution-time
warning.

This review was read-only except for this output file. No plan, validator, test, script, TSV, or
inventory work report was edited.

## Required changes

### 1. Refresh the inventory to exact equality with the current top-level file set

Before this review output was created, independent enumeration returned **3,049** regular files,
while the TSV contains **3,048** data rows:

```text
$ find plans -maxdepth 1 -type f | wc -l
3049
find_pipeline_rc=0

TSV data rows: 3048
current_top_level_files: 3049
current_not_in_tsv: ['plans/work-p6-c5-preconditions-s40.md']
tsv_not_current: []
```

The missing row is a separate s40 preconditions report. Its mtime is **09:42:03**, after the
inventory report's stated final capture at **09:38:48**, which explains the drift rather than
proving that the initial 3,048-row capture was wrong. Nevertheless, the requested independent
row-count/current-set equality does not pass now, and audit §3.3 requires a refreshed exact
partition immediately before proposed execution.

**Required:** regenerate against a freshly captured complete enumeration, include every then-current
extra with its own row and disposition, and record reproducible enumeration evidence/time. Recheck
immediately before acceptance; do not describe the current 3,048-row artifact as a complete current
inventory while this path is absent.

### 2. Correct or explicitly attest the self-referential rows without stale values

Full recomputation over every existing TSV row found exactly two SHA-256 mismatches and exactly two
line-count mismatches: the two reserved output rows themselves.

| Path | Stored SHA-256 | Actual final SHA-256 | Stored lines | Actual lines |
|---|---|---|---:|---:|
| `plans/c5-top-level-plan-inventory-s40.tsv` | `e0ae9c3b8d1a19f495261e10592239f4e1c29a7f950070c39a9e5f2040ec61f0` | `9266957b1028facdcc175efd0477991e05c0ed41c19cb680e3d9f395238259eb` | 3047 | 3049 |
| `plans/work-p6-c5-plan-inventory-s40.md` | `c90c0fd5585a9a649952807c890a902e89e7e03c979c5c7b471508a3e8afed85` | `e585b32b2c80538dda2b890c7ecb7134e994d5917ae44b90331db27b1bc7466d` | 75 | 84 |

The TSV actually has 3,049 physical lines including its header. The report's own TSV row still
describes a 75-line pre-postscript version, while the supplied report has 84 lines. Neither artifact
documents a self-reference/bootstrap exception, so these fields read as current hashes/line counts
but are not.

**Required:** use a documented, deterministic self-reference convention that never presents stale
pre-final values as final hashes; make final line counts accurate; and provide independently
verifiable final-artifact digest evidence. A self hash cannot be embedded naively in the bytes it
hashes, so use an explicit sentinel/external attestation or another reproducible final-evidence
scheme rather than leaving these misleading values.

### 3. Give the 123 classification-only extras a supported disposition

All 2,880 `EXTRA_UNCLASSIFIED` rows have nonempty `expected_disposition` text, but the text divides
into:

```text
propose archive to plans/archive/ in a future manifest revision (review/work/analysis pattern): 2757
propose explicit classification (non-Markdown or unmatched name):                              123
```

The latter **123 rows (119 Markdown and four non-Markdown)** do not propose or record a keep,
archive, defer, or other disposition; they merely request classification later. Examples include
`plans/phase-plan-r5.md`, `plans/phase5-exit-criteria.md`, and numerous current-looking analysis or
verification records. A filename-based `EXTRA_UNCLASSIFIED` label plus “propose explicit
classification” is not the reviewed disposition of every extra required by audit §6.3.

**Required:** record a supported disposition class and concrete proposed disposition for each of
these 123 paths, with any needed owner/manifest review. Keep C5 execution stopped until the required
manifest revision/approval absorbs or explicitly defers every extra. This review does not authorize
moving or editing those files.

## Validation that passed

### TSV parsing and field counts

Independent Python `csv.reader(..., delimiter='\t')` parsing found 3,049 physical records including
the header and ten fields in every record. The report's exact `awk` check also passed:

```text
$ awk -F'\t' 'NR==1{if(NF!=10) exit 1} NR>1 && NF!=10 {print "bad line", NR; exit 1}' \
    plans/c5-top-level-plan-inventory-s40.tsv
awk_field_count_exit=0

header_fields: 10
field_count_distribution: {10: 3049}
data_rows: 3048
all_fields_nonempty_or_dash: True
```

The header names the expected ten fields: quoted path, SHA-256, lines, tracked state, exact
`ls-files` exit/output, known row, role, disposition, and flags.

### Path quoting and NUL/control safety

Every `path_quoted` field was decoded with POSIX `shlex.split`; every result contained exactly one
path. There were no decode/arity errors, duplicate decoded paths, tabs, newlines, carriage returns,
or NUL characters in paths. Every field also exactly equaled canonical `shlex.quote(decoded_path)`.

```text
rows: 3048
unique_decoded_paths: 3048
duplicate_rows: 0
decode_or_arity_errors: 0
control_char_path_rows: 0
noncanonical_shlex_quote_rows: 0
```

The two required space-containing names round-tripped exactly and are single-quote protected:

```text
'plans/review-d13-lazy-imports-20261212 2.md'
'plans/review-phase2-ci-fix-20261212 2.md'
space_roundtrip_for_each: True
```

### Tracking state and quoted `git ls-files` evidence

An independent NUL-delimited `git ls-files -z -- plans` enumeration exited 0. Comparing its direct
children against all rows found:

```text
tracking_state_mismatches: 0
ls_files_exit_mismatches: 0
tracked_ls_files_output_mismatches: 0
untracked_ls_files_output_exact_mismatches: []
```

Thus all **3,038 TRACKED** rows have exit 0 and exact path output, and all **10 UNTRACKED** rows have
exit 1 with the recorded flattened Git error text. Exact quoted-path spot checks included both
spaced names, tracked/untracked extras, and both reserved outputs. Representative results:

```text
$ git ls-files --error-unmatch -- 'plans/review-d13-lazy-imports-20261212 2.md'
plans/review-d13-lazy-imports-20261212 2.md
exit=0

$ git ls-files --error-unmatch -- 'plans/review-phase2-ci-fix-20261212 2.md'
plans/review-phase2-ci-fix-20261212 2.md
exit=0

$ git ls-files --error-unmatch -- 'plans/s33-worker-test.txt'
error: pathspec 'plans/s33-worker-test.txt' did not match any file(s) known to git
Did you forget to 'git add'?
exit=1
```

The same untracked exit/output behavior was confirmed for `plans/work-p5-c15-rerun-s27.txt` and both
reserved s40 outputs.

### Hashes and line counts

The reviewer recomputed SHA-256 and physical line counts for all 3,048 existing inventory paths, not
just the sample. Results:

```text
hash_mismatches: 2
  plans/c5-top-level-plan-inventory-s40.tsv
  plans/work-p6-c5-plan-inventory-s40.md
line_count_mismatches: 2
  (TSV: stored 3047, actual 3049)
  (report: stored 75, actual 84)
```

Accordingly, **3,046 of 3,048 rows match both current SHA-256 and line count**; the only exceptions
are required change 2. Spot checks including extras passed:

| Path | Role | Tracking/exit | SHA-256 | Lines |
|---|---|---|---|---:|
| `plans/review-d13-lazy-imports-20261212 2.md` | MOVE_SRC | TRACKED / 0 | match | 533 = 533 |
| `plans/review-phase2-ci-fix-20261212 2.md` | MOVE_SRC | TRACKED / 0 | match | 257 = 257 |
| `plans/README.md` | LIVE_PROTECTED | TRACKED / 0 | match | 73 = 73 |
| `plans/c3-external-hold-list-s35.md` | EXTRA_UNCLASSIFIED | TRACKED / 0 | match | 159 = 159 |
| `plans/s33-worker-test.txt` | EXTRA_UNCLASSIFIED | UNTRACKED / 1 | match | 1 = 1 |
| `plans/work-p5-c15-rerun-s27.txt` | EXTRA_UNCLASSIFIED | UNTRACKED / 1 | match | 55 = 55 |

### Frozen manifest and partition mechanics

Independent parsing of `plans/phase6-c5-prep-s23.md` §2 recovered exactly frozen rows 1–160. Every
TSV `known_row` mapping, source, destination, scope class, role, stored frozen comparison, and drift
flag reconciled:

```text
parsed_frozen_rows: 160
inventory_known_row_set_exact: True
frozen_mapping_or_flag_problems: [] count=0
tracking_drift_rows: [54, 67, 112, 127, 138, 157, 158, 159, 160]
sha_changed_rows: []
line_changed_rows: []
approved_move_destination_collisions: []
```

This independently confirms the report's nine tracking-state changes and its correction of rows
54/67 from frozen `no` to current TRACKED. It also confirms no content drift for the 160 frozen rows
and no current approved-move destination collision.

The recorded role counts match the work report:

```text
MOVE_SRC: 160
RESERVED: 2
LIVE_PROTECTED: 6
EXTRA_UNCLASSIFIED: 2880
TRACKED: 3038
UNTRACKED: 10
```

Each path has exactly one role, so the stored role partition is pairwise disjoint. Its union contains
all 3,048 stored paths but not the later current file identified in required change 1.

### Extra proposal checks

No extra has blank disposition text, all 2,880 have `NOT_IN_FROZEN_MANIFEST`, and no non-extra row
has that flag. None of the 2,757 proposed `plans/archive/<leaf>` destinations currently exists or is
a symlink:

```text
extra_disposition_blank: 0
all_extra_flags_not_in_frozen: True
non_extra_with_not_in_frozen_flag: 0
extra_archive_proposal_existing_destination_collisions: 0
```

These mechanics pass. Required change 3 is specifically that 123 rows do not yet contain a concrete
proposed/reviewed disposition, not that the TSV has blank fields or known archive-target collisions.
The report correctly treats all extras as a C5 execution stop, not as authorization to move them.

## Output-scope and repository hygiene

The exact inventory-output status contains only the two expected untracked additions:

```text
$ git status --short -- plans/c5-top-level-plan-inventory-s40.tsv plans/work-p6-c5-plan-inventory-s40.md
?? plans/c5-top-level-plan-inventory-s40.tsv
?? plans/work-p6-c5-plan-inventory-s40.md

$ git diff --check
(no output)
git_diff_check_rc=0
```

There is no third inventory-named output. `plans/work-p6-c5-preconditions-s40.md` is a separate
preconditions artifact, not a third inventory output, and postdates the inventory final capture.
Within the available shared-worktree evidence, this confirms the two-file inventory stream footprint;
untracked-file status alone is not used to attribute unrelated streams' other changes.

Final reviewed-artifact identities before writing this review were:

```text
plans/c5-top-level-plan-inventory-s40.tsv
  bytes=900008 lines=3049
  sha256=9266957b1028facdcc175efd0477991e05c0ed41c19cb680e3d9f395238259eb
plans/work-p6-c5-plan-inventory-s40.md
  bytes=5522 lines=84
  sha256=e585b32b2c80538dda2b890c7ecb7134e994d5917ae44b90331db27b1bc7466d
```

## Acceptance matrix

| Requirement | Result |
|---|---|
| Ten-column TSV parses cleanly | PASS |
| 3,048 stored data rows equal current `find` count | **FAIL: current count 3,049; one later file absent** |
| Unique complete stored path set / disjoint roles | PASS for stored set; current-set refresh required |
| Per-row tracking state, quoted `ls-files` exit/output | PASS for all 3,048 stored rows |
| SHA-256 and line counts | **FAIL for two self rows; other 3,046 pass** |
| Quoted/NUL-safe representation and spaced-name round-trip | PASS |
| Frozen 160-row mapping/drift reconciliation | PASS |
| Every extra has disposition text | PASS structurally |
| Every extra has concrete reviewed/proposed disposition | **FAIL for 123 classification-only rows** |
| No proposed archive destination collision | PASS |
| Only two inventory outputs added by this stream | PASS within shared-worktree evidence |
| C5 extras remain an explicit execution stop | PASS |

The three required changes above must be closed and independently rerun before precondition 3 can be
approved. This is not C5 execution authorization or acceptance.
