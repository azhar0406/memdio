# Review — Phase 6 C1 execution-plan draft (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct §5.1's snapshot failure accounting. It claims 86 failures in each of three snapshot layers, totaling 258. A fresh live checker scan gives 359 FAILs total: 101 live and 258 across snapshot copies, but current containment is 86 in `source-snapshot-s24/tree`, 86 in `source-snapshot-final-s24/tree`, and 86 in the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree` layer. The draft's wording names `source-snapshot-s24/tree/plans`, `source-snapshot-final-s24/tree/plans`, and “nested s24-inside-final” in a way that does not precisely identify the three actual roots; make the paths and grouping unambiguous. Also the plan says “88 unique missing targets (mostly never-tracked `.cao-tasks/...` paths plus one typo)”: the number 88 reproduces when deduplicating resolved targets, but specify that scope; repeated findings occur across snapshot copies.
2. Fix the §5.1 assertion that scanned-file counts grew by 13 between approved verify and this draft (2,331→2,344) while targets remained 890. Current live tree reflects concurrent changes, but the stated approved verification report records 337 files, not 2,331. Reconcile this table's historical values with the cited approved report (`plans/review-work-p6-c1-current-checker-state-verify-s24.md`) and the contemporaneous verification artifact; do not describe the 2,331 baseline as the approved verify unless supported by evidence.

## Verification notes

The four source files, paths, line counts, full SHA-256 values, and Git blob IDs in §2.1 match live files and index entries. `docs/history/` currently contains exactly those four files; `docs/README.md` and `legacy-plans/` are absent; `docs/` is clean and the frozen release directory is present and clean. The current all-status scan reproduces 890 relative targets, 531 OK, 0 WARN, 359 FAIL, and zero hits for the moved names or `docs/history`; strict exits 2. Current README and six proposed target facts, C1 scope, and the checklist approval / warning to follow §D controls also reproduce. Capture-time differences are acknowledged as time-scoped. Review was read-only apart from this verdict file.
