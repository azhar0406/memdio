# P5-C14 Median-Speedup Measures Facts (s26)

**Task:** Verify the C14 median speedup facts in `plans/work-p5-c14-measures-s26.md` against the aggregate JSONs, read-only.
**Mode:** Read-only. No fixture, round doc, evidence, source or plan file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Facts checked

Each aggregate `workloads.<sub>.speedup` was compared with `statistics.median` of the five round docs' `gate_snapshot.codec.speedup`, and `per_round` was compared element by element.

| Aggregate | `median_of_rounds` | `statistics.median(rounds)` | Equal | `per_round` == round values |
|---|---:|:---:|:---:|:---:|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 0.9710127329896368 | 0.9710127329896368 | YES | YES (5/5) |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 0.9700022028564146 | 0.9700022028564146 | YES | YES (5/5) |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 1.2577068955445934 | 1.2577068955445934 | YES | YES (5/5) |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 0.9385577780568831 | 0.9385577780568831 | YES | YES (5/5) |

All four constants and all 20 per-round values reproduce exactly (float equality, not tolerance).

## 2. Related distinction

The `speedup` block also carries a separate `median` field (median of per-round *ratios* or pooled value computed by the tool): 0.9751053389721112, 0.9682738323980042, 1.3368439902900107, 0.7852852551383576. It differs from `median_of_rounds` in all four cases. The measures report quotes only `median_of_rounds` and describes it as the median of round means, so it stays consistent with the aggregate's `limitations` text; anyone quoting "the median speedup" must say which of the two fields they mean.

## 3. Verdict

Confirmed: all four `median_of_rounds` constants equal the median of their five round speedups, and every `per_round` entry equals the corresponding round doc value. The measures report's facts are accurate against the aggregate JSONs.
