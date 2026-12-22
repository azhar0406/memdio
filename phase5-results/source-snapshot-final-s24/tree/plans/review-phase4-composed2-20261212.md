# Review — four-cell cross-host composition (phase4-results/composed2)

**Verdict: APPROVED**

Reviewed `phase4-results/composed2/results/{short,long}/postfix-parity-crosshost.json` and
`postfix-parity-summary.md` (4 files). All checks below were re-verified independently.

## 1. Four inputs present with matching sha256 — PASS

| input | cited sha256 (summary.md) | actual file sha256 | match |
|---|---|---|---|
| mac:short | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | same | ✓ |
| a37:short | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | same | ✓ |
| mac:long | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | same | ✓ |
| a37:long | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | same | ✓ |

Both crosshost JSONs: `allow_missing=false`, every cell `present=true`.

## 2. Zero MISSING — PASS

`grep -rIn MISSING phase4-results/composed2/` → no matches; both `missing_hosts: []`.

## 3. Every cell parity PASS — PASS

| cell | median_speedup | stability | parity_verdict |
|---|---|---|---|
| mac short | 0.9751053389721112 | STABLE | PASS |
| a37 short | 1.3368439902900107 | STABLE | PASS |
| mac long | 0.9682738323980042 | STABLE | PASS |
| a37 long | 0.7852852551383576 | UNSTABLE | PASS |

(a37 long is UNSTABLE with `rel_diff=0.195` — correctly copied from the a37 parity file, and
harmless because a37 is non-decision-grade; the parity verdict PASS refers to the cell's
Python/Rust parity, not speedup stability.)

## 4. Cross-host ratio refused per protocol §6.4, a37 decision_grade=False — PASS

Both workloads' `cross_host.policy`:
- `imported_from = "run_repeats.cross_host_ratio"`
- `is_claim = false`
- `refusal = "cross-host ratios are out of scope (protocol §6.4): refusing to divide host None
  by host None; speedup is within one (host, workload) cell only"`
- judgement = "not decision-grade (a37 decision_grade=False (protocol §4.1)); descriptive only,
  not a claim (protocol §6.4)"

`decision_grade`: mac=True, a37=False in both summary.md files and both cell blocks.

## 5. No re-derivation contradicting the cell files — PASS

- `median_speedup` in composed2 equals each cell's `postfix-parity-{host}.json` `speedup_median`
  bit-for-bit (mac short 0.9751053389721112, a37 short 1.3368439902900107, mac long
  0.9682738323980042, a37 long 0.7852852551383576).
- `derived.speedup_median_via_run_repeats == median_speedup` in every cell (helpers, not a
  re-implementation), and `derived.stability_check` equals the cell parity `stability.status`
  (mac short/long STABLE, a37 short STABLE, a37 long UNSTABLE).

## 6. Independent median recomputation — PASS

Recomputed from raw timing JSONs (median of per-round `mean_ms`, ratio of medians):
- a37 short: recomputed `1.3368439902900107` == composed `1.3368439902900107` ✓
- mac long: recomputed `0.9682738323980042` == composed `0.9682738323980042` ✓

## Conclusion

The four-cell composition is complete and correct: all four inputs cited with matching
sha256, zero MISSING, every cell parity PASS, the cross-host ratio refused per protocol §6.4
with a37 marked non-decision-grade, and no derived value contradicts its source cell parity
file. APPROVED.
