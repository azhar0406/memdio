# Review — C6 Group G1 source-side repairs (s40)

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Report reviewed:** `plans/work-p6-c6-g1-s40.md`  
**Approved plan:** `plans/work-p6-c6-remediation-plan-s40.md` §2/§2.1, including review r2 fragment guidance.

Read-only review except for this file. Fresh checker output and validator logs were written only under
`/home/node/tmp/opencode/`; no source, policy, or governing-document edits were made. All 102 G1 findings are
resolved with exactly the approved content transformations. The global strict gate remains truthfully RED
for other groups, with no new broken identity and no gate weakening.

## 1. Independent 102-finding closure PASS

The unchanged before JSON `/home/node/tmp/opencode/c6-g1-before.json` parses with the unchanged validator's
checker parser and contains **400** broken findings. Restricting it to approved plan §2's nine files gives
exactly **102**, all kind `link`, with **100** `.cao-tasks/20261205-phase0-resume/` targets:

| File | Before | Fresh after | Required action verified |
|---|---:|---:|---|
| `plans/e6-verify-completion.md` | 29 | 0 | 29 de-links |
| `plans/release-cut-workflow.md` | 25 | 0 | 25 de-links |
| `plans/work-p5-master-evidence-index-s24.md` | 15 | 0 | 15 de-links, including table-cell lines |
| `plans/phase3-wheel-matrix.md` | 14 | 0 | 14 de-links |
| `plans/e6-acceptance-checklist.md` | 9 | 0 | 9 de-links |
| `plans/phase3-linux-targets.md` | 4 | 0 | 3 de-links + R4 line-320 typo repair |
| `plans/phase3-abi3-decision.md` | 3 | 0 | 3 de-links |
| `plans/phase3-remote-runbook-mac.md` | 2 | 0 | 2 de-links |
| `plans/archive/work-p6-merge-map-check-j-s26.md` | 1 | 0 | archived parent-relative typo repair |
| **Total** | **102** | **0** | **100 de-links + 2 typo repairs** |

A fresh checker run was executed at **17:31:00–17:31:02Z**:

```text
PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_relative_links.py --root . \
  --json /home/node/tmp/opencode/review-p6-c6-g1-fresh.json
Scanned 7789 Markdown files, 908 relative link(s).
OK=610  WARN=0  FAIL=298
fresh_checker_exit=2
```

The fresh JSON SHA-256 is `d7a014d717a0d952271e8ff63371c98c1e2caf1d1e6bd130542d973be9e381f1`.
Its broken set has **0 findings in the nine G1 files**. Both raw `(path,line,kind,target)` and canonical
checker-identity comparisons against the before JSON show **102 removed / 0 added**. Fresh and report
`after5` JSON raw broken sets are exactly equal, with **0 added / 0 removed** between them. The residual 298
are exclusively **258 phase5-results**, **32 .pytest-tmp**, and **8 validator fixture** findings. Exit 2 is
therefore an accurate RED result, not a regression or a claim of final acceptance.

## 2. Exact content preservation and typo semantics PASS

At 17:32:39Z and 17:34:38Z, independent reconstruction took each `HEAD:<path>` version and applied only:

1. For each transient `.cao-tasks` Markdown link, the exact §2.1 transformation
   `[Label](target)` in prose → `` `Label` (`target`, transient session artifact) ``;
2. `plans/phase3-linux-targets.md:320`: raw target `phase3-wheel极matrix.md#L17` →
   `phase3-wheel-matrix.md#L17`;
3. `plans/archive/work-p6-merge-map-check-j-s26.md:46`: raw target `phase3-wheel极matrix.md#L17` →
   `../phase3-wheel-matrix.md#L17`.

The reconstructed bytes equal the current bytes for **all nine files**. The de-link transformation fired
exactly **100** times with per-file counts `29/25/15/14/9/3/3/2`, and each typo substitution fired exactly
once. Original labels and raw targets are preserved in literal text. Line counts are unchanged in every file
(including 2,352 lines in the evidence index, 609 in the runbook, and 128 in the archived merge-map check),
so no rows or sentences were deleted and no unrelated content was introduced.

The root R4 target retains `#L17`, and `plans/phase3-wheel-matrix.md` exists. In the archived file the raw
target retains the existing `#L17` fragment, as required by remediation-plan review r2 §3; after the
unchanged checker's `target_only`/`normalize` processing it is exactly the approved parent-relative target
`../phase3-wheel-matrix.md`, which resolves to the existing file. Thus the report's shorthand target without
the fragment is checker-equivalent, not a different destination.

## 3. Scope, unchanged controls, and report accuracy PASS

The scoped diff contains exactly the nine approved files with the report's balanced add/delete numstat:
`18/18`, `14/14`, `9/9`, `10/10`, `8/8`, `4/4`, `3/3`, `2/2`, `1/1`. Balanced line edits and the exact
reconstruction demonstrate that no content deletion occurred beyond replacing Markdown link syntax with the
approved literal representation. The report is the only new G1 artifact. Other dirty shared-worktree files,
including the previously approved C5 prep/execution plan and other streams' outputs, are not attributed to G1.

Current protected hashes independently match the approved state:

```text
dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632  plans/phase6-c5-validator/validator.py
889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6  scripts/check_relative_links.py
bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794  plans/phase6-c5-prep-s23.md
bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab  plans/c3-archive-manifest.json
```

A scoped `git diff` confirms validator/checker/signed manifest unchanged; the prep hash also remains the
approved amended-prep value. Manifest grammar and checker policy were not modified. Independent
`git diff --check` returned **0** at 17:30:07Z, 17:33:44Z, and 17:34:38Z. The report's counts, before/after
JSON outcomes, zero-new-triples claim, residual-group accounting, UTC window, and RED status are accurate.

## 4. Independent evidence ledger

| Command/probe | UTC | rc | Result |
|---|---|---:|---|
| before/after/fresh `parse_checker_json` + raw and canonical identity comparisons | 17:31:19Z | 0 | before 400; after5/fresh 298; G1 102→0; fresh removed 102, added 0; fresh == after5 |
| fresh `scripts/check_relative_links.py --root . --json …review-p6-c6-g1-fresh.json` | 17:31:00–17:31:02Z | 2 | expected RED: `OK=610 WARN=0 FAIL=298`; 0 G1 findings |
| exact `HEAD` reconstruction of 100 de-links + root typo | 17:32:39Z | 0 | 8 de-link-owning files and R4 file exact; archive initially flagged only because probe omitted its retained fragment |
| corrected archived typo reconstruction with `#L17` retained | 17:34:38Z | 0 | exact current bytes; one substitution; normalized target matches approved `../phase3-wheel-matrix.md` |
| line-count and no-other-content comparisons over nine files | 17:32:39Z / 17:34:38Z | 0 | all line counts and bytes outside approved transformations preserved |
| scoped numstat/status and protected `git diff` | 17:30–17:34Z | 0 | only nine G1 files + report attributable; validator/checker/manifest unchanged |
| `git diff --check` | 17:30:07Z / 17:33:44Z / 17:34:38Z | 0 | clean |

## Final decision

**APPROVED.** All 102 G1 findings are closed by exactly 100 meaning-preserving de-links and two correct typo
repairs, including R4/C6 row 69. Fresh checker evidence proves zero G1 findings and zero new broken triples;
content outside those transformations is byte-identical, protected tooling is unchanged, scope is correct,
and the report's fail-closed RED accounting is truthful. No G1 changes are required. Final absolute-gate
acceptance remains pending the separate G2, G3, and fixture work.
