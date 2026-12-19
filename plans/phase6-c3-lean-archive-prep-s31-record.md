# Phase 6 C3 — lean-index archive prep (s31) — record

**Task:** read the three phase6-c3 plan files; do NOT move files; write
`plans/work-p6-c3-lean-archive-prep-s31.md` (<=80 lines) per ruling Q6-A
(lean index README + leaf-move archive preserving filenames) covering
(a) blocking conditions, (b) a bounded individually-dispositioned candidate
batch of the 9 historical link-audit leads, (c) the exact fresh census +
signed artifact format, (d) a verification plan. Edit only this file.

## Read inputs
- `plans/phase6-c3-latest-status-s27.md` — C3 NOT READY/BLOCKED; inventory-scale
  drift (~5.7k->~5.9k files), no signed artifact, strict/non-strict conflict.
- `plans/phase6-c3-execution-plan-draft-fix-s27.md` — fixes RC1-RC4; governing
  sources = approved prep + APPROVED review; nine §2.2 leads = leads only.
- `plans/phase6-c3-prep-fix-s24.md` — governing prep: flat leaf-move list,
  `plans/archive/`, filename preserved, git mv; durable signed artifact required.

## Live census at my capture (2026-12-18T17:46:23Z, HEAD fa1316ef4412)
- `find plans -maxdepth 1 -type f -name '*.md'` -> 5,948; git-tracked top-level
  *.md -> 5,944; `plans/README.md` absent; `plans/archive/` -> only
  CONSOLIDATION-SUMMARY.md. All nine §2 leads exist and are tracked; no basename
  collides with the archive. Grew from s27's 5,771 and the prep's 2026-12-16
  snapshot (344) — census is a moving target.

## Deliverable: plans/work-p6-c3-lean-archive-prep-s31.md (44 lines)
Sections: 0 census; 1 blocking (a); 2 candidate batch (b); 3 artifact format (c);
4 verification (d); 5 disposition.

### Candidate batch — 9 leads, per-file disposition
ARCHIVE CANDIDATE (6, phase-complete historical artifacts):
  phase3-abi3-decision.md, phase3-linux-targets.md, phase3-wheel-matrix.md,
  phase4-orchestration-spec.md, phase4-runbook-mac.md,
  review-phase3-ci-matrix-analysis-20261212.md
DEFER (3, active-phase or C7-gated):
  e6-acceptance-checklist.md, e6-verify-completion.md (active phase-6 tracking),
  release-cut-workflow.md (C7 release-gating sibling, prep §5 hold).
Live controls/HOLDs (e.g. phase6-c2-rulings-brief.md) out of scope; KEEP LIVE
reserved for them. Destination flat plans/archive/<name>, filename preserved.

### Prerequisite artifact (c)
Single checked-in, Git-versioned document at an approved path with: (1) census
block (root/branch/HEAD, git status count, sorted path-set SHA-256, scope
predicate — fix RC4); (2) full inventory + per-file classification of every row
(203 historical + §2.4 additions + later), each exactly one of
KEEP LIVE / ARCHIVE CANDIDATE / DEFER/USER-GATED with owner, rationale, source/
destination, paired artifact, refs, holds, content hash; (3) exact-revision
approval (reviewer, date, artifact hash, committing SHA). The check-in commit is
a separate D-003-authorized mutation; any change to bytes/census/classification
voids approval (fix RC1).

### Verification (d)
Pre-move census refresh + existence/tracked/collision check + raw-link capture;
baseline with the sanctioned checker from the verified root (counts, not just
exit; anchor-only breakage invisible per normalize); scoped inbound grep; execute
only post-signing per signed rows (one git mv leaf at a time, rewrite only
approved paths); post-move gate = zero newly introduced failures vs baseline; C5
emits plans/reference-manifest.txt and appends CONSOLIDATION-SUMMARY.md only from
the executed move log.

## Constraint honored
No file moved/renamed/deleted/edited; no git mv/commit; no build/test/benchmark.
Only write = plans/work-p6-c3-lean-archive-prep-s31.md (44 L <= 80). The other
`git status` entries (root README.md/decisions.md M, the docs/ legacy-plans
renames from the prior C1 task, `plans/review-phase6-c1-docs-archive-s31.md`) are
pre-existing / other-work and were left untouched.
