# Review — P5 C2 bytes (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct the test-count explanation at `plans/work-p5-c2-bytes-s26.md:34–38,64–65`. The 20 standalone `#[test]` functions do not expand at runtime. Two `macro_rules!` invocations each generate 26 additional test functions at compile time (`memdio-rs/tests/byte_parity.rs:462–495,610–643`): 20 + 26 + 26 = 72 harness tests. Runtime loops perform assertions within tests rather than creating harness cases. The evidence records a historical run, not a fresh run of the current tree.
2. Bound the conclusion that no file is stale (`:65–66`): byte sizes and historical PASS markers establish existence and recorded results, not that all test inputs or the recorded run are current at HEAD. Either verify and describe the relevant input identity or omit the freshness claim.

## Verified

The evidence, test-source, golden and manifest sizes, line counts and recorded hash prefixes match. Both s24 evidence files contain 72 passing test lines and exit 0. No source or Git state was changed; no tests or benchmarks were run.
