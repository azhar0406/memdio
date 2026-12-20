# REVIEW — work-p5-c14-round-speedups-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Central claim re-verified independently (all hold)
- **5/5 per-round speedups from raw mean_ms:** for each r01-r05, `python.mean_ms / rust.mean_ms` equals the round doc's `gate_snapshot.codec.speedup` AND the aggregate `speedup.per_round[i]` exactly (no tolerance): 1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382. Exact.
- **Aggregate arrays:** `codec.speedup_per_round` == `speedup.per_round` (identical list, round order). Exact.
- **Median of rounds:** `statistics.median(derived)` = 0.9710127329896368 = `median_of_rounds` = r03 (the 3rd sorted value; sorted list as quoted). Exact.
- **Distinct statistic:** `speedup.median` = 0.9751053389721112 = `python.median_ms / rust.median_ms` (median-of-medians), correctly distinguished from the per-round median. Exact.
- **Stability:** recomputed `|median - median_of_rounds| / median` = 0.004197091143802525, matching. Exact.
- **Record integrity:** each round artifact's `bytes` field (4522/4519/4521/4516/4520) matches live size and its `sha256` matches live (5/5). Exact.

## Note
- The artifact size field is named `bytes` (not `size`); the report cites the values correctly.

## Required changes
None. The per-round derivation, both aggregate arrays, the median-of-rounds, the median-of-medians distinction and the artifact hashes all reproduce exactly.
