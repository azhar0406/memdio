# P5-C14-MEDIAN-RECHECK-S26 Report

**Task:** Recompute the 4 aggregate median speedups from round files read-only.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Method
Extracted the `gate_snapshot.codec.speedup` value from the five round files (`r01`–`r05`) within each of the four aggregate result directories. The median was computed by sorting the five values and taking the middle element.

## Recomputed Medians

| Aggregate | Per-Round Speedups (Sorted) | Computed Median |
| :--- | :--- | :--- |
| **mac2 / short** | `0.9697, 0.9708, 0.9710, 0.9850, 1.0045` | **0.9710127329896368** |
| **mac2 / long** | `0.9683, 0.9686, 0.9700, 0.9733, 0.9814` | **0.9700022028564146** |
| **a37 / short** | `1.0440, 1.2426, 1.2577, 1.3368, 2.6043` | **1.2577068955445934** |
| **a37 / long** | `0.6798, 0.7540, 0.9386, 1.1770, 1.3443` | **0.9385577780568831** |

## Conclusion
The recomputed medians are:
- mac2 short: `0.9710127329896368`
- mac2 long: `0.9700022028564146`
- a37 short: `1.2577068955445934`
- a37 long: `0.9385577780568831`

These values exactly match the `median_of_rounds` constants identified in the aggregate JSONs (`postfix-parity-mac.json` and `postfix-parity-a37.json`).
