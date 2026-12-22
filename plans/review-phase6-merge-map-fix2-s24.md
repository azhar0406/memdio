# Review — Phase 6 merge-map fix2, session 24

**Verdict: CHANGES_REQUESTED.** The reported deliverable is for a different task and does not fix the requested merge map.

## Required changes

1. The supplied `plans/phase6-c2-vote-prep-fix-s24.md:1–8` is explicitly a C2 vote-preparation revision, not the requested merge-map fix. Update the actual target `plans/phase6-docs-merge-map.md`: its line 7 still promises an authoritative §5, but it ends at §4. Add the complete reviewed per-path C3 inventory, exact reference/link rewrites, chunk ownership and explicit unresolved gaps. Reconcile or remove historical wildcard move instructions so they are not actionable.
2. Resolve the conflicting C5 summary path with the governing plan and an authorized owner; preserve the existing untracked `plans/archive/CONSOLIDATION-SUMMARY.md` and make all operative target/check instructions consistent. The current map still uses `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` at lines 38 and 292, while `plans/phase6-execution-plan.md:175–176` gives the flat path and `:92,140` gives the phase0 path. Do not assume either ambiguity is already approved.
3. Explicitly preserve D-006 move-not-delete semantics, distinguish historical root-artifact moves from new filename-preserving C3 leaf moves, and require review/approval of exact candidate and rewrite sets before execution.
4. Reconcile the dirty `plans/phase6-execution-plan.md` diff with the prior report's claim it was not edited by that worker: establish attribution and scope without altering or reverting concurrent work, and accurately document unrelated changes. Verify the finished map and record the actual evidence.

## Verified

`git diff --stat` shows only a two-line change in the map; its promised §5 remains absent and its old commands and phase0 summary check remain. The reported C2 document addresses a different review. No source edits, Git mutations or benchmarks were performed in this review.
