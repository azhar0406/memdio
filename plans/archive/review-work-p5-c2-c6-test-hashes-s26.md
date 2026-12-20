# Review — P5 C2/C6 test evidence hashes (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct the claimed s26 C2 live rerun and citation (`plans/work-p5-c2-c6-test-hashes-s26.md:26`). The cited `plans/work-p5-c2-parity-facts-s26.md:5–9` explicitly says it ran no tests or cargo; it discusses an s25 run and review rerun. Cite an actual s26 execution if available, otherwise describe the recorded s25 corroboration accurately.
2. Qualify the C6 index conclusion (`:28,33`). The index's PENDING row names 16 matrix evidence files, not the differently named local evidence file. The latter supports the local-only criterion and should be indexed, but its presence alone does not show that the 16 expected matrix files exist or that their pending status is wrong. Distinguish criterion status from matrix-artifact status.
3. Bound the final C2 provenance inference (`:22,32,38`). Its post-capture mtime and absence from the final manifest are consistent with later creation but do not prove it, nor establish historical integrity. Say that its current digest is unpinned by the cited manifest and avoid an unqualified claim about every possible snapshot.

## Verified

The four top-level evidence files, sizes, SHA-256 values, final-manifest membership and last-commit claims match. The three recorded C2 summaries and C6 evidence header and result agree with the report. No tests, builds or benchmarks were run; no source or Git state was changed.
