# Review — P6 C3 archive pairing audit (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the census methodology and exact-pair counts** (`plans/work-p6-c3-archive-pairing-audit-s24.md:9–21,65–67`). The asserted 178 exact pairs and 172/209 exact orphans are not supported by the fix3 exact-stem rule. At the cited HEAD `f206b1b`, the tracked old-filter set alone has 873 files and already contains 132 exact pairs, 219 orphan reviews and 249 orphan works. Adding the reported five untracked files cannot produce 178 exact pairs (each additional file can add at most one pair). The superseded census script uses substring matching and substring orphan tests (`plans/work-p6-c3-census-script-s24.md:83–92`), and its review explicitly rejects that logic (`plans/review-work-p6-c3-census-script-s24.md:7–9`). Re-run or cite the fix3 exact census, include command/script identity, timestamp, HEAD, precise scope and tracked/untracked/ignored breakdown; label historical counts time-bound, not current. The 12-name exclusion result is a census superset, not an identified archive-candidate set, and includes protected or in-flight files; do not call all 878 files candidates.

2. **Fix the nine-file pairing classifications** (`:25–41`). Eight names do not have a `review-` or `work-` prefix, so they are neither orphan reviews nor members of the exact-prefix pairing inventory; only `review-phase3-ci-matrix-analysis-20261212.md` is an orphan review in the live scope. Report the eight as non-pair-category historical leads and retain their individual disposition/reference checks and C7 hold.

3. **Retain the full control-file prerequisite** (`:50–56`). The approved-and-executed reference-update plan, as well as a reviewed replacement, must precede control reclassification, not merely be approved before moving (`plans/phase6-c3-execution-plan-draft-s24.md:122–135`; `plans/work-p6-c3-prep-final-recheck-fix3-s24.md:335–340`). State these ordering requirements explicitly.

## Verified

- The nine named files exist and have no immediate-child archive basename collisions at review time; their existence and lack of collision do not authorize moves. `release-cut-workflow.md` is a C7 sibling input requiring owner review. C3 remains blocked without separately reviewed, signed candidate dispositions and execution authorization.
- A read-only run of the fix3 embedded census at 2026-12-17T11:34:36Z, HEAD `e1b9066`, returned 895 files in the 12-name live-exclusion scope, 889 tracked, 6 untracked, 0 ignored, 132 exact pairs, 224 orphan reviews, 266 orphan works, and 0 archive collisions. Concurrent work continues, so counts are point-in-time, not a future baseline.
- Pairing requires explicit disposition and reference handling, not automatic joint movement; glob/filter-generated moves, unapproved content edits, and collision workarounds are prohibited in the draft. The draft is not itself execution authorization.

No source, evidence or Git state was modified; no benchmark was run.
