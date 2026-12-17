CHANGES_REQUESTED

# Review: P4-RV-COMPOSE

Reviewed `memdio-rs/bench/compose_parity.py` and its present test module. The test module exists, so there is no missing-test-file blocker. The tool correctly exits 2 for a missing required host file, emits visible MISSING markers under `--allow-missing`, exits 3 on helper import failure, and refuses cross-host ratios with the required caution wording. Two requested contract requirements are not met: helper statistic functions are imported but not reused, and the CLI has no way to receive the four explicit per-cell files / assemble a per-cell results tree. The explicit `--generated-utc` two-run check succeeded for the short Mac input with a missing A37 input; both artifacts were byte-identical. Focused pytest could not run because pytest is not installed in this environment (`python3 -m pytest ...`: `No module named pytest`).

## Blocking findings

1. **Does not compose the four explicit per-cell paths into results/<workload>** (`memdio-rs/bench/compose_parity.py:317-319, 368-393`)
   The CLI accepts only one `--mac` and one `--a37` file and operates on that pair. It does not accept the four short/long host paths or generate a per-cell `results/<workload>/` layout. The source tree itself stores the Mac input in `phase4-results/mac/results/short/` and `.../long/`, so the requested per-cell interface cannot be exercised as specified. Add four explicit path arguments (or an equivalently explicit mapping) and compose each workload cell into `results/<workload>/`, preserving exit 2 / `--allow-missing` behavior for each required host file.

2. **Required run_repeats statistics helpers are not reused** (`memdio-rs/bench/compose_parity.py:53-60, 105-118, 208-224`)
   `median`, `iqr_bounds`, `speedup_median`, and `stability` are imported but never called. The module copies the input median, while it computes `n_rounds` from the list length; it produces no helper-derived IQR/stability summary. This fails the explicit reuse requirement and leaves imported dependencies misleading. Use the required `median` and IQR helper(s) on the intended per-round inputs and `cross_host_ratio` for refusal, while keeping copied source values unchanged; otherwise remove unused imports and revise the contract only if the requirement is changed.

## Verification evidence

Ran the module twice with `--allow-missing`, fixed `--generated-utc 2026-12-12T00:00:00Z`, short Mac input `phase4-results/mac/results/short/postfix-parity-mac.json`, and absent A37 input. Both runs exited 0 and created these identical artifacts:

- `/tmp/p4-compose-parity-run1/postfix-parity-summary.md`
- `/tmp/p4-compose-parity-run1/postfix-parity-crosshost.json`
- `/tmp/p4-compose-parity-run2/postfix-parity-summary.md`
- `/tmp/p4-compose-parity-run2/postfix-parity-crosshost.json`

Output 1 (Markdown):

```text
## Header (schema: postfix-parity-summary-v1)
- generated_utc: `2026-12-12T00:00:00Z`
- input[mac]: `/Users/azhar/Documents/E-Drive/Projects/memdio/phase4-results/mac/results/short/postfix-parity-mac.json` sha256=`3cdbbfa5725666982cdfb4a05e926af7d4dfb3c7979281f70391f60e3cc4e757`
- input[a37]: `/tmp/p4-compose-parity-missing-a37.json` sha256=`MISSING`
## Per-Workload Parity
| workload | host | n_rounds | median_speedup | per_round_speedups | stability | parity_verdict |
|---|---|---:|---:|---|---|---|
| short | mac | 5 | 0.9765309410492627 | [0.9590862053048581, 0.9662537784197637, 0.9737620129187287, 0.9784424616829726, 0.9765309410492627] | 'STABLE' | 'STABLE' |
| short | a37 | MISSING | MISSING | MISSING | MISSING | MISSING |
## Cross-Host
Cross-host ratio: not decision-grade (not controlled). Host(s) missing: a37. No ratio is computed and no cross-host parity verdict is assertable (protocol §6.4).
```

Output 2 (JSON):

```json
{
  "schema": "postfix-parity-summary-v1",
  "generated_utc": "2026-12-12T00:00:00Z",
  "inputs": {
    "mac": {
      "path": "/Users/azhar/Documents/E-Drive/Projects/memdio/phase4-results/mac/results/short/postfix-parity-mac.json",
      "sha256": "3cdbbfa5725666982cdfb4a05e926af7d4dfb3c7979281f70391f60e3cc4e757",
      "missing": false,
      "host_alias": "mac"
    },
    "a37": {
      "path": "/tmp/p4-compose-parity-missing-a37.json",
      "sha256": null,
      "missing": true,
      "host_alias": "MISSING"
    }
  },
  "workloads": ["short"],
  "cells": {
    "mac": {
      "short": {
        "host": "mac",
        "workload": "short",
        "missing": false,
        "n_rounds": 5,
        "median_speedup": 0.9765309410492627,
        "per_round_speedups": [0.9590862053048581, 0.9662537784197637, 0.9737620129187287, 0.9784424616829726, 0.9765309410492627],
        "stability": "STABLE",
        "parity_verdict": "STABLE",
        "decision_grade": true
      }
    },
    "a37": {
      "short": {
        "host": "a37",
        "workload": "short",
        "missing": true,
        "n_rounds": null,
        "median_speedup": null,
        "per_round_speedups": null,
        "stability": null,
        "parity_verdict": "NOT_DECISION_GRADE",
        "decision_grade": null
      }
    }
  },
  "cross_host": {
    "ratio": null,
    "reason": "not decision-grade / not controlled: cross-host ratios are out of scope per protocol §6.4; run_repeats.cross_host_ratio refuses any host-to-host division",
    "statement": "Cross-host ratio: not decision-grade (not controlled). Host(s) missing: a37. No ratio is computed and no cross-host parity verdict is assertable (protocol §6.4).",
    "lines": ["Cross-host ratio: not decision-grade (not controlled). Host(s) missing: a37. No ratio is computed and no cross-host parity verdict is assertable (protocol §6.4)."]
  }
}
```

Output 2 is byte-for-byte identical to output 1; identical SHA-256 hashes are `7df62e5107787223945265a088a2979a7564128142d70e43ee5f0d81ac598dfa` (Markdown) and `0c5bf0d50fe9b092f8168764993965d7ce2686c41e6122369c3faf2bd504fdea` (JSON).
