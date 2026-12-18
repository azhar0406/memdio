# Review — P5 C12 snapshot-copy inventory S (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the expected-version/manifest conclusion.** The copy counts and measured identities are accurate, and the final-s24 manifest does list both C12 paths. But the report concludes that the two-version layout is “expected,” “as designed,” and “not a divergence defect” without evidencing that this specific dual-version embedding was intentionally designed or accepted. The manifest proves the two entries were captured; it does not establish approval of the stale nested snapshot version. Replace the design/acceptance conclusion with the observable fact, or cite explicit authoritative evidence that approves this arrangement.

## Verified

- Exact-name enumeration outside `.git` and `.venv` finds four files: canonical + final-s24 copy (6,875 bytes, 107 lines, SHA-256 `743c2444…6fe79`), and s24 copy + nested s24 copy (10,917 bytes, 247 lines, SHA-256 `656002ca…76dc2`). All are tracked and clean.
- The final-s24 manifest lists exactly the two reported C12 paths with those respective sizes and hashes.
- The report correctly distinguishes the two byte versions and records the live canonical bytes as the final version. `memdio search` succeeded; no tests or benchmarks were run.

Only this review file was written.
