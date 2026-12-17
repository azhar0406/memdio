# Cross-host parity summary

- schema: postfix-parity-crosshost-v1
- generated_utc: 2026-12-12T16:41:18Z
- allow_missing: false
- inputs:
  - mac: phase4-results/mac2/results/short/postfix-parity-mac.json sha256=8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5
  - a37: phase4-results/a37/results/short/postfix-parity-a37.json sha256=c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6

## Workload: short

| host | n_rounds | median speedup | per-round speedups | stability | parity verdict |
|---|---:|---:|---:|---|---|
| mac | 5 | 0.975105 | [1.00449, 0.985045, 0.971013, 0.97077, 0.969722] | STABLE | PASS |
| a37 | 5 | 1.33684 | [1.24263, 2.60429, 1.33684, 1.04404, 1.25771] | STABLE | PASS |

## Cross-host (mac vs a37)

- cross-host policy: run_repeats.cross_host_ratio — refused: cross-host ratios are out of scope (protocol §6.4): refusing to divide host None by host None; speedup is within one (host, workload) cell only

| workload | mac median | a37 median | ratio (mac/a37) | judgement |
|---|---:|---:|---:|---|
| short | 0.975105 | 1.33684 | 0.729408 | not decision-grade (a37 decision_grade=False (protocol §4.1)); descriptive only, not a claim (protocol §6.4) |

- The ratio above is a descriptive statistic over copied median speedups; it is never a claim and never enters a verdict (protocol §6.4, `plans/phase4-bench-parity.md` §4 clause 2). decision_grade: mac=True, a37=False.
