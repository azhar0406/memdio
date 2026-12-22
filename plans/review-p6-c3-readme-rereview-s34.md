# Re-review — Phase 6 C3 draft `plans/README.md` after fix (s34)

**Verdict: APPROVED.** Mode: read-only. Only write: this file. Same reviewer `a7ac84c0` as
`plans/review-p6-c3-readme-draft-s34.md`. README is 77 lines, untracked draft. Root
`/home/node/work/memdio`, branch `phase5-parity`, HEAD `ef144c1a`.

## 1. DEFER semantics / signature order (fix 1) — PASS
- Line 18: DEFER rows "held for that separate resolution; signing this manifest alone never authorizes
  their move" — correct; `release-cut-workflow.md` does not move even after signature (line 70).
- Line 71: workflow order is now (1) refresh census/reference data → (2) gates + independent review →
  (3) user signs exact final detached hash/revision → (4) execute only if artifact + tree still match;
  later changes require refresh + renewed approval. Exact-artifact-safe. Local no-move draft kept.

## 2. Link-gate claim (fix 2) — PASS
- Lines 50-58 now distinguish (a) README-local 0-FAIL check — PASSES, from (b) overall live/archive
  gate — NOT established under this draft. KEEP LIVE FAIL examples named (work-p5-master-evidence-index-s24.md,
  phase3-linux-targets.md, phase3-wheel-matrix.md) — all three verified KEEP LIVE in manifest.
  Independent checker: work-p5-master-evidence-index-s24.md has 15 FAIL lines (matches task claim).
- Future commands (lines 62-64): full `c3_link_gate.py --mode strict` / `--mode archive-warn --manifest …`
  forms; `scripts/c3_link_gate.py` confirmed absent (pending parallel dev B), as README states.

## 3. Stale metadata / report (fix 3) — PASS
- Hard-coded "revision 1", "6003", "2765/3229/9", "7595", "579" all **removed** from README. Line 7
  and line 20 now describe counts as a refreshable draft snapshot. No volatile hard-coded counts remain.
- Developer report `plans/report-p6-c3-readme-draft-s34.md` enumerates 9 DEFER rows correctly: 3 e6/release
  (e6-acceptance-checklist, e6-verify-completion, release-cut-workflow) + 5 `phase6-c7-deferred-plan-fix*`
  (-fix-s24, -fix-s27, -fix2-s24, -fix3-s24, -fix4-s24) + base `phase6-c7-deferred-plan-s24.md`. Verified
  against manifest: exactly 9 DEFER rows match this enumeration.

## 4. README-local link validation + no-move (fix 4) — PASS
- 17 relative links; **all 17 resolve** (15 file/dir targets + 2 intra-doc anchors `#link-gate--acceptance`
  and `#classification-legend`, both match real headings). 0 broken.
- `python3 scripts/check_relative_links.py --root .` → exit=2; **0 output lines sourced from
  `plans/README.md`** ⇒ README-local 0-FAIL confirmed.
- `git status --porcelain -- plans`: 34 lines, **all `??`**; 0 non-untracked. `git diff --stat -- plans`
  empty. `plans/archive/` unchanged (only CONSOLIDATION-SUMMARY.md). `plans/README.md` = untracked new file.

All four required changes from the prior review are resolved. The draft is approved as a README-local
index; it does not approve the classifier/manifest, the overall link gate, user signature, or any move.
