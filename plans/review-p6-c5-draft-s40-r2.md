# Review r2 — C5 draft-first manifest and append-only execution log (s40)

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 3d3fc688  
**Authority:** closed vote **v1797778932 A**, draft-first decision v1797759190 A, and **APPROVED**
amendment review `plans/review-p6-c5-c3-amendment-s40-r5.md`.

Read-only review except for this file. Validator output logs were captured under
`/home/node/tmp/opencode/`; no source or governing-document edits were made. The manifest, summary append,
fail-closed records, and developer report independently verify. Draft completion is approved, not final C5
acceptance: the summary and report correctly keep acceptance held behind C6/C7 and the RED absolute gate.

## 1. Manifest: grammar, exact expected set, filesystem, and content PASS

Independent import of the unchanged validator's `parse_manifest` at 17:13:59Z returned **3,024** rows:
**3,020 C3 + 4 C1**, **3,024 unique source/destination pairs**, and the single date **2026-12-20**.
The current manifest SHA-256 is:

```text
c1be03db0e3b3a34b317d9bfebba935d78f2f4b55bdca67116d2879ea9d86bd8  plans/reference-manifest.txt
```

The independent checks found:

- A `Counter` comparison over `(src,dst,chunk,scope,sha256,lines)` exactly equals the parser-derived
  approved prep set: **0 missing, 0 extra**. C1 rows are first; C3 rows are source-sorted; no C2 row exists
  under closed decision v1797758846 A.
- Grammar, chunk/scope vocabularies, basenames, wildcard rejection, and duplicate rejection are enforced by
  the unchanged parser. All SHA fields are 64 lowercase hex characters and all line fields are positive
  integers. Scope census is `{legacy-roadmap:4, phase-specific:16, review:780, work:2224}`.
- Prep tracking remains **3,011 `yes/—` + 9 `no/??`** for C3, with four C1 rows not carrying those C3
  columns. The staged six-field execution log parses as **3,024** unique rows, **3,015 tracked + 9
  untracked** including C1, operations only `git mv`/`mv`, UTC timestamps, and state `moved`.
- **3,024/3,024 sources are absent**, **3,024/3,024 destinations are present**, **3,024/3,024 destination
  SHA-256 values match**, and **3,024/3,024 physical destination line counts match** the manifest.
- The manifest's 3,024 physical lines and report abbreviation `c1be03db0e3b…` are accurate.

## 2. Actual validator commands and fail-closed results

All runs used `PYTHONDONTWRITEBYTECODE=1 python3 plans/phase6-c5-validator/validator.py` from the repository
root. Independent outputs and exit codes match the report's substantive claims:

| Validator and arguments | UTC | rc | Independent result |
|---|---|---:|---|
| `--mode postmove --validators V1 --manifest plans/reference-manifest.txt --prep plans/phase6-c5-prep-s23.md --expected-date 2026-12-20 --c2-decisions /home/node/tmp/opencode/c2-decisions-s40.json` | 17:12:54Z | **0** | `V1 PASS (postmove): 3024 manifest rows match approved prep exactly`; `RESULT: PASS pass=1 fail=0 error=0` |
| `--mode postmove --validators V3 --manifest plans/reference-manifest.txt --approved-rewrite-table plans/phase6-c5-prep-s23.md --root .` | 17:12:54Z | **0** | `V3 PASS: 3024 rows content-verified`; `RESULT: PASS pass=1 fail=0 error=0` |
| `--validators V6 --manifest plans/reference-manifest.txt --summary plans/archive/CONSOLIDATION-SUMMARY.md --expected-c2-ids v1797758846 --expected-c4-edits decisions.md --expected-c4-edits status.md --expected-date 2026-12-20 --root .` | 17:12:54Z | **0** | `V6 PASS: summary content verified`; `RESULT: PASS pass=1 fail=0 error=0` |
| `--validators V2 --manifest plans/reference-manifest.txt --exec-log /home/node/tmp/opencode/c5-exec-log-s40.tsv --root .` | 17:12:54–17:12:59Z | **1** | `V2 FAIL: 10 reconciliation failures`: one grouped **19 unapproved Git rename pairs** failure plus **9** per-row tracking mismatches; no other reconciliation failure |
| `--validators V4 --rewrite-table plans/phase6-c5-prep-s23.md --approved-rewrite-table plans/phase6-c5-prep-s23.md --root .` | 17:12:54–17:12:55Z | **1** | `V4 FAIL: 209 rewrite failures`; fail-closed, as reported |

V2's classification was independently reproduced: all **19/19** extra pairs have commit evidence predating
Phase 6 (all before 2026-12-18), and exactly **9** log rows differ from current Git tracking because the nine
plain additions were later committed. No manifest/log omission or extra operation was found. V4 retains the
historical 69-row table rather than weakening it into a PASS: classes are **R1=57, R2=10, R3=1, R4=1**, with
**68 R1/R2/R3 deferrals** and **69 live sources / 0 archived counterparts**. Row 69 remains the independent
R4 repair at `plans/phase3-linux-targets.md:320`; its exact old target is still present, its new target is
absent, and the new target does not resolve. This is consistent with C6 ownership and the named C6/C7
executed-set inventory regeneration step.

V5 and V7 are not represented as passing. V5 still lacks an executable pre-input route and V7 remains final
acceptance hygiene. No validator, grammar, checker, or gate was changed to obtain these results.

## 3. Summary append is byte-preserving and content-complete

The append-only requirement passes byte-for-byte:

```text
HEAD summary size:       2,453 bytes
HEAD/prefix SHA-256:     10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922
Current summary size:    377,126 bytes
Current summary SHA-256: a45b7a27f4fee670c7c4feedc83d2d46d776af16b837afab68ec55a5b7617d63
```

At 17:10–17:15Z, `cmp -n 2453 <(git show HEAD:plans/archive/CONSOLIDATION-SUMMARY.md)
plans/archive/CONSOLIDATION-SUMMARY.md` returned **0**. A direct bytes probe proved
`current[:2453] == HEAD` and `current == HEAD + appended_bytes`. `git diff --numstat` reports **3053 0**:
additions only, no deleted lines or edits outside the append.

The appended block independently contains:

- UTC **2026-12-20T17:02Z**, developer **3d3fc688**, authority **v1797778932 A + APPROVED amendment r5**;
- execution day/counts: **3,029 = 3,011 tracked + 18 plain adds**, and **3,024 manifest rows = 3,020 C3 +
  4 C1**; C2 decision and pending creation/C4 pointers are present without turning pending work into moves;
- exactly **3,024 settled operation records**, all unique, **0 proposed-only records**, matching V6 and the
  manifest;
- exactly **9/9 summary-only non-grammar artifacts**, an exact set match to approved prep §2.4 (six `.txt`,
  two `.py`, and the malformed `.md`,content: filename), individually listed with no grammar weakening;
- truthful live gate evidence: `scripts/check_relative_links.py --root . --strict` at
  **2026-12-20T15:32:05Z**, **exit 2, OK=608 WARN=0 FAIL=400 — RED**, absolute gate **NOT met**, and C5
  acceptance held for C6/C7 repairs. This agrees with the earlier reconcile report and does not overstate
  acceptance.

## 4. Report accuracy, change control, and current hashes

The report's V1/V3/V6 exit-0 claims, V2/V4 exit-1 fail-closed claims, 3,024-row counts, 2,453-byte prefix,
377,126-byte summary size, UTC window, and RED acceptance status agree with independent runs. Its cited
hashes also match current bytes: amended prep `bcdf9ea9933b…`, amendment r5 `daabe19bae4c…`, and manifest
`c1be03db0e3b…`. The report's current SHA-256 is
`88ca94f91ab97a2b6b88d7f7fffa5946272b848bfc8a0460fd55e11e7b37b936`.

The approved prep and execution-plan hashes remain respectively
`bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794` and
`d560b9c4c1c67e8b97a9ed96f89c7cc0cc4ed41c88238ab79e341522a0249c7c`. Validator SHA remains
`dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632`, checker SHA remains
`889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6`, and signed manifest SHA remains
`bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`. Their scoped `git diff --exit-code`
returned **0**. The current tracked diff contains no add/delete/rename records; the draft adds no moves.
Unrelated pre-existing shared-worktree modifications and untracked fixtures are not attributed to this draft.

## 5. Command/probe ledger

| Probe | UTC | rc | Output |
|---|---|---:|---|
| initial/final `sha256sum` of manifest, summary, report, validator, checker | 17:10:44Z / 17:14:20Z / 17:15:22Z | 0 | stable hashes recorded above |
| `parse_manifest` + expected-set `Counter` + source/destination/SHA/line-count scan | 17:13:59Z | 0 | 3,024 exact rows; 3,024/3,024 present and content-verified |
| V1 postmove CLI | 17:12:54Z | 0 | PASS, 3,024 rows |
| V3 CLI | 17:12:54Z | 0 | PASS, 3,024 rows |
| V6 CLI | 17:12:54Z | 0 | PASS, summary verified |
| V2 CLI and independent history/tracking classification | 17:12:54–17:12:59Z / 17:14Z | 1 / 0 | 10 grouped failures; 19 historical pairs + 9 tracking mismatches only |
| V4 CLI + rewrite/R4 probes | 17:12:54–17:12:55Z / 17:14:51Z | 1 / 0 | 209 failures; 68 deferrals and R4 row 69 preserved |
| summary prefix `cmp`, HEAD/current bytes and settled/proposed/artifact scans | 17:10–17:15:22Z | 0 | prefix exact; 3,024 settled/0 proposed; artifact set 9=9 exact |
| `git diff --check` | 17:10:44Z / 17:14:20Z / 17:15:22Z | 0 | clean |
| scoped unchanged validator/checker/signed-manifest `git diff --exit-code` | 17:14Z | 0 | unchanged |

## Final decision

**APPROVED.** The draft manifest is an exact, content-verified 3,024-row representation of the approved C1/C3
set; V1 postmove, V3, and V6 pass; V2/V4 remain truthfully fail-closed; and the summary is a complete,
byte-preserving append with all nine artifacts and an accurate RED gate. No changes are required for this
C5 draft-stage deliverable. Final C5 acceptance remains correctly blocked pending C6/C7 and a green absolute
link gate.
