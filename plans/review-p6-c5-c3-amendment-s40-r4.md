# Review r4 — C5 governing-plan C3 amendment (s40), third follow-up

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Reviewer:** replacement reviewer  
**Artifacts:** `plans/phase6-c5-prep-s23.md`, `plans/phase6-execution-plan.md`,
`plans/work-p6-c5-c3-amendment-s40.md` · **Prior findings:** `plans/review-p6-c5-c3-amendment-s40-r3.md`.

Read-only review. The only repository output is this file; isolated test output is under
`/home/node/tmp/opencode/`. Required changes A (V4 regeneration) and B (executable V5 routes) are now
substantively resolved. Required change C is not: the report still labels the previous prep hash as its
current after-hash even though the V4 edit changed prep, and its abbreviated hash suffixes are also wrong.
All parser, protected-set, signature, scope, validator, and isolated-suite controls remain intact.

## 1. Verified PASS — change A: explicit V4 regeneration reference

`prep:3753-3757` now contains **“Regenerated executed-set inventory (C6/C7 step; §9 item 4)”**. It
requires V4 to use the inventory C6/C7 regenerates/re-measures against the live tree rather than the
historical 69-row table, and explicitly says this does not change the R4 oracle or the 68-row deferral.
The original R4 oracle and deferral text at `prep:3744-3751` remain unchanged.

Exact probe at 16:48:56Z, exit 0:
```text
$ sed -n '3744,3758p' plans/phase6-c5-prep-s23.md | rg -n 'regenerat|inventory|§9 item 4|R4 oracle|68-row'
Regenerated executed-set inventory (C6/C7 step; §9 item 4)
... rather than the historical 69-row table ... does not change the R4 oracle or the 68-row ...
```
This also makes report `:176` (“referenced … in section 10 V4”) true.

## 2. Verified PASS — change B: executable V5 input routes and absolute gate

- §9 item 6 (`prep:3691-3696`), V5 (`:3759-3784`), and §11 (`:3816-3824`) consistently require one of:
  a named schema-valid durable checker JSON with identities, a fail-closed normalizing adapter, or a
  separately reviewed real-tree fixture. The stale `/tmp/opencode/c5-pre.json` is no longer an operative
  dependency and summary counts alone are expressly rejected as identity evidence.
- V5 now accurately documents `parse_checker_json`'s required schema and the fact that the two durable
  captures are raw evidence, not directly parseable V5 inputs (`prep:3762-3768`). Route 2 supplies all
  required fields and fails closed when normalization is impossible; every route must yield identity
  triples (`:3773-3783`). The absolute gate remains exit 0 with `FAIL=0 WARN=0` at `:3782-3784`,
  `:3801-3806`, and `:3821-3824`.
- Independent negative probes (calling probe exit 0) still correctly fail closed:
  `plans/c5-link-baseline-s40.json` and `plans/c3-archive-manifest.json` each produce
  `ValidatorError: checker JSON missing required key 'root'`. The amended text no longer misrepresents
  these as direct V5 JSON inputs; it requires normalization or another valid route.
- The validator is byte-identical, SHA-256
  `dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632`; its isolated suite passes 94/94.

## 3. Required change — change C: current report hashes are still inaccurate

Report §7 says “`after` = current post-r3-follow-up state (measured 2026-12-20T16:44Z)” and claims prep
after-hash `c51f024b…aec9` (`report:112,116`). Independent hashes at 16:47:52Z and again at 16:48:56Z were
stable and disagree:
```text
file                                      declared current after       actual current SHA-256
plans/phase6-c5-prep-s23.md               c51f024b…aec9 (r2 bytes)     bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794
plans/phase6-execution-plan.md            d560b9c4…49c                 d560b9c4c1c67e8b97a9ed96f89c7cc0cc4ed41c88238ab79e341522a0249c7c
plans/work-p6-c5-c3-amendment-s40.md      no embedded after-value      ea5da6293d045bf38d13db992e280626a984aa4a728fa3f36ad6e97d675d1942
```
`c51f024b…aec9` was the prep hash at the r3 review before the V4/V5 additions; it cannot be the current
post-r3 bytes. This also contradicts report `:116-117`, which says c51f024b supersedes the earlier
677f045e intermediate. Update prep's current after-hash to `bcdf9ea9…9794` (or relabel each historical
stage explicitly instead of calling the old value current).

Two abbreviated prose hashes also have copied suffixes from earlier files: report `:116` writes
`c51f024b…f891` although c51f024b ends `aec9`, and `:118` writes `d560b9c4…a573` although d560b9c4 ends
`49c`. Correct those abbreviations. The report's self-hash handling is now honest: no self-after-value is
embedded and `:114,119-127` explains self-reference and external acceptance-harness recording; that part
passes. The former erroneous “review r6” citations are now “review r2” (`:192`), and reconcile review r3
citations remain correctly distinct.

## 4. Previously approved controls remain intact

- Independent parser at 16:48:44Z (exit 0): C3 **3,020**, contiguous IDs; C1 **4**; protected **94**;
  rewrites **69**; classes `{R1:57, R2:10, R3:1, R4:1}`; rewrite sources **69 live / 0 archived**.
- Scope census `{phase-specific:16, review:780, work:2224}` proves the 16 mapped / 3,004 unchanged totals;
  tracking census is 3,011 `yes/—` + 9 `no/??`. All 3,020 sources are absent, destinations present, and
  archive hashes match 3,020/3,020.
- Signature/keep/defer language remains intact at `prep:49,3097-3099` and report `:41-43`: signed at s35,
  stale HOLD snapshot, 93 in the 279-row hold, separate C7 strict-link acceptance, 64 KEEP LIVE and 3
  DEFER unmoved; no re-gating. Report `:3` retains author **49142bfb**, replacement for c01f0e2f.
- `git diff --exit-code` over validator, scripts, signed manifest, reference manifest, and flat summary
  returned 0. Signed manifest SHA remains `bfa34125…f1ab`. `git diff --check` returned 0 at 16:47Z and
  16:48:56Z.
- Tracked amendment edits are exactly prep + execution plan, with the report as the only new amendment
  artifact. Unrelated pre-existing shared-worktree modifications are not attributed to this amendment.

## 5. Independent commands, UTC, outputs, exit codes

| Command/probe | UTC | rc | Output |
|---|---|---:|---|
| unchanged-validator imports + C3/C1/protected/rewrite parsing, fs/SHA/scope joins | 16:48:44Z | 0 | 3,020 / 4 / 94 / 69; contiguous; 69 live/0 archived; SHA 3,020/3,020 |
| isolated copy `/home/node/tmp/opencode/review-c5-amendment-r4-iso.5CKVFp`, run `tests/run_tests.py` | 16:48:44–16:48:45Z | 0 | `nearest_parent_git=none`; validator hash matches; **Total: 94 Passed: 94 Failed: 0 — All tests PASSED** |
| `git diff --check` | 16:47Z and 16:48:56Z | 0 | clean |
| protected-artifact `git diff --exit-code` | 16:47Z | 0 | validator/grammar/scripts/manifests/summary unchanged |
| V4 exact text probe | 16:48:56Z | 0 | regeneration, §9 item 4, unchanged R4 oracle/68-row deferral found |
| direct `parse_checker_json` on both durable raw artifacts | 16:48Z | calling probe 0 | both fail closed with missing `root`, accurately documented by amended V5 |
| `sha256sum` three reviewed artifacts | 16:47:52Z and 16:48:56Z | 0 | actual hashes in §3; prep after-hash disagrees with report |

## Final decision

**CHANGES_REQUESTED.** V4 regeneration, executable V5 routes, the absolute gate, review-r2 citations,
honest self-hash labeling, and all previously approved controls are verified. One evidence correction
remains: update report §7's prep after-hash to the current `bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794`
and fix the incorrect abbreviated suffixes at report `:116` and `:118`. No governing-procedure or validator
changes are required.
