# Independent re-review — P6 C6 source-side link remediation plan (s40, rev2)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifact:** `plans/work-p6-c6-remediation-plan-s40.md` rev2  
**Prior findings:** `plans/review-p6-c6-remediation-plan-s40.md`

Rev2 closes the two typo repairs and the bounded-removal requirements. It also adds explicit,
working SHA-256 pin checks and correctly rejects staged/unstaged exclusion matches and any nonempty
policy diff without a match. The baseline still reconciles exactly to 392 findings across 62 files.

One small but substantive defect remains in correction 4: the no-exclusion block treats an `rg`
internal error (exit 2) on an empty diff as a successful no-match result. It prints
`NO-EXCLUSION-DIFF` and exits 0, contrary to its own “any command error yields nonzero” contract.
That error branch must be fixed before approval. No other R1 item remains open.

This review was read-only in the repository except for this new R2 output file. Synthetic Git and
error-path probes ran only under `/home/node/tmp/opencode/`.

## 1. Reviewed identity and unchanged baseline

At 2026-12-20T12:20:50Z:

```text
46ac57e98ab824df1b7468ee5299167ad48352bcef1e68d88d2e8c6cc4589a2b  plans/work-p6-c6-remediation-plan-s40.md
a2f7c17d350617630a6ad4d515d36c71b77574be1c5b723e355f1319132e7e49  plans/review-p6-c6-remediation-plan-s40.md
c3f0dcd043088e10375107b4e2e32019df1802955cfcada622a0ee58493cf115  plans/c5-link-baseline-s40.json
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a  scripts/c3_link_gate.py
```

The plan changed from R1 hash `fb28338c…` to rev2 `46ac57e9…`; the approved baseline and R1 review are
unchanged. Rev2 line 22 now correctly labels 392/395 as dated snapshots and requires a fresh execution
capture rather than treating historical 65-path drift as fixed.

An independent R2 parse again recovered every original finding and compared all 62 rows against the
baseline count/kind/target metadata:

```text
R2_BASELINE_RECONCILE 392 62 metadata_problems []
R2_G1_TABLE 9 line_problems []
```

Group arithmetic remains correct: G1 102/9 + G2 258/21 + G3 32/32 = **392/62**. The G1 table still has
exact path, count, and ordered-line coverage.

## 2. R1 item 1 — live typo line and target classes: CLOSED

Rev2 line 35 now assigns:

- line **320**: `phase3-wheel极matrix.md#L17` → same-directory `phase3-wheel-matrix.md`, preserving the
  `#L17` anchor;
- lines **374/375/376**: the three `.cao-tasks` de-links.

Independent source/target probes returned:

```text
LIVE_LINE_320_TYPO True
LIVE_374_376_ALL_CAO True
ROOT_PROPOSED_RESOLVES True
```

Direct source reads confirm that line 320 contains the corrupt target while 374–376 contain the three
transient artifact links. This is also consistent with the execution plan's explicit line-320 ownership.
The R1 wrong-line defect is closed.

## 3. R1 item 2 — archived relative resolution: CLOSED

Rev2 line 38 now specifies `../phase3-wheel-matrix.md` for
`plans/archive/work-p6-merge-map-check-j-s26.md:46`.

```text
ARCHIVE_PROPOSED_RESOLVES True
ARCHIVE_WRONG_SAME_DIR_EXISTS False
```

The proposed parent-relative destination resolves to existing `plans/phase3-wheel-matrix.md`; the former
same-directory replacement would resolve to absent `plans/archive/phase3-wheel-matrix.md`. The general
instruction to change only the corrupt character run preserves the existing fragment. This defect is
closed.

## 4. R1 item 3 — bounded removal scopes and gates: CLOSED

### G2-a1 exact narrow set

The three tree prefixes expanded over the seven classic live-plan files produce exactly 21 unique paths,
all present in the baseline and all tracked:

```text
G2_A1_EXACT_PATHS 21 unique 21 all_baseline True
G2_A1_ALL_EXIST True all_hash_match_live True
G2_A1_TRACKED 21 of 21
```

Thus the review-preferred narrow retirement is deterministically bounded and byte-verified. Rev2 now
limits the no-information-loss statement to those 21 files, withdraws whole-tree redundancy as unproven,
and requires approval for the actual 21-path scope and resulting frozen-tree “hole” semantics.

### G2-a2 whole-tree alternative and nested mirror

Independent inventories reproduce the rev2 counts:

```text
source-snapshot-s24/tree:                 files=690  tracked=690
source-snapshot-final-s24/tree:           files=1544 tracked=1541 (includes nested mirror)
nested source-snapshot-s24/tree:          files=693  tracked=690
```

The three nontracked nested files are ignored bytecode files. They are visible to whole-tree `find`
inventory and to `git ls-files --others -z` without `--exclude-standard`:

```text
profiling/__pycache__/__init__.cpython-311.pyc
profiling/__pycache__/profile_memdio.cpython-311.pyc
profiling/__pycache__/test_profile_memdio.cpython-311-pytest-9.2.0.pyc
```

Ordinary `--exclude-standard` enumeration reports zero, so including them explicitly in the rev2 gate is
correct. Rev2 treats the nested mirror as part of its parent's deletion set, forbids summing overlapping
sets, and requires a complete NUL-safe inventory plus provenance/disposition review of every other path
before whole-tree removal. G2-b remains a no-deletion alternative. The R1 removal-safety defect is closed.

### G3 whole-root contents

Independent `find -print0` inventories for each of `full`, `full2`, `full3`, and `full4` returned:

```text
files=132
markdown_files=32
immediate_fixture_directories=225
find_type_d_entries_including_root=227
git_tracked_paths_under_.pytest-tmp=0
```

The 227 directory-entry count is the plan's stated `find -type d` measure; it is distinct from the 225
immediate fixture-directory count and is accurately reported. Rev2 now clearly says eight means
**finding-owning** files per root, includes every generated root file in whole-root removal approval,
retains the test-owner gate, and offers an enumerated narrower alternative. The G3 scope ambiguity is
closed.

## 5. R1 item 4 — verification commands: PARTIALLY CLOSED; ONE FIX REQUIRED

### Explicit checker hash pins: CLOSED

The submitted `printf ... | sha256sum --check --strict` pins were run against current checker bytes:

```text
scripts/check_relative_links.py: OK
scripts/c3_link_gate.py: OK
PINS_rc=0
```

A deliberate all-zero hash probe failed as required:

```text
scripts/check_relative_links.py: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
BAD_PINS_rc=1
```

This closes the R1 request for explicit hash-pin evaluation.

### Normal no-exclusion cases: CLOSED

The exact rev2 block was exercised in an isolated external Git repository with `scripts/policy.py` and
`.gitignore` committed. Observed results:

```text
clean                              -> NO-EXCLUSION-DIFF                         exit 0
staged ".skip-cache" change       -> EXCLUSION-MATCH-FOUND                     exit 1
unstaged "exclude" change         -> EXCLUSION-MATCH-FOUND                     exit 1
staged nonempty nonmatching diff  -> POLICY-DIFF-NONEMPTY-BUT-NO-MATCH         exit 1
```

These cases confirm that `git diff HEAD -- scripts/ .gitignore` covers staged and unstaged changes and
that match/nonempty-diff handling is fail-closed.

### Remaining failure: `rg` exit 2 is accepted as success

The relevant rev2 logic is:

```sh
if rg -qi 'skip|exclude' "$D/excl.diff"; then
  echo EXCLUSION-MATCH-FOUND
  exit 1
fi
test ! -s "$D/excl.diff" || { echo "manual review required"; exit 1; }
echo "NO-EXCLUSION-DIFF"
exit 0
```

An `if` condition treats every nonzero status alike. `rg` status 1 means no match, but status 2 means an
internal/search error. With an external test double that forces `rg` to exit 2 while the diff is empty,
the exact block produced:

```text
rg_internal_error_empty_diff -> NO-EXCLUSION-DIFF   exit 0
```

This violates plan lines 106-108 and the R1 requirement that any command error be nonzero. It is the only
remaining R2 blocker.

**Required change:** distinguish `rg` status 1 from all other nonzero statuses and fail on status 2 or
any unexpected result. For example, retain the match branch, then capture `$?` in its `else` branch and
permit continuation only when it is exactly 1; otherwise print `EXCLUSION-SEARCH-ERROR` and exit
nonzero. Keep the existing diff-capture/stderr and nonempty-diff guards. Re-run the clean, staged-match,
unstaged-match, nonempty-unmatched, and `rg`-error matrix after the correction.

## 6. Planning scope and source integrity: PASS

Scoped status before writing this R2 review:

```text
$ git status --short -- plans/work-p6-c6-remediation-plan-s40.md \
    plans/review-p6-c6-remediation-plan-s40-r2.md
?? plans/work-p6-c6-remediation-plan-s40.md
# R2 review absent before this output was written
```

Tracked remediation-source/test/checker diff:

```text
$ git diff --name-only -- <nine G1 files> <checker tests> <checker scripts> .gitignore
scoped_source_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

The rev2 developer footprint is the declared plan file only within scoped shared-worktree evidence. No
source remediation, deletion, checker change, exclusion, or downgrade was found. This review adds only
`plans/review-p6-c6-remediation-plan-s40-r2.md`; all synthetic repositories and command-error doubles were
external.

## 7. Acceptance matrix

| R2 requirement | Result |
|---|---|
| Live typo at 320; 374/375/376 de-links | PASS |
| Root typo target resolves and anchor handling retained | PASS |
| Archived `../phase3-wheel-matrix.md` resolves | PASS |
| Exact 21-path narrow retirement, all byte-identical/tracked | PASS |
| Whole-tree alternative inventory/provenance and nested-overlap gates | PASS |
| Three ignored nested bytecode files included in whole-tree disposition | PASS |
| G3 all generated contents bounded; 0 tracked; test-owner gate | PASS |
| Combined staged+unstaged exclusion detection | PASS |
| Nonempty unmatched policy diff fails | PASS |
| Explicit SHA-256 pins and mismatch failure | PASS |
| Any search/command error fails closed | **FAIL — `rg` exit 2 on empty diff returns success** |
| Baseline totals 392/62 and exact per-row metadata | PASS |
| Only plan changed by developer; no source edits | PASS |
| English evidence, commands/outputs/exit codes | PASS |
| `git diff --check` | PASS — exit 0 |

## Final decision

**CHANGES_REQUESTED — one remaining correction.** Fix the `rg` error-status branch described in section
5. The other three R1 findings and the normal/hash portions of item 4 are closed; no further baseline,
removal-scope, ownership, or source-integrity changes are required. Execution remains unauthorized until
the corrected plan is reviewed and the fresh absolute strict gate genuinely exits 0 with
`FAIL=0 WARN=0`.
