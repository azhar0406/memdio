# Review r2 — C5 governing-plan C3 amendment (s40), post-follow-up

**Verdict: CHANGES_REQUESTED**
**Review date (UTC):** 2026-12-20 · **Reviewer:** replacement for a052c60b
**Artifacts:** `plans/phase6-c5-prep-s23.md`, `plans/phase6-execution-plan.md`,
`plans/work-p6-c5-c3-amendment-s40.md` · **Baseline:** `plans/review-p6-c5-c3-amendment-s40.md` §§4–7.
Read-only review; the only repository output is this file; isolated outputs under `/home/node/tmp/opencode/`.

Required changes 1 (signature language/stale cite), 2 (16/3,004 totals), and 4 (authorship) are fully
verified, and every named sub-item of change 3 is present. Two defects in the amended governing text
still block approval: a new factual inversion in §7's deferral rationale (with the "regenerate rewrite
evidence" clause left unimplemented), and a residual pre-execution `/tmp` binding in V5/§11 of the same
class the review removed from V2.

## 1. Verified PASS — prior review §4 (signature, holds, no re-gating)
- `prep:3097` — ARCHIVE CANDIDATE 93: manifest **user-signed at s35**, `approval_status: HOLD — PENDING
  USER SIGN-OFF` explicitly labelled a **stale pre-signature snapshot field**; 93 live because of the
  execution-time **279-row external-reference hold** (3,308 − 3,029), separate **strict-link acceptance at C7**.
- `prep:3098-3099` — 64 KEEP LIVE and 3 DEFER unchanged/unmoved; DEFER "global manifest is **already
  signed** … await the C7/user gate, not a missing signature". C7 gating preserved.
- Report `work-…-amendment-s40.md:41-43` mirrors this; `:113-119` drops the stale line-33 accusation and
  cites the current reconcile memo line 19 ("The manifest IS signed … no outstanding sign-off"), which
  matches rev3 `work-p6-c5-c3-reconcile-s40.md:19`. No re-gating of 93/64/3 anywhere in the diff.
- `sha256sum plans/c3-archive-manifest.json` = `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab` (exit 0).

## 2. Verified PASS — prior review §5 (scope totals)
`prep:3117-3120` now reads "Census (labels, not rows) … 7 out-of-vocabulary labels … **16** mapped rows
… remaining **3,004** … (`review`, `work`)", with the per-label census retained. Independent parse agrees:
`scope_census {phase-specific: 16, review: 780, work: 2224}` → 16 + 3,004 = 3,020.

## 3. Verified PASS — prior review §6 named items and §7 (authorship)
- §9 (`prep:3646-3676`) is now "Procedure after execution (draft-first; nothing moves again)": draft-first
  authoring, separately reviewed validation route/fixture for historical preflight semantics, fail-closed
  executed-set reconciliation, deferred rewrites, summary emission, V1–V7 + absolute gate. **18 untracked =
  9 valid Markdown + 9 non-manifest** stated at `:3648-3651`.
- V2 (`:3706-3715`): `/tmp/opencode/c3-executed-moves.tsv` and the evidence-set==manifest claim are gone;
  authoritative per-file evidence 3,011 tracked + 18 plain adds; 9 summary-only artifacts reconciled
  fail-closed; "No claim that the summary JSON is a per-operation TSV".
- V4 (`:3724-3731`) and §9 item 4 defer the 68 R1/R2/R3 rows and preserve R4 row 69 at
  `plans/phase3-linux-targets.md:320`; §13 (`:3792-3811`) blockers and §14 (`:3818-3821`) match.
- §11 (`:3759-3762`) labels `OK=132 WARN=0 FAIL=86` a historical pre-move capture; absolute
  `FAIL=0 WARN=0` acceptance kept (`:3753-3758`). Draft-first, append-only flat summary (§12), and
  acceptance only after C6 + green strict gate (§13 item 5) are intact.
- Execution-plan row 11 (`:90`) now requires verification against per-file evidence + absolute gate instead
  of "refs still resolve"; dated supersession note `:94-100`; §4 C3 file set `:171` cites the executed set.
- Report `:3` = "author: developer 49142bfb (replacement for c01f0e2f)"; §10 handoff (`:129-138`) is signed
  49142bfb with executable evidence. Prior §7 change satisfied.

## 4. Required change A — §7 deferral rationale is factually inverted; executed-set rewrite evidence is never regenerated
`prep:3491-3494` states: "**All 69 rewrites target files in the now-closed executed archive set** … (the
archived files keep their pre-rewrite links)". This is false and contradicts both the prior review ("All 69
source files remain live") and reconcile memo rev3 §4 ("68/68 live, 0 archived"). Probe (exit 0):
```
rewrite_source_files_live 69 archived_counterparts 0 total 69   # validator.parse_rewrite_rows + fs
EXISTS plans/e6-acceptance-checklist.md   ABSENT plans/archive/e6-acceptance-checklist.md
EXISTS plans/phase3-linux-targets.md      (R4 row 69 typo still present at :320)
EXISTS plans/phase6-docs-consolidation-plan.md  (R3 row 68 source, live)
```
The 69 rewrite rows sit in the frozen-160 universe (93 held / 64 keep-live / 3 DEFER), 0/160 of which
executed — the opposite of the amended sentence. The deferral *decision* (68 deferred, R4 preserved) is
correct and consistently wired; the rationale is inverted. Fix the sentence to state the targets are live
files that never moved, and land prior-review §6 item 3's "regenerate any rewrite evidence needed by the
actual executed set": no step or reference in prep/§9/§10 regenerates the executed-set link/rewrite
inventory (`rg -n regenerat plans/phase6-c5-prep-s23.md` → only `:3826`, a provenance pointer). The 3,020
executed files moved with pre-rewrite links and contribute live findings (e.g.
`plans/c5-link-baseline-s40.json` live-only `plans/archive/work-p6-merge-map-check-j-s26.md`; memo rev3 §5
live re-measure `OK=608 WARN=0 FAIL=400`), so C6/C7 source-side remediation needs that regenerated inventory
named explicitly, not only the historical 69-row table.

## 5. Required change B — V5/§11 still bind post-execution verification to a nonexistent pre-move `/tmp` JSON
`prep:3733-3736` (V5) still commands: "Compare the pre-move JSON (`/tmp/opencode/c5-pre.json`) with the
post-move JSON", §9 item 6 (`:3675-3676`) requires running V1–V7, and §11 (`:3768-3769`) says "After the
gate passes, V5 still runs". Probe: `ABSENT /tmp/opencode/c5-pre.json` (also absent under
`/home/node/tmp/opencode/`); `validator.v5_link_failure_identity` hard-requires `pre_json`. This is the same
stale pre-execution `/tmp/opencode/...` binding class that required change 3.2 removed from V2, and it makes
the post-execution V1–V7 run fail closed on a missing input. Re-point V5's pre baseline at dated durable
artifacts — signed-manifest `acceptance.link_baseline` (`OK=594 WARN=0 FAIL=392`) and/or
`plans/c5-link-baseline-s40.json` (`OK=595 WARN=0 FAIL=392`, captured 2026-12-20T09:37Z, kept distinct per
review r3 §5) — or at the separately reviewed fixture from §9 item 2, and align §11's V5 sentence.

## 6. Commands, UTC, exit codes (this review)
| Command | UTC | rc | Result |
|---|---|---:|---|
| `import validator; parse_frozen_c3/parse_c1_rows/parse_protected/parse_rewrite_rows` + fs/sha/line joins | 16:14:00→16:14:01Z | 0 | 3,020 rows, IDs contiguous, unique pairs 3,020 = 3,011 `yes/—` + 9 `no/??`; C1=4; protected=94; rewrites=69 (57/10/1/1); sources absent & destinations present; sha 3,020/3,020; lines 3,020/3,020; validator sha `dd53cb10…6632` |
| isolated suite `/home/node/tmp/opencode/review-c5-amendment-r2-iso.gwveDn/tests/run_tests.py` (copy of `plans/phase6-c5-validator/`, `nearest_parent_git=none`, validator hash matches) | 16:14:00→16:14:02Z | 0 | **Total: 94 Passed: 94 Failed: 0 — All tests PASSED** |
| `git diff --check` (full and scoped to the two governing files) | 16:14Z, re-run 16:16:01Z | 0 | clean |
| rewrite-file fs probe; `/tmp/opencode/c5-pre.json` existence probe; `git show e6e42d8 --name-status -M` census | 16:14–16:16Z | 0 | 69 live / 0 archived; pre-json ABSENT; 3,011 R100 + 18 archive adds (9 md / 6 txt / 2 py / 1 malformed), 59 non-archive adds |
| `sha256sum` prep / execution-plan / report | 16:16:01Z | 0 | `677f045e…f891`, `75319578…a573` (match report §7 after-hashes), report `8ec5878e…9495` |

Scope: tracked diffs attributable to this amendment are exactly `plans/phase6-c5-prep-s23.md` and
`plans/phase6-execution-plan.md`, plus the untracked report — the 3 allowed paths. Pre-existing shared-tree
modifications (`decisions.md`, `status.md`, `phase5-results/*`, scratch/untracked files) were present for the
prior review and are not attributed to this amendment.

## 7. Non-blocking observations
- `prep:49` still quotes the raw hold label `(strict-link-acceptance-pending-signature)` without the stale-
  snapshot qualifier; §2.2 explains it, but "(stale snapshot label, see §2.2)" would prevent misreading.
- Execution-plan §1e `:69` retains "(so the 49 phase-plan references still resolve)" / "so existing links are
  not broken"; row 11 was fixed as required, but the same assurance could be qualified here too.

## Final decision
**CHANGES_REQUESTED.** Signature language, 16/3,004 totals, §9/V2/V4/§11/§13/§14 restructuring, row-11
wording, R4 preservation, and 49142bfb authorship are all verified, with 3,020 parsed rows and a 94/94
isolated suite. Correct the inverted §7 deferral rationale and name the executed-set rewrite-inventory
regeneration (change A), and replace V5/§11's nonexistent `/tmp/opencode/c5-pre.json` binding with dated
durable baselines or the reviewed fixture (change B). No other changes required.
