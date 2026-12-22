# Review — P5 open-reviews fresh census, s24

**Verdict: CHANGES_REQUESTED.** The verdict rows and mtimes reproduce, but the missing-review list asserts more than the filename heuristic proves and the C11 note identifies the wrong artifact.

## Required changes

1. **Correct the missing-review method and claims** (`plans/work-p5-open-reviews-fresh-census-s24.md:213–218,220–335`). A normalized filename mismatch is not proof that no review exists anywhere or that an artifact is unreviewed. At least `plans/work-p6-c4-linkgate-approved-note-s24.md` is on the list despite `plans/review-linkgate-approved-note-s24.md` (09:48:04Z, CHANGES_REQUESTED) explicitly reviewing it. Perform content-based review-target mapping and check nonstandard names/report verdicts where available; otherwise label rows “no matching filename; review status unknown.” Provide the exact reproducible matching/counting script and preserve ambiguous cases rather than treating mentions as automatically targeted reviews.
2. **Fix the C11 review lineage and stale-verdict wording** (`:337–344`). `plans/review-p5-c11-evidence-inventory-s24.md` explicitly APPROVES `plans/work-p5-c11-test-evidence-s24.md`, the same path reported absent in the earlier BLOCKED review; the claimed substitute `work-p5-c11-evidence-inventory-s24.md` does not exist. Record the time-scoped change/conflict, not a substitute. An approval covers its reviewed version; a newer artifact alone does not make it stale—distinguish uncovered successors, supersession and actual stale claims.
3. **Qualify the census as a concurrent capture** (`:3–8,10–19`). Provide the actual verdict parser/reproduction command and retain the filename scope. A single-pass glob followed by file reads is not an atomic snapshot; characterize the stated instant as a capture window with concurrent-write caveats, and mtime-based reconstructions as such rather than immutable historical proof.

## Verified

The 177 listed unique review rows, mtimes and verdicts reproduce from current bytes: 62 APPROVED, 114 CHANGES_REQUESTED and one BLOCKED. A current-mtime cutoff reproduces the same set; the missing-name list has 116 entries. No source/evidence edits, Git mutation, tests or benchmarks were performed.
