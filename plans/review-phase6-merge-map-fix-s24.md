# Review — Phase 6 merge map live-tree correction (Session 24)

**Verdict: CHANGES REQUESTED.** The target map does not yet match the claimed correction or provide enough information to verify it against the C3 prep and Phase 6 plan/D-006.

## Required changes

1. `plans/phase6-docs-merge-map.md` says its authoritative explicit C3 inventory, exact reference updates, and disjoint chunk ownership are in §5, and that §5 supersedes conflicting historical instructions. The target file has no §5 (it ends in §4). Add the promised authoritative material from the referenced C3 prep, including the complete per-path candidate list, exact link/reference rewrites, and chunk ownership/gap disposition. Until that is present, the old wildcard `find`/`git mv` procedure and old move targets remain actionable despite the warning that they are historical.
2. Reconcile all superseded instructions, not just announce their obsolescence. In particular, the old C5 target is `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`, while the work report identifies the existing live stub at `plans/archive/CONSOLIDATION-SUMMARY.md` as the C5-owned append-only target. Ensure the authoritative map and checks all name the same path and preserve the existing stub.
3. Confirm the corrected move plan remains move-not-delete under D-006 in `decisions.md`, and distinguishes already-moved D-006 root artifacts from new `plans/` leaf moves. Keep all candidate moves explicit and preserve filenames; do not imply deletion is permitted.
4. Reconcile the evidence record: `plans/work-phase6-merge-map-fix-s23.md` says the execution plan was not edited, but the current working tree has a tracked diff in `plans/phase6-execution-plan.md` (including altered inventory/counts, chunk definitions, and baseline figures). Establish whether these edits are part of this fix and correct the work record or isolate the unrelated edits before treating the map as verified. This review did not modify either plan.

## Basis

- The target map currently contains only the two-line 2026-12-17 warning at its top; there is no section 5 anywhere in the 303-line file.
- The map still contains historical C3 wildcard commands, the obsolete C5 `archive/phase0/` destination, and historical counts/checks elsewhere. The warning alone does not operationally replace these instructions.
- D-006 in `decisions.md` says superseded root artifacts were moved, not deleted. The execution plan likewise states the governing move-not-delete rule.
- The s23 work report describes the intended correction, but does not substitute for the missing executable inventory in the target map.

Read-only review of the target files and working-tree status/diffs; no source or plan file was changed. This verdict file is the only file created by this review.
