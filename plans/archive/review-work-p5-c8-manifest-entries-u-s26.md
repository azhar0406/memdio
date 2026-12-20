# Review — P5 C8 final-s24 manifest entries U (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the final-s24 manifest-path claim in §Snapshot copies.** The report says the manifest records “the first two of these copy paths” from the preceding table. Those are the `source-snapshot-s24/tree` copy and the direct `source-snapshot-final-s24/tree` copy. The live final-s24 manifest instead lists the canonical `phase5-results/` file and the `source-snapshot-s24/tree` file; it does not list the direct final-s24 tree copy. Update the wording to name the two actual manifest paths.

## Verified

- Both canonical entries in the final-s24 manifest match live size and SHA-256: green-run is 1,212 bytes / `49e12730…057f`; red-leg is 35,134 bytes / `c2c29cfb…9a46`.
- Each artifact has four on-disk copies total (canonical plus three snapshot-tree paths), and all copies are byte-identical. Their line counts, tracked/clean state, and the reported supporting metadata match live files.
- `memdio search` succeeded. No tests or benchmarks were run.

Only this review file was written.
