# Independent review — P6 C6 source-side link remediation plan (s40)

**Verdict: CHANGES_REQUESTED**  
**Date:** 2026-12-20  
**Developer reviewed:** `3d3fc688`  
**Artifact:** `plans/work-p6-c6-remediation-plan-s40.md`

The plan correctly preserves the approved 392-finding/62-file baseline, maps every baseline row to a
C6-owned source-side action class, follows route A and the C5→C6/C6-before-C5-acceptance decision, keeps
both checkers unchanged, and supplies meaningful owner/removal/stop gates. Independent reconciliation
found no missing or extra baseline path and no count/kind/target mismatch.

Execution must nevertheless be held for four corrections:

1. the root typo is assigned to the wrong line;
2. the archived typo replacement resolves to a nonexistent same-directory target;
3. G2's whole-tree removal scope is materially misstated and is not justified by link-copy identity alone;
4. the no-exclusion verification pipeline succeeds even on a forbidden match and misses staged changes.

These are execution-blocking correctness/safety issues, not a rejection of route A or the approved
baseline. This review was read-only except for this output file.

## 1. Reviewed identity and governance

Hashes at 2026-12-20T12:03:03Z:

```text
fb28338c57e359fe906b6219f2551307e8602ca41c250297eac8cba90aaedb2d  plans/work-p6-c6-remediation-plan-s40.md
93a875642cbd28cd8c02cd52b7e54440d0a9b994388c8ce63a13e2aaa0a752a9  plans/work-p6-c5-link-baseline-s40.md
c3f0dcd043088e10375107b4e2e32019df1802955cfcada622a0ee58493cf115  plans/c5-link-baseline-s40.json
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a  scripts/c3_link_gate.py
```

The baseline R2 review is explicitly **APPROVED**. Its 392 original identities remain the plan of record;
subsequent drift must not replace them retroactively.

Governance agrees with the plan:

- `decisions.md:389-397`, `v1797758855`: **A**, source-side retirement/repairs under approved ownership,
  checker policy unchanged, absolute strict gate required.
- `decisions.md:399-407`, `v1797759190`: **A**, C5 drafts first, separate C6 remediation follows and must
  complete before C5 acceptance.
- `plans/phase6-execution-plan.md:179-185`: C6 owns source repairs, explicitly identifies the live typo at
  `plans/phase3-linux-targets.md:320`, and prohibits checker edits/broad exclusions.
- Audit fix2 §4.2 requires no-write/no-move stops on drift, ambiguity, or any nonzero strict result.

The plan's C6 ownership and sequencing statements are therefore consistent with their sources.

## 2. Complete 392-finding / 62-file reconciliation: PASS

An independent parser recovered the 392 findings from the baseline JSON's embedded original capture and
compared every one of the 62 `remediation_inventory.by_source_path` rows with its count, kind counts, and
target counts. Results:

```text
BASELINE 62 rows 392 findings unique_paths 62
EMBEDDED_IDENTITIES 392 62
ALL_62_ROW_COUNT_KIND_TARGET_MATCH True problems []
OWNER_C6_ALL True
NONEMPTY_candidate_source_action True

G1  9 paths 102 findings  metadata_sums_ok True
G2 21 paths 258 findings  metadata_sums_ok True
G3 32 paths  32 findings  metadata_sums_ok True
```

### G1 — root plans: exact baseline inventory; two action-mapping defects below

The nine table rows match the baseline exactly by path, finding count, and complete ordered line list:

```text
G1_TABLE 9 paths exact_path_set True count_line_problems []
G1_TARGETS 100 .cao-tasks findings + 2 typo findings = 102
TYPO_BASELINE plans/phase3-linux-targets.md [(320,'link','phase3-wheel极matrix.md')]
TYPO_BASELINE plans/archive/work-p6-merge-map-check-j-s26.md [(46,'link','phase3-wheel极matrix.md')]
```

The 100 transient-artifact targets are all covered by de-link-in-place; the two typo targets require exact
line/relative-target repairs. Section 3 below identifies where the plan's proposed assignments fail.

### G2 — snapshots: exact finding and byte identity; removal scope is a separate failure

Expanding the seven classic live-plan files over the three submitted tree prefixes reproduces exactly the
21 baseline paths, 86 findings per tree, and no missing/extra path:

```text
G2_EXPANSION 21 expected 21 actual missing 0 extra 0
G2_LIVE_SNAPSHOT_BYTE_IDENTITY 21 of 21 problems []
G2_METADATA_MATCH_LIVE True problems []
```

Thus every snapshot finding has the same count/kind/target metadata as its live counterpart and all 21
finding-owning files are byte-identical. This supports repairing live originals and choosing either an
explicitly approved retirement or G2-b regeneration. It does **not** establish that every other file in
those trees is redundant; section 5 addresses that distinction.

### G3 — scratch: exact expansion and metadata

Expanding four roots over the eight named finding-owning fixture suffixes reproduces exactly 32 paths:

```text
G3_EXPANSION 32 expected 32 actual missing 0 extra 0
G3_LEAF_GROUPS 8 metadata_problems []
G3_UNIQUE_TARGETS [also-broken.md, docs/history/legacy-plans/future.md,
                   images/missing.png, missing.md, nope.md]
```

Every leaf has identical count/kind/target metadata across `full`, `full2`, `full3`, and `full4`.
Retirement of the untracked generated roots or a test-owner-approved cleanup is source-side, not a checker
policy exception. The plan correctly warns that rerunning tests can recreate the findings.

### Action/owner census

```text
32  scratch-root retirement (source-side removal)
21  snapshot-tree retirement (source-side removal)
 7  live plans/ link retirement/repair
 1  live plans/ typo repair
 1  live plans/ link retirement/repair + typo repair
62  total; all owned by C6 verification/remediation stream
```

G2 owner/user approval and G3 test-owner approval for the durable test alternative are consistent with C6
ownership; they are gates, not transfers of the baseline rows to another stream.

## 3. Required correction 1 — assign the live typo to line 320, not 376

Plan line 35 says the `phase3-linux-targets.md` typo is at line 376. The live source shows:

```text
320: ([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17))
374: .cao-tasks/.../e4-execution-result.md
375: .cao-tasks/.../e4-a37-leg-result.md
376: .cao-tasks/.../postfix-linux-wheel-artifact/
```

The baseline identity and execution plan both independently agree on **line 320**. The table's overall
count/line list happens to include all four findings, but its target/action assignment is wrong. An
executor following it could de-link the typo and attempt a typo repair on the artifact link, leaving the
actual broken target in place.

**Required change:** in the G1 row, classify lines **374, 375, and 376** as the three `.cao-tasks`
de-links and line **320** as `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`. Preserve the correct
same-directory target for this root-level source.

## 4. Required correction 2 — repair the archived relative destination

Plan line 38 proposes changing the archived typo at
`plans/archive/work-p6-merge-map-check-j-s26.md:46` to `phase3-wheel-matrix.md`. Relative to that source,
the proposal resolves to absent `plans/archive/phase3-wheel-matrix.md`.

Independent path probes:

```text
source=plans/archive/work-p6-merge-map-check-j-s26.md
PROPOSED_TARGET_EXISTS .../plans/archive/phase3-wheel-matrix.md = False
REQUIRED_PARENT_TARGET_EXISTS .../plans/phase3-wheel-matrix.md = True
```

**Required change:** specify `phase3-wheel极matrix.md` → **`../phase3-wheel-matrix.md`** for the archived
source, or choose another explicitly owner-approved source-side resolution that actually resolves under
the unchanged checker. Do not copy the root-level replacement string into the archived file.

## 5. Required correction 3 — bound and justify the removal scopes

### G2-a is not a 21-file tree retirement

Plan lines 58-60 say “retire all three trees (3 × 7 files)” and conclude that retiring the trees loses no
unique information. Independent filesystem and Git inventory found:

| Submitted tree root | Filesystem files | Tracked files reported by `git ls-files` |
|---|---:|---:|
| `source-snapshot-s24/tree` | 690 | 690 |
| `source-snapshot-final-s24/tree` | 1,544, including the nested mirror | 1,541 |
| nested `.../source-snapshot-s24/tree` | 693 | 690 |

The second and third rows overlap; they must not be summed as independent deletion sets. Each tree also
contains hundreds of non-plan files and Markdown files beyond the seven finding-owning copies. Only the
21 affected copies were proven byte-identical. The baseline §6.1 explicitly limits its identity statement
to “these 7 files”; it does not attest that all other snapshot content is redundant.

Owner/user approval is a necessary gate but does not repair an inaccurate scope. As written, an executor
could delete substantial tracked evidence under the mistaken belief that only 21 duplicated files are
involved.

**Required change:** either narrow G2-a to an exact approved list of the 21 finding-owning files, or keep
whole-tree retirement only with a complete NUL-safe inventory and provenance/disposition review of every
other affected path. Explicitly handle the nested mirror as part of its parent deletion set, verify any
claimed duplicates byte-for-byte, and obtain owner/user approval for the actual scope. Otherwise select
G2-b regeneration and leave the trees present. Replace “loses no unique information” with the narrower,
proved statement unless whole-tree redundancy is independently established.

### G3 wording must distinguish findings from root contents

The eight-per-root finding expansion is correct, but each `.pytest-tmp/full*` root currently contains 132
files, including 32 Markdown files, across 225 fixture directories. Whole-root removal therefore deletes
more than the eight broken-link files.

**Required change:** state that eight is the number of **finding-owning** files per root. If G3-a remains
whole-root removal, explicitly include all generated root contents in the removal gate and confirm they
are untracked/regenerable; alternatively enumerate only the intended generated roots/files for removal.
The existing test-owner gate and no-test-rerun-before-final-gate stop should remain.

## 6. Required correction 4 — make no-exclusion verification fail closed

Plan line 104 is:

```sh
git diff -- scripts/ .gitignore | rg -i "skip|exclude" || echo "NO-EXCLUSION-DIFF"
```

Observed behavior:

```text
# Current no-match case
NO-EXCLUSION-DIFF
submitted_pipeline_rc=0

# Same pipeline logic with a forbidden matching line
SKIP_DIRS += (".cao-tasks",)
forbidden_match_pipeline_rc=0
```

The pipeline therefore exits 0 in both cases and cannot serve as a fail-closed gate. Plain `git diff` also
omits staged changes, so a staged exclusion can be invisible.

**Required change:** inspect the combined staged+unstaged diff, for example with `git diff HEAD --
scripts/ .gitignore`, and make any exclusion-related match or command error produce a nonzero result;
produce `NO-EXCLUSION-DIFF`/exit 0 only after a successful empty search. Apply the check to all relevant
policy/config files, not only changes that happen to be unstaged.

The other verification anchors are sound and must remain:

- strict primary gate exit 0 with `FAIL=0 WARN=0`;
- JSON assertion `fail == 0`, `warn == 0`, and empty `broken`;
- secondary `c3_link_gate.py --mode strict` exit 0 (its parser accepts the submitted arguments);
- empty after-state broken triples, which is stronger than a count-delta check;
- exact checker hash pins and empty `HEAD` script diff;
- no final test run that recreates scratch findings.

For automation, the expected hash pins should be evaluated explicitly rather than treated as optional
visual annotations; current bytes match the required values.

## 7. Current drift and stop behavior: PASS with dated counts

A fresh diagnostic does not belong to the frozen 392 baseline and is not represented as a clean gate:

```text
$ python3 scripts/check_relative_links.py --root . --strict --json <external-json>
utc=2026-12-20T12:05:41Z
exit_code=2  stderr_lines=0
Scanned 7753 Markdown files, 1003 relative link(s).
OK=601  WARN=0  FAIL=402
broken=402  distinct_broken_paths=70
```

Identity comparison against the approved baseline found:

```text
baseline=392  current=402  added=10  removed=0
added_paths=8  all_added_are_validator_fixture_paths=True
baseline_source_paths_still_present=62 of 62
```

The plan's recorded 395/65 drift is therefore a historical capture, not the current inventory. Its
execution-time re-baseline/no-write stop is essential and correctly handles this drift: use a fresh full
inventory rather than treating “65 paths” as a fixed execution bound. The separate validator owner must
resolve its intentional fixtures without exclusions/downgrades before the absolute gate can pass.

## 8. Planning-stream integrity and acceptance matrix

Current checker identity and source scope:

```text
$ sha256sum scripts/check_relative_links.py scripts/c3_link_gate.py
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a  scripts/c3_link_gate.py

$ git diff --exit-code HEAD -- scripts/check_relative_links.py scripts/c3_link_gate.py
checker_diff_rc=0

$ git diff --name-only -- <nine G1 files> <checker tests> <checker scripts> .gitignore
scoped_source_diff_rc=0
(empty output)

$ git diff --check
diff_check_rc=0

$ git status --short -- plans/work-p6-c6-remediation-plan-s40.md \
    plans/review-p6-c6-remediation-plan-s40.md
?? plans/work-p6-c6-remediation-plan-s40.md
# This review is added after that pre-write status check.
```

All 62 baseline sources remain present, the 21 snapshot copies remain byte-identical, all 392 original
identities remain in the current broken set, and no scoped tracked remediation-source/checker edit was
found. Within shared-worktree evidence, the planning stream made no source remediation, deletion,
exclusion, checker edit, or downgrade; its declared output is the untracked plan only.

| Requirement | Result |
|---|---|
| Exact 392 findings / 62 files | PASS |
| G1 102/9 and per-row line/count inventory | PASS |
| G2 258/21 finding metadata and byte identity | PASS |
| G3 32/32 expansion and target metadata | PASS |
| C6 ownership/action class for every baseline row | PASS |
| Route A and C6-before-C5 acceptance ordering | PASS |
| Correct live typo action mapping | **FAIL — line 376 must be 320** |
| Correct archived typo resolution | **FAIL — requires `../phase3-wheel-matrix.md`** |
| Bounded, evidence-backed removal scope | **FAIL — G2 tree scope misstated; G3 wording needs clarification** |
| Owner/user removal and no-write drift stops | PASS as gates, subject to corrected scopes |
| Checker unchanged; no exclusion/downgrade | PASS in current tree |
| Deterministic strict/identity/hash gates | PASS, subject to explicit automation assertions |
| Fail-closed no-exclusion diff | **FAIL — match and no-match both exit 0; staged diff omitted** |
| Planning stream made no source edits | PASS within scoped shared-worktree evidence |
| `git diff --check` | PASS — exit 0 |

## Final decision

**CHANGES_REQUESTED.** Correct all four items in sections 3-6 before owner approval or execution. The
baseline reconciliation and route-A design are otherwise complete; no source remediation is authorized
by this review, and C5 acceptance remains blocked until a fresh absolute strict gate genuinely exits 0
with `FAIL=0 WARN=0`.
