# Cross-host parity summary

- schema: postfix-parity-crosshost-v1
- generated_utc: 2026-12-12T12:21:08Z
- allow_missing: true
- inputs:
  - mac: /Users/azhar/Documents/E-Drive/Projects/memdio/phase4-results/mac/results/short/postfix-parity-mac.json sha256=3cdbbfa5725666982cdfb4a05e926af7d4dfb3c7979281f70391f60e3cc4e757
  - a37: MISSING (unreadable (FileNotFoundError: [Errno 2] No such file or directory: '/tmp/nonexistent-a37-short.json'); --allow-missing)
- hosts shown as MISSING: a37

## Workload: short

| host | n_rounds | median speedup | per-round speedups | stability | parity verdict |
|---|---:|---:|---:|---|---|
| mac | 5 | 0.976531 | [0.959086, 0.966254, 0.973762, 0.978442, 0.976531] | STABLE | PASS |
| a37 | MISSING | MISSING | MISSING | MISSING | MISSING |


## Cross-host (mac vs a37)

- cross-host policy: run_repeats.cross_host_ratio — refused: cross-host ratios are out of scope (protocol §6.4): refusing to divide host None by host None; speedup is within one (host, workload) cell only

| workload | mac median | a37 median | ratio (mac/a37) | judgement |
|---|---:|---:|---:|---|
| short | 0.976531 | n/a | n/a | undefined: a median is absent (host file missing or no valid rounds); not a claim (protocol §6.4) |

- The ratio above is a descriptive statistic over copied median speedups; it is never a claim and never enters a verdict (protocol §6.4, `plans/phase4-bench-parity.md` §4 clause 2). decision_grade: mac=True, a37=False.
