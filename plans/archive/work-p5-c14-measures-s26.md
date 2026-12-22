# P5-C14 Median-Speedup Measures Verify (s26)

**Task:** Verify the C14 median speedup constants against the four aggregate JSONs, read-only.
**Mode:** Read-only. No fixture, round doc, evidence, source or plan file edited; no Git mutation;
no benchmark. Only this report written.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

## 1. Claim under test

The C14 fixture-consistency record (`plans/work-p5-c14-consistency-s26.md`, §1 and §3) asserts, for
each of the four C14 aggregates, that:

- the aggregate's `median_of_rounds` constant equals `statistics.median` of the five per-round
  codec speedups, and
- each round doc's `gate_snapshot.codec.speedup` equals that aggregate's `speedup.per_round` entry,
  in order.

The four constants to verify are:

| Aggregate | Reported `median_of_rounds` |
|---|---:|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 0.9710127329896368 |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 0.9700022028564146 |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 1.2577068955445934 |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 0.9385577780568831 |

Semantics (per the aggregate's own `limitations`): these are medians of **round means**, not of
pooled samples; each `per_round` value is `python median_ms / rust median_ms` for one round.

## 2. Method (read-only)

```python
import json, statistics, os
# load each of the 4 aggregates; take w=workloads[sub]; per = w["speedup"]["per_round"]
# independently: statistics.median(per)  -> compare to w["speedup"]["median_of_rounds"]
# load the 5 round docs (same dir as the aggregate); compare
#   rd["gate_snapshot"]["codec"]["speedup"] to per[i]  in order
```

No subprocess, no compiler, no benchmark host, no fresh bench run: only reading static JSON and
computing a median over five constants.

## 3. Results

| Aggregate | Exists | `median(per_round)` (independent) | Reported `median_of_rounds` | Match | Per-round codec speedups |
|---|:---:|---:|---:|:---:|---|
| mac2 / short | yes | 0.9710127329896368 | 0.9710127329896368 | ✓ | `[1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382]` |
| mac2 / long | yes | 0.9700022028564146 | 0.9700022028564146 | ✓ | `[0.9685763668033254, 0.9733057801306269, 0.9682738323980042, 0.9814263089325662, 0.9700022028564146]` |
| a37 / short | yes | 1.2577068955445934 | 1.2577068955445934 | ✓ | `[1.2426279367584077, 2.6042896143712047, 1.3368439902900107, 1.0440400954458298, 1.2577068955445934]` |
| a37 / long | yes | 0.9385577780568831 | 0.9385577780568831 | ✓ | `[0.6797733338597847, 1.1769794118978472, 0.7540246051939111, 1.3443344637590704, 0.9385577780568831]` |

**`statistics.median(per_round)` matches the reported `median_of_rounds` for all four aggregates
(0 mismatches).** The `codec`-only `speedup_per_round` sequence agrees with the non-codec
`speedup.per_round`, so the `codec/speedup_median_of_rounds` value matches too.

### Round-doc cross-check
All 20 round docs exist, and for every aggregate each round doc's `gate_snapshot.codec.speedup`
equals the aggregate's `speedup.per_round[i]` **in order** (all four aggregates, 0 mismatches).

## 4. Provenance (aggregate files on disk at HEAD)

| File | Size (B) | SHA-256 (first 16) |
|---|---:|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9628 | `8c3ddcdff8f6e16d…` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9622 | `dda42798da1331c8…` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 9735 | `c1ff374a9706835c…` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 9713 | `150d596ec7da98aa…` |

All four aggregates are present; their paths are unchanged from the fixture spec.

## 5. Verdict

All four C14 median-speedup constants are confirmed against their aggregate JSONs: the reported
`median_of_rounds` for each of the four host/sub-loadworkloads equals an independently recomputed
`statistics.median` of the five per-round codec speedups (codec and non-codec sequences agree), and
each round doc's `codec.speedup` reproduces the aggregate's per-round sequence in order. No data
mismatch. Read-only; no fixture, evidence, source, plan or Git state was modified; no benchmark.
