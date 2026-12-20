# Review — P5 C14 measures (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

Correct the measurement semantics at `plans/work-p5-c14-measures-s26.md:28–29`. Each round's speedup is Python `mean_ms` divided by Rust `mean_ms`, not a ratio of `median_ms` values. The reported `median_of_rounds` is the median of the five per-round speedup ratios, not the median of round mean latencies. Distinguish it from `speedup.median`, the ratio of the separately aggregated median round means. For mac2/short these are respectively `0.9710127329896368` and `0.9751053389721112`.

## Verified

All four aggregate paths, sizes, SHA-256 prefixes, per-round lists and computed medians match. All 20 fixture round documents exist and match the aggregate codec speedups in order; the codec-specific and general fields agree. The aggregate files match their recorded HEAD versions. No source or Git state was changed; no benchmarks were run.
