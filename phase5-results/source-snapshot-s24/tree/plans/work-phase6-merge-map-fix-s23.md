# Phase 6 Merge Map Live-Tree Correction — Session 23

## Scope and safety

Updated only `plans/phase6-docs-merge-map.md`; created this report. Read-only inputs included the live C3 prep, current execution plan, current file tree, current archive stub, and Markdown references. No file was moved or deleted; `plans/phase6-execution-plan.md` was not edited. No git-mutating command was run.

## Findings and correction

- C3 prep's 2026-12-16 dated list contains 203 candidates, but the current tree has additional `plans/*.md` files. The corrected map captures a current explicit per-path snapshot rather than presenting the old list as current. Its candidate set uses the prep's 12-file live set and filename-preserving leaf moves to `plans/archive/`.
- `plans/archive/CONSOLIDATION-SUMMARY.md` exists as an untracked stub. The map now identifies this exact path as the C5-owned target; it does not use the obsolete `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` path. C5 must append to the existing stub rather than overwrite it.
- The relative-link audit found more than the C3 prep's resolving `../` links: after simulating the candidate moves, 68 link destinations across 10 moved files need path updates. The appended map enumerates each source file/line and old/new Markdown destination, separately identifies the broken phase3 typo, and notes one inbound link in a live file.
- Owner boundaries match the execution plan's disjoint chunk sets: C3 owns its `plans/README.md`, explicitly listed leaf-moved files, and reference rewrites inside those moved files as part of preparing/moving them; C4's D5-only edit remains disjoint; C5 owns only the reference manifest and existing summary stub. The one inbound rewrite in `plans/phase6-docs-consolidation-plan.md` is flagged as unassigned because that live file is outside the current C3 and C5 sets and C4's defined stale-claim scope does not explicitly cover link repair. Execution must not edit it until the plan owner resolves the gap.

## Checks

- Re-read live execution-plan chunk definitions; no overlapping C3/C4/C5 ownership was introduced.
- Captured exact current candidate names, link lines, targets, archive stub presence, and file counts read-only.
- Final checks to record after the map appendix is generated: `git diff --check -- plans/phase6-docs-merge-map.md`; `git status --short -- plans/phase6-docs-merge-map.md plans/work-phase6-merge-map-fix-s23.md plans/phase6-execution-plan.md`; confirm no execution-plan change and no moves/deletes.
