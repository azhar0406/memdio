# Independent re-review — P6 C6 source-side link remediation plan (s40, rev3)

**Verdict: APPROVED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifact:** `plans/work-p6-c6-remediation-plan-s40.md` rev3  
**Prior review:** `plans/review-p6-c6-remediation-plan-s40-r2.md`

Rev3 closes the sole R2 blocker. The exact no-exclusion block now distinguishes `rg` status 0
(match), status 1 (successful no-match), and every other status (search error). An independently
executed five-case matrix passes, including the formerly failing `rg` exit-2 case, which now prints
`EXCLUSION-SEARCH-ERROR (rg exit 2)` and exits 1.

The previously approved typo mappings, archive-relative destination, bounded G2/G3 removal scopes,
392-finding/62-file reconciliation, and explicit checker hash pins were independently rechecked and
remain sound. No scoped source, checker, test, or policy edit was found. This approval is for the
remediation plan; it does not execute remediation or assert that the future after-state strict gate
has already run clean.

This review was read-only in the repository except for this new R3 output file. All synthetic Git
repositories, extracted command blocks, and error stubs were under `/home/node/tmp/opencode/`.

## 1. Reviewed identity and scope

At 2026-12-20T12:36:45Z:

```text
8d3926092b558aa4040b34a9511b881e579e2532ac862507349dfe98642147b0  plans/work-p6-c6-remediation-plan-s40.md
e3b22bf831dc6803262d3f6f84f5f171403c22d55171c7832fc29af1f4423d77  plans/review-p6-c6-remediation-plan-s40-r2.md
c3f0dcd043088e10375107b4e2e32019df1802955cfcada622a0ee58493cf115  plans/c5-link-baseline-s40.json
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a  scripts/c3_link_gate.py
```

The rev3 plan hash differs from rev2 `46ac57e9…`; the approved baseline and R2 review are unchanged.
The R3 review output was absent before this review.

## 2. R2 residual defect — `rg` error status: CLOSED

Rev3 lines 112-117 now implement the required status split:

```sh
if rg -qi 'skip|exclude' "$D/excl.diff"; then
  echo EXCLUSION-MATCH-FOUND; exit 1
else
  rg_rc=$?
  if [ "$rg_rc" -ne 1 ]; then echo "EXCLUSION-SEARCH-ERROR (rg exit $rg_rc)"; exit 1; fi
fi
```

The `$?` capture is in the immediate `else` branch, so it records the `rg` status. Status 0 takes the
match/failure branch; status 1 alone proceeds to the empty-diff guard; status 2 and other unexpected
statuses fail closed. The existing diff-capture, stderr, and nonempty-diff guards remain present.

### Exact-block five-case reproduction

A Python harness extracted plan lines 109-119 verbatim into an external script (SHA-256
`a0690d5cc102e537443fc0608e15670545e34fb006bd2bd2388424ec60bbaad3`) and ran each case in a new
process. The isolated repository had `scripts/policy.py` and `.gitignore` committed at HEAD. State was
hard-reset between cases. The error case prepended an external `rg` stub that always exits 2.

```text
clean:              rc=0 output=NO-EXCLUSION-DIFF
staged_match:       rc=1 output=EXCLUSION-MATCH-FOUND
unstaged_match:     rc=1 output=EXCLUSION-MATCH-FOUND
nonempty_unmatched: rc=1 output=POLICY-DIFF-NONEMPTY-BUT-NO-MATCH — manual review required
rg_error_2:         rc=1 output=EXCLUSION-SEARCH-ERROR (rg exit 2)
FIVE_CASE_MATRIX_PASS True passed 5 of 5
```

Case setup was:

- **clean:** no staged or unstaged change;
- **staged match:** add `skip-cache/` to `.gitignore`, then `git add .gitignore`;
- **unstaged match:** append `exclude=1` to `scripts/policy.py` without staging;
- **nonempty unmatched:** change `scripts/policy.py` to `bump = 2` and stage it;
- **rg error:** clean repository, external `rg` test double exits 2.

This proves combined staged+unstaged coverage, forbidden-match rejection, nonempty-unmatched
rejection, and the corrected search-error branch. Running the same exact block against the current
repository also produced:

```text
CURRENT_REPO_BLOCK: rc=0 output=NO-EXCLUSION-DIFF
```

The R2 defect is therefore closed; the plan's §7.1 claimed matrix agrees with independent behavior.

## 3. Previously approved typo mappings: STILL PASS

The baseline JSON's embedded original capture was independently parsed again. The rev3 G1 table was
compared with every root row's finding count and ordered line list:

```text
R3_G1_TABLE 9 line_problems []
LIVE_LINE_320_TYPO True
LIVE_374_376_ALL_CAO True
ROOT_PROPOSED_RESOLVES True
ARCHIVE_PROPOSED_RESOLVES True
ARCHIVE_WRONG_SAME_DIR_EXISTS False
```

Thus:

- `plans/phase3-linux-targets.md:320` remains assigned the corrupt
  `phase3-wheel极matrix.md#L17` → same-directory `phase3-wheel-matrix.md` repair, preserving the
  fragment;
- lines 374, 375, and 376 remain the three `.cao-tasks` de-links;
- `plans/archive/work-p6-merge-map-check-j-s26.md:46` remains assigned
  `../phase3-wheel-matrix.md`, which resolves to existing `plans/phase3-wheel-matrix.md`;
- the rejected same-directory archive destination remains absent.

No R1/R2 typo correction regressed.

## 4. Previously approved bounded removals: STILL PASS

### G2-a1 narrow retirement

The three submitted tree prefixes expanded over the seven classic live-plan files still produce the
exact approved narrow set:

```text
G2_A1_EXACT_PATHS 21 unique 21 all_baseline True
G2_A1_ALL_EXIST True all_hash_match_live True
```

All 21 finding-owning copies remain present and byte-identical to their live originals. The plan still
limits its redundancy assertion to this proved set and requires approval for that actual scope.

### G2-a2 whole-tree alternative and nested mirror

Fresh NUL-safe filesystem/Git inventories reproduce the approved bounds:

```text
source-snapshot-s24/tree:       files=690  tracked=690  others_including_ignored=0
source-snapshot-final-s24/tree: files=1544 tracked=1541 others_including_ignored=3
nested source-snapshot-s24/tree: files=693 tracked=690  others_including_ignored=3
```

The parent final-tree inventory includes the nested mirror. Rev3 retains the gates that fold the
nested mirror into its parent's deletion set, forbid summing overlapping sets, and require complete
NUL-safe provenance/disposition review before whole-tree removal. The three ignored bytecode files
remain visible to `git ls-files --others -z` without `--exclude-standard`. G2-b remains the
no-deletion regeneration alternative.

### G3 generated roots

For each of `full`, `full2`, `full3`, and `full4`, fresh `find -print0` inventories returned:

```text
files=132
markdown=32
find_dirs_incl_root=227
immediate_fixture_dirs=225
SCRATCH_TRACKED_PATHS 0
```

Rev3 continues to distinguish eight finding-owning files per root from the complete generated root
contents, includes all generated contents in whole-root approval, and retains the test-owner and
no-test-rerun gates. No removal-scope correction regressed.

## 5. Baseline totals and per-row metadata: STILL PASS

Independent comparison of all 62 baseline rows against the embedded original finding identities
returned:

```text
R3_BASELINE_RECONCILE 392 62 metadata_problems []
G1 9 102 G2 21 258 G3 32 32
EXACT_PARTITION True
GROUP_TOTALS_102_258_32 True
```

The comparison checks each row's count, kind counts, and target counts. The path-based G1/G2/G3
partition is disjoint and complete: **102 + 258 + 32 = 392 findings** and **9 + 21 + 32 = 62 files**.
Rev3 does not alter those inventories or the requirement to re-baseline fresh at execution.

## 6. Explicit checker hash pins: STILL PASS

The plan's explicit pin command was rerun:

```sh
printf '%s  %s\n%s  %s\n' \
  889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6 scripts/check_relative_links.py \
  8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a scripts/c3_link_gate.py \
  | sha256sum --check --strict
```

Observed:

```text
scripts/check_relative_links.py: OK
scripts/c3_link_gate.py: OK
PINS_rc=0
```

A deliberate all-zero expected hash still fails closed:

```text
scripts/check_relative_links.py: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
BAD_PINS_rc=1
```

The checker bytes match the pinned values and the pin mechanism itself detects mismatch.

## 7. Planning-only footprint and source integrity: PASS

Before this R3 output was written:

```text
$ git status --short -- plans/work-p6-c6-remediation-plan-s40.md \
    plans/review-p6-c6-remediation-plan-s40-r3.md
?? plans/work-p6-c6-remediation-plan-s40.md
# R3 output absent

$ git diff --name-only HEAD -- <nine G1 files> <checker tests> <checker scripts> .gitignore
scoped_source_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0
```

Within scoped shared-worktree evidence, the developer's rev3 footprint remains the declared plan file
only. No source remediation, deletion, checker/test edit, exclusion, or FAIL→WARN downgrade was found.
This review adds only `plans/review-p6-c6-remediation-plan-s40-r3.md`; all test fixtures and stubs were
external to the repository.

## 8. Acceptance matrix

| R3 requirement | Result |
|---|---|
| `rg` status 0 treated as forbidden match | PASS — exit 1 |
| `rg` status 1 treated as successful no-match | PASS — clean empty diff exits 0 |
| `rg` status 2 treated as search error | PASS — diagnostic and exit 1 |
| Clean case | PASS — `NO-EXCLUSION-DIFF`, exit 0 |
| Staged match | PASS — `EXCLUSION-MATCH-FOUND`, exit 1 |
| Unstaged match | PASS — `EXCLUSION-MATCH-FOUND`, exit 1 |
| Nonempty unmatched diff | PASS — manual-review diagnostic, exit 1 |
| Typo line/target mappings | PASS |
| Bounded G2/G3 scopes and gates | PASS |
| Exact totals and per-row metadata, 392/62 | PASS |
| Explicit SHA-256 pins and mismatch behavior | PASS |
| Only plan changed by developer in scoped evidence | PASS |
| `git diff --check` | PASS — exit 0 |
| English verdict, evidence, commands/outputs/exit codes | PASS |

## Final decision

**APPROVED.** The sole R2 correction is closed and all previously approved items remain valid. No
further plan changes are required. Execution remains a separately authorized C6 activity: it must
observe the bounded removal/owner gates, re-baseline before writing, and finish with the unchanged
absolute strict gates genuinely exiting 0 with `FAIL=0 WARN=0`.
