# Review r5 — C5 governing-plan C3 amendment (s40), final re-review

**Verdict: APPROVED**  
**Review date (UTC):** 2026-12-20 · **Reviewer:** replacement reviewer  
**Artifacts:** `plans/phase6-c5-prep-s23.md`, `plans/phase6-execution-plan.md`,
`plans/work-p6-c5-c3-amendment-s40.md` · **Prior finding:** `plans/review-p6-c5-c3-amendment-s40-r4.md`.

Read-only review. The only repository output is this file; isolated test output is under
`/home/node/tmp/opencode/`. The report-only follow-up resolves the sole r4 blocker. Current hashes match,
historical stages and self-hash limitations are labeled honestly, all previously approved governing
controls remain intact, and the independent parser and isolated validator checks pass.

## 1. Verified PASS — report hash evidence and citations

At 16:53:55Z and again at 16:54:30Z, independent `sha256sum` runs returned:
```text
bcdf9ea9933bc1e43f06fc665e2f3a808e593b0911652340e5f0ebc9d2a39794  plans/phase6-c5-prep-s23.md
d560b9c4c1c67e8b97a9ed96f89c7cc0cc4ed41c88238ab79e341522a0249c7c  plans/phase6-execution-plan.md
d2f84fc848bec2571c6eeb0a9ded5f7d859fc29828292b1e701a0bf9fc6c0e01  plans/work-p6-c5-c3-amendment-s40.md
bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab  plans/c3-archive-manifest.json
```
- Report `:112` now declares the exact current prep hash `bcdf9ea9…9794`; `:113` declares the exact
  current execution-plan hash `d560b9c4…49c`. Both match the independent output.
- Report `:116-118` correctly labels 677f045e…f891 and c51f024b…aec9 as historical stages and gives
  prep's current abbreviation `bcdf9ea9…9794` and execution-plan `d560b9c4…49c` with correct suffixes.
  The old invalid abbreviations `c51f024b…f891`, `d560b9c4…a573`, and `review r6` are absent; exact
  search at 16:54:30Z returned no matches (rg exit 1). Valid historical `75319578…a573` at report `:193`
  remains correctly identified as an earlier intermediate.
- Report `:114,119-128` honestly omits an embedded self-after-hash, explains self-reference, and points to
  externally captured acceptance-harness evidence. The independently measured current report hash above is
  recorded here, not represented as a self-embedded invariant.
- Prep mtime remains 2026-12-20T16:43:11Z and execution-plan mtime 16:27:59Z; report mtime is 16:52:29Z,
  consistent with a report-only r4 follow-up. Review-r2 citations are intact and accurate.

## 2. Previously approved controls remain intact

- **V4:** `prep:3753-3757` explicitly requires the regenerated executed-set link/rewrite inventory by
  C6/C7 and cites §9 item 4; the R4 oracle and 68-row R1/R2/R3 deferral at `:3744-3751` are unchanged.
- **V5:** §9 item 6, V5, and §11 retain the schema-valid durable raw JSON / fail-closed adapter /
  separately reviewed real-tree fixture routes (`prep:3691-3696,3759-3784,3816-3824`). Summary counts
  alone are forbidden as identity evidence; the absolute gate remains exit 0 with `FAIL=0 WARN=0`.
- **Signature/dispositions:** signed-at-s35 and stale HOLD language, 93 held with separate C7 strict-link
  acceptance, 64 KEEP LIVE and 3 DEFER unmoved remain intact (`prep:49,3097-3099`; report `:41-43`). No
  re-gating occurred. Report `:3` retains author **49142bfb**, replacement for c01f0e2f.
- **Scope totals:** report/prep retain 7 labels, 16 mapped rows, and 3,004 unchanged rows. Independent
  scope census is `{phase-specific:16, review:780, work:2224}`.
- **Protected artifacts:** validator SHA remains
  `dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632`; signed manifest SHA remains
  `bfa34125…f1ab`. `git diff --exit-code` over validator, scripts, signed manifest, reference manifest,
  and flat summary returned 0. Grammar, protected/KEEP-LIVE/DEFER controls, draft-first ordering, and
  append-only summary ownership are unchanged.
- Tracked amendment edits are exactly prep + execution plan, with the report as the only new amendment
  artifact. Unrelated pre-existing shared-worktree modifications are not attributed to this amendment.

## 3. Independent commands, UTC, outputs, exit codes

| Command/probe | UTC | rc | Output |
|---|---|---:|---|
| import unchanged validator; parse C3/C1/protected/rewrites; fs/SHA/scope joins | 16:54:17Z | 0 | C3 **3,020**, IDs contiguous; C1 **4**; protected **94**; rewrites **69**; classes 57/10/1/1; 69 live/0 archived; 3,011 `yes/—` + 9 `no/??`; sources absent/destinations present; archive SHA 3,020/3,020 |
| isolated copy `/home/node/tmp/opencode/review-c5-amendment-r5-iso.Cw2EPf`, run `tests/run_tests.py` | 16:54:17–16:54:19Z | 0 | `nearest_parent_git=none`; copied validator hash matches; **Total: 94 Passed: 94 Failed: 0 — All tests PASSED** |
| `git diff --check` | 16:54Z and 16:54:30Z | 0 | clean |
| protected-artifact `git diff --exit-code` | 16:54Z | 0 | validator/grammar/scripts/manifests/summary unchanged |
| V4/V5/signature/scope exact-text probes | 16:54Z | 0 | required regeneration, V5 routes, absolute gate, and controls found |
| `sha256sum` prep/execution-plan/report/signed manifest | 16:53:55Z and 16:54:30Z | 0 | stable actual hashes in §1; prep and execution-plan match report |
| stale suffix/citation `rg` | 16:54:30Z | 1 | no `c51f024b…f891`, `d560b9c4…a573`, or `review r6` matches |

## Final decision

**APPROVED.** The report's current prep and execution-plan hashes match the actual files, historical
stages are correctly labeled, stale suffixes/citations are gone, and self-hash handling is honest. All
previously approved parser, validator, V4/V5, signature, scope, authorship, and protected-set controls
remain intact. No further changes are required for this amendment.
