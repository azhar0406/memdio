# Review — Phase 6 relative-link baseline S23

**Verdict: CHANGES_REQUESTED**

## Verified correct

- Independently ran `python3 scripts/check_relative_links.py --root . --strict`: exit **2**, **218** relative links, **OK=132 WARN=0 FAIL=86**. The live scan covered 336 Markdown files; the baseline recorded 322 and explicitly documents scan-count drift from concurrent Markdown additions, so this is not a discrepancy in the link baseline.
- Independently classified every broken finding: **A=64, B=21, C=1**. All 85 A/B findings target the vanished `.cao-tasks/20261205-phase0-resume/` tree; C is the single `phase3-wheel极matrix.md` typo.
- The detailed A/B/C tables match the live findings **row for row** by source path, line, target, and category. The seven-source rollup and all 22 distinct-target counts also match exactly.
- The frozen repoint target `docs/releases/phase0/postfix-gate-a37-short.json` exists. The typo target is absent and the proposed corrected `plans/phase3-wheel-matrix.md` exists.
- Proposed ownership is disjoint at the required file-set level: C3 owns the seven source Markdown files, C6 owns only `scripts/check_relative_links.py`, and C5 owns only `plans/reference-manifest.txt` plus `plans/archive/CONSOLIDATION-SUMMARY.md`. No path occurs in two sets, and these assignments agree with the C3 prep ownership split.

## Required changes

1. **Narrow the checker exclusion and make the strict-gate semantics unambiguous.** `plans/phase6-link-baseline-s23.md:27` and `:205` propose excluding or downgrading **every** resolved missing target under `.cao-tasks/`. That is broader than the 85 classified links and does not satisfy `plans/review-phase6-execution-plan-s23.md:12`'s requirement for a narrow skip policy: it could also hide broken links into surviving `.cao-tasks/verification/` records or future task artifacts. Limit the exclusion to the vanished `.cao-tasks/20261205-phase0-resume/` tree (or the exact enumerated unavailable targets), leaving all other `.cao-tasks/` links visible to the checker. Also choose one valid strict-mode disposition: downgrading findings to WARN cannot satisfy the stated `FAIL=0 WARN=0`, exit-0 gate, because `--strict` returns 2 for warnings. If strict exit 0 remains the target, use the narrowly scoped exclusion; otherwise change the acceptance gate explicitly.

2. **Keep the C5 move manifest's established schema.** The C5 row at `plans/phase6-link-baseline-s23.md:206` requires `plans/reference-manifest.txt` to list 86 link-classification rows with category and owner. This conflicts with `plans/phase6-c3-prep-s23.md:367-375`, which defines that file as **one line per C3 move** in the `plans/<file> -> plans/archive/<file> chunk=C3 scope=<scope> date=...` format, and `:392`, which requires those same move rows in the consolidation summary. Preserve the move-only manifest contract. Put the 86-row link audit in `plans/archive/CONSOLIDATION-SUMMARY.md` or a separate explicitly C5-owned link-audit artifact, and update the C5 verification gate accordingly.

## Assessment

The baseline is an accurate and complete response to the prior review's counting, classification, and disjoint-path ownership findings. No recount or reclassification is needed. Approval requires only the two remediation-contract corrections above; no source files were edited and no git-mutating commands were run during this review.
