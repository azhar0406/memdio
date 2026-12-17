# Cross-host parity summary

- schema: postfix-parity-crosshost-v1
- generated_utc: 2026-12-12T16:44:54Z
- allow_missing: false
- inputs:
  - mac: phase4-results/mac2/results/long/postfix-parity-mac.json sha256=dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40
  - a37: phase4-results/a37/results/long/postfix-parity-a37.json sha256=150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0

## Workload: long

| host | n_rounds | median speedup | per-round speedups | stability | parity verdict |
|---|---:|---:|---:|---|---|
| mac | 5 | 0.968274 | [0.968576, 0.973306, 0.968274, 0.981426, 0.970002] | STABLE | PASS |
| a37 | 5 | 0.785285 | [0.679773, 1.17698, 0.754025, 1.34433, 0.938558] | UNSTABLE | PASS |

## Cross-host (mac vs a37)

- cross-host policy: run_repeats.cross_host_ratio — refused: cross-host ratios are out of scope (protocol §6.4): refusing to divide host None by host None; speedup is within one (host, workload) cell only

| workload | mac median | a37 median | ratio (mac/a37) | judgement |
|---|---:|---:|---:|---|
| long | 0.968274 | 0.785285 | 1.23302 | not decision-grade (a37 decision_grade=False (protocol §4.1)); descriptive only, not a claim (protocol §6.4) |

- The ratio above is a descriptive statistic over copied median speedups; it is never a claim and never enters a verdict (protocol §6.4, `plans/phase4-bench-parity.md` §4 clause 2). decision_grade: mac=True, a37=False.
