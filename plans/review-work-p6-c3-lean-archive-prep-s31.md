# Review — Phase 6 C3 lean-archive prep (s31)

**Reviewer:** s31 (DeepSeek V4 Pro) · **Date:** 2026-12-19 · **Mode:** read-only gate review.
**Subject:** `plans/work-p6-c3-lean-archive-prep-s31.md` (44 lines).
**Governing inputs:** `plans/phase6-c3-prep-fix-s24.md` (APPROVED prep, 587 L) and its review
`plans/review-phase6-c3-prep-fix-s24.md` (APPROVED); `plans/phase6-c3-execution-plan-draft-fix-s27.md`
(249 L, APPROVED) and its review `plans/review-phase6-c3-execution-plan-draft-fix-s27-s31.md`;
`plans/phase6-c3-latest-status-s27.md` (28 L, status summary).

**Verdict: APPROVED.**

This is a real gate review (previous reviewer produced no deliverable). The work file is **planning
only** — it proposes a bounded candidate batch and prerequisite artifact format, executes nothing,
moves/edits nothing, and keeps C3 **NOT READY / BLOCKED**. Every blocking condition, all nine
candidate dispositions, the signed-artifact prerequisite, and the verification plan were independently
verified against the live tree. C3 remains blocked, as the work correctly states.

## Live capture

| Property | Value |
|---|---|
| Root | `/home/node/work/memdio` (`git rev-parse --show-toplevel` matches) |
| Branch | `phase5-parity` |
| HEAD | `788ce2c4bcb543b22ade3d06d7262cb0febc92bd` (grew since the s31 work capture `fa1316ef4412` and the s27 review capture `211e899c…`; active worktree, consistent with documented drift) |
| `plans/` top-level `*.md` | 5,956 regular files (5,944 tracked, 12 untracked) |
| `plans/archive/` | exactly one entry: `CONSOLIDATION-SUMMARY.md` |
| `plans/README.md` | **absent** (confirmed) |

## 1. Blocking conditions (work §1, item a) — VERIFIED

The work lists five blocking conditions. Each is confirmed against governing text and live state.

1. **No signed artifact.** `decisions.md` contains no Phase 6 C3 artifact-approval decision
   (`grep -nw C3 decisions.md` returns only a Phase 5 byte-offset ruling at line 208, unrelated).
   No Phase 6 C3 candidate/artifact/manifest file exists under `plans/` (the only `*c3*manifest*`
   hits are Phase 5, `work-p5-c3-manifest-*`). Confirmed.
2. **Scale drift.** Live census is 5,956 top-level `*.md` (5,944 tracked, 12 untracked) vs the prep's
   2026-12-16 snapshot of 344 and the fix's 5,771/5,772. The work's 5,948 capture is consistent with
   continued growth. The ~5.9k-row obligation is real and correctly flagged.
3. **Strict/non-strict conflict.** Live text confirms the disagreement: Phase 6 execution plan
   `plans/phase6-execution-plan.md` requires the **non-strict** checker with `missing=0`; approved prep
   `plans/phase6-c3-prep-fix-s24.md:500-504` keeps absolute strict acceptance **blocked** until every
   failure is classified and the acceptance criterion is settled. Confirmed.
4. **No authorization.** No candidate approved, no manifest revision signed, no `git mv` authorized.
   Confirmed (no such artifact/decision exists).
5. **Pre-conditions unmet.** `plans/README.md` is absent (confirmed); the C7 dependency on
   `release-cut-workflow.md` is open (that file is itself a DEFER candidate, and its header states
   "Gate E is held"). Confirmed.

## 2. Nine candidate dispositions (work §2, item b) — VERIFIED

All nine named files were checked live with `git ls-files --error-unmatch` and `test -e`:
**all nine exist and are tracked**, and **none collides** with `plans/archive/` (whose sole entry is
`CONSOLIDATION-SUMMARY.md`). The table carries all five required columns (Source, Dest, Collision,
Refs, Disposition) for every row.

| # | Source | Live: exists/tracked/collision | Disposition | Assessment |
|---|---|---|---|---|
| 1 | `phase3-abi3-decision.md` | yes/tracked/none | ARCHIVE CANDIDATE | phase-3 complete; 99 inbound refs noted |
| 2 | `phase3-linux-targets.md` | yes/tracked/none | ARCHIVE CANDIDATE | 207 inbound refs noted |
| 3 | `phase3-wheel-matrix.md` | yes/tracked/none | ARCHIVE CANDIDATE | 254 inbound refs noted |
| 4 | `phase4-orchestration-spec.md` | yes/tracked/none | ARCHIVE CANDIDATE | 46 inbound refs noted |
| 5 | `phase4-runbook-mac.md` | yes/tracked/none | ARCHIVE CANDIDATE | 51 inbound refs noted |
| 6 | `review-phase3-ci-matrix-analysis-20261212.md` | yes/tracked/none | ARCHIVE CANDIDATE | review/work pair with `phase3-ci-matrix-analysis.md` (both live) |
| 7 | `e6-acceptance-checklist.md` | yes/tracked/none | DEFER (phase-6/C7 owner) | active phase-6 tracking (header confirms E6 acceptance) |
| 8 | `e6-verify-completion.md` | yes/tracked/none | DEFER (phase-6/C7 owner) | active phase-6 verification (header confirms) |
| 9 | `release-cut-workflow.md` | yes/tracked/none | DEFER (C7 hold) | C7 release-gating sibling (header: "Gate E is held") |

The split (6 ARCHIVE CANDIDATE for phase-complete historical artifacts, 3 DEFER for active-phase or
C7-gated) is sound: the three DEFERs are all confirmed active/gated by their own headers, and none of
the nine is a live control (`phase6-c2-rulings-brief.md` etc. are correctly out of scope). The Refs
column is a lead-level characterisation, not a full audit — appropriate, because the work is
leads-only and defers the exhaustive inbound grep to §4. Dispositions are explicitly provisional
pending the signed artifact; nothing is approved by this work. Destination is the correct flat
`plans/archive/<name>` preserving filenames (prep §1).

## 3. Signed candidate artifact prerequisite (work §3, item c) — VERIFIED

The work defines the exact artifact format required before any `git mv`, in three parts, and each
maps to the governing text:

1. **Census block (same-timestamp capture):** root, branch, HEAD, porcelain count, sorted path-set
   SHA-256 of the classified scope (immediate children of `plans/`). This matches prep §2.1
   ("Capture a stable, sorted inventory") and fix RC4 (recursive Git membership vs immediate-child
   classification scope; scope predicate must be recorded).
2. **Full inventory + per-file classification:** every row exactly one of `KEEP LIVE` /
   `ARCHIVE CANDIDATE` / `DEFER/USER-GATED`, with owner, rationale, source/destination, paired
   artifact, inbound/outbound refs, C7/other holds, content hash. This matches prep §2.5
   (":477-480": full inventory including 203 historical rows + every §2.4 addition) and fix RC1
   ("complete execution-scope inventory … per-file classifications and evidence").
3. **Exact-revision approval:** reviewer name(s), approval date, artifact content hash, and the Git
   commit checking it in. The work correctly rejects candidate-only subsets, uncommitted copies, and
   hashes outside the repo (fix RC1), and separately requires D-003 authorization for the check-in
   commit itself. Any change to artifact bytes, census path set, or classification voids approval.

The format is a strict superset of the prep/fix requirements; no gap.

## 4. Verification plan (work §4, item d) — VERIFIED

The plan has five stages, each traceable to governing text:

- **Pre-move (before signing):** re-run census at artifact timestamp; confirm nine still exist +
  tracked + no basename collision; record raw link text (not recoverable from `Finding`; fix RC2).
  Verified sound.
- **Baseline (prep 3.1):** `python3 scripts/check_relative_links.py --root .` from the verified root
  (`git rev-parse --show-toplevel`); capture counts, not just exit; anchor-only breakage invisible
  (`normalize` strips `#fragment`; fix RC2). Matches prep §3.1.
- **Scoped inbound grep (prep 3.3/fix RC2):** for each ARCHIVE CANDIDATE, grep the corpus for path
  forms; list referencing files + lines; a cross-check, not a complete audit. Matches prep §3.3 and
  fix RC2 scoped-targeted-checks limits.
- **Execute only post-signing, per signed rows:** `git mv` one leaf at a time into flat
  `plans/archive/` (filename preserved); rewrite only approved paths; identity keyed by
  `(source, occurrence, kind, target)` (fix RC2). Matches prep §3.2 mapping.
- **Post-move gate (prep 3.4):** re-run the checker; require zero newly introduced failures and no
  unexplained changed resolutions vs baseline (per-record introduced/repaired/unchanged/changed),
  not merely a fresh green run. C5 emits manifest/summary only from the executed move log (prep §2.5).
  Matches prep §3.4.

## 5. Read-only compliance — VERIFIED

The work states "no file moved, renamed, deleted or edited; no `git mv`, stage, commit or other Git
mutation." This review confirms the work file itself is the only write. The s31 execution-plan review
independently confirmed the same planning-only posture. No git mutation was performed.

## Conclusion

The work file is a well-formed planning deliverable: five blocking conditions (all verified), nine
dispositions with all required columns (all verified), a complete signed-artifact prerequisite format
(traceable to prep §2.5 and fix RC1), and a five-stage verification plan (traceable to prep §3.1–3.4
and fix RC2). It correctly keeps C3 NOT READY / BLOCKED and approves nothing for execution. No
changes required.

*Read-only review except for this review file; no build, test, benchmark, move, stage or commit was run.*
