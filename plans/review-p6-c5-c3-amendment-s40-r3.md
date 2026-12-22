# Review r3 — C5 governing-plan C3 amendment (s40), second follow-up

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Reviewer:** replacement reviewer  
**Artifacts:** `plans/phase6-c5-prep-s23.md`, `plans/phase6-execution-plan.md`,
`plans/work-p6-c5-c3-amendment-s40.md` · **Prior findings:** `plans/review-p6-c5-c3-amendment-s40-r2.md` §§4–5.

Read-only review. The only repository output is this file; isolated test output is under
`/home/node/tmp/opencode/`. The corrected §7 rationale, §9 regeneration step, V5 wording, parser counts,
and isolated suite all verify. Three residual issues prevent approval: the required V4 regeneration
reference is absent, the named live V5 inputs are not consumable by the unchanged V5 parser, and the
report's declared current after-hashes are stale.

## 1. Verified PASS — §7 rationale, deferral decision, and §9 item 4 regeneration

- `prep:3491-3497` now says all 69 rewrite targets are **live files that never moved**, with **0/69
  archived**; it preserves historical pre-rewrite evidence, defers the 68 R1/R2/R3 rows, and preserves
  R4/C6 row 69 at `plans/phase3-linux-targets.md:320`.
- `prep:3499-3507` adds an explicit executed-set rewrite-inventory regeneration paragraph. More
  importantly, the operational step is in §9 item 4 (`prep:3682-3689`): C6/C7 operates on a
  **regenerated executed-set link/rewrite inventory**, re-measured against the live tree, not the
  historical 69-row table.
- Independent parser/filesystem probe (exit 0): `rewrite_sources_live 69 archived_counterparts 0`;
  classes `{R1:57, R2:10, R3:1, R4:1}`. §9 item 4, §13 (`prep:3833-3839`), and §14 (`:3843-3849`)
  retain the same 68-deferred/R4-preserved decision and C5-draft → C6 → acceptance ordering.

## 2. Verified PASS — durable counts, no operational `/tmp` binding, optional qualifiers

- §9 item 6 (`prep:3691-3694`), V5 (`:3751-3761`), and §11 (`:3793-3798`) no longer use
  `/tmp/opencode/c5-pre.json` as the operative pre input. Every remaining mention explicitly calls it
  absent/stale and says not to fail closed on it. Existence probes at 16:35:27Z confirmed both
  `/tmp/opencode/c5-pre.json` and `/home/node/tmp/opencode/c5-pre.json` are absent.
- Direct JSON reads reproduce `plans/c5-link-baseline-s40.json` baseline `OK=595 WARN=0 FAIL=392`,
  capture `2026-12-20T09:37:12Z`–`09:37:14Z`; signed-manifest `acceptance.link_baseline` is the distinct
  string `exit=2 OK=594 WARN=0 FAIL=392 …`. The documents keep the 595 and 594 captures distinct as
  required by reconcile review r3 §5.
- `prep:49` correctly marks `strict-link-acceptance-pending-signature` as a stale snapshot label.
  Execution-plan `:69` now correctly says basename preservation alone does not guarantee parent-relative
  or inbound resolution, and points to executed-set evidence + the absolute gate.

## 3. Required change A — add the required regeneration reference to §10 V4

The acceptance condition explicitly requires the named executed-set link/rewrite-inventory regeneration
step to be **referenced in §10 V4**. V4 (`prep:3742-3749`) still contains only the R4 oracle, the 68
historical deferrals, and owner checks; it contains no regeneration/inventory requirement or pointer.
Exact probe at 16:36:44Z:
```text
$ sed -n '3742,3750p' plans/phase6-c5-prep-s23.md | rg -n 'regenerat|inventory'
v4_regeneration_reference_exit=1
```
By contrast, report `:165-166` claims the step is "referenced in section 7 and section 10 V4." Add an
explicit V4 sentence requiring C6/C7 to regenerate and use the executed-set inventory (and citing §9 item
4), without changing the already-correct R4 oracle or the 68-row deferral.

## 4. Required change B — make V5's live-tree pre-input schema-valid and fail-closed

Removing the nonexistent `/tmp` path is necessary but not sufficient. The unchanged V5 implementation calls
`parse_checker_json` on its pre/post inputs (`validator.py:781-789`); that parser requires top-level
`root`, `scanned_files`, `total_targets`, `ok`, `warn`, `fail`, `broken`, and `warnings`
(`validator.py:324-356`). Independent probes at 16:35Z produced:
```text
plans/c5-link-baseline-s40.json parse_checker_json FAIL ValidatorError checker JSON missing required key 'root'
plans/c3-archive-manifest.json     parse_checker_json FAIL ValidatorError checker JSON missing required key 'root'
```
The signed `link_baseline` is only a human-readable string inside `acceptance`, not a standalone checker
JSON. The baseline wrapper has no top-level `broken` identity list, and the manifest is not a V5 report.
The reviewed V5 fixture does parse and returns `V5 PASS: 0 new identities; FAIL=0 WARN=0; pre=0 post=0`
(exit 0), but it is synthetic zero-identity test evidence, not a real-tree 392-failure baseline.

Therefore §9 item 6/V5/§11 must identify an executable post-execution route: a named, schema-valid durable
raw checker JSON (with identities), a specified fail-closed adapter that normalizes the durable capture
into V5's schema, or an explicitly identified separately reviewed real-tree fixture route. Preserve the
absolute `FAIL=0 WARN=0` rule; do not treat summary counts alone as V5 identity evidence. As written, the
live-tree V1–V7 route avoids a missing-`/tmp` error only to fail on incompatible replacement inputs.

## 5. Required change C — correct the report's current after-hashes

Report §7 says "`after` = current post-r2-follow-up state (measured 2026-12-20T16:27Z)" (`:112-117`).
Two declared after-hashes do not match the reviewed files. Measurements at 16:33:11Z, 16:35:50Z, and
16:36:44Z were stable:
```text
file                                      declared after                         actual SHA-256
plans/phase6-c5-prep-s23.md               677f045e…f891 (the prior intermediate) c51f024bdea1bfc9c355c60ee9b07fc2f172d20916f735aafb70d8ef2567aec9
plans/phase6-execution-plan.md            d560b9c4…49c                           d560b9c4c1c67e8b97a9ed96f89c7cc0cc4ed41c88238ab79e341522a0249c7c
plans/work-p6-c5-c3-amendment-s40.md      b5197d64…d73                           8db680655dcb47216dd8b41c0ed6ef4564b2225a0af67c096288b257c8e57ecf
```
Update prep's after-hash to its current bytes. For the self-referential report, use an honest sidecar or
pre/post-edit labeling rather than calling an embedded historical value its current final hash. The report
also calls the prior evidence "review r6" (`:113`, `:182`); it should cite review r2.

## 6. Previously verified controls remain intact

- `prep:3097-3099`: signed-at-s35/stale HOLD explanation, 93 in the 279-row external-reference hold,
  separate C7 strict-link acceptance, 64 KEEP LIVE and 3 DEFER unchanged/unmoved; no re-gating.
- `prep:3117-3120`: 7 labels retained, **16** mapped rows, **3,004** unchanged rows. Independent scope
  census: `{phase-specific:16, review:780, work:2224}`.
- Report `:3` and handoff retain author `49142bfb`, replacement for `c01f0e2f`.
- Parser results: C3=3,020 contiguous, C1=4, protected=94, rewrites=69; 3,011 `yes/—` + 9 `no/??`;
  sources absent, destinations present, archive SHA matches 3,020/3,020.
- Validator SHA remains `dd53cb109bf5d4d1d9447b60f454707febc210f4f1e7602aacca759d6e026632`.
  `git diff --exit-code` over validator, scripts, signed manifest, reference manifest, and flat summary
  returned 0; manifest SHA remains `bfa34125…f1ab`.
- Tracked amendment edits are exactly prep + execution plan, with the report as the only new amendment
  artifact. Pre-existing unrelated shared-tree changes are not attributed to this amendment.

## 7. Independent commands, UTC, outputs, exit codes

| Command/probe | UTC | rc | Output |
|---|---|---:|---|
| import unchanged validator; parse C3/C1/protected/rewrites; fs/SHA/scope joins | 16:34:09Z | 0 | C3 3,020 contiguous; C1 4; protected 94; rewrites 69; 69 live/0 archived; archive SHA 3,020/3,020 |
| copy `plans/phase6-c5-validator/` to `/home/node/tmp/opencode/review-c5-amendment-r3-iso.SRCJUF`; run `tests/run_tests.py` | 16:34:09–16:34:10Z | 0 | `nearest_parent_git=none`; copied validator hash matches; **Total: 94 Passed: 94 Failed: 0 — All tests PASSED** |
| `git diff --check` | 16:33Z and 16:36:44Z | 0 | clean |
| protected-artifact `git diff --exit-code` | 16:33Z | 0 | validator/grammar/scripts/manifests/summary unchanged |
| direct `parse_checker_json` on both named durable baseline artifacts | 16:35Z | calling probe 0 | both returned `ValidatorError: checker JSON missing required key 'root'` |
| V5 clean reviewed fixture with pre/post JSON + human reports | 16:35Z | 0 | PASS, but synthetic `pre=0 post=0`, not real-tree baseline evidence |
| `sha256sum` three reviewed artifacts | 16:33:11Z / 16:35:50Z / 16:36:44Z | 0 | actual hashes in §5; prep and report disagree with declared after-hashes |
| V4 exact `rg` probe | 16:36:44Z | 1 | no `regenerat`/`inventory` match in V4 |

## Final decision

**CHANGES_REQUESTED.** The corrected §7 rationale, §9 regeneration operation, durable baseline counts,
optional qualifiers, all parser counts, and isolated 94/94 suite are approved evidence. Before approval:
(1) add the missing §10 V4 regeneration reference, (2) specify a schema-valid executable live-tree V5
baseline route with identity evidence, and (3) correct the report's current hashes/citations. No other
changes are required.
