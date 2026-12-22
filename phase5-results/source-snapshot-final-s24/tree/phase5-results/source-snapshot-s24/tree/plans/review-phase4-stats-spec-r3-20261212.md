APPROVED

# Review — plans/phase4-stats-spec.md (Phase 4 statistics spec r3, 2026-12-12)

Reviewed against `memdio-rs/bench/run_repeats.py`, the independent
`memdio-rs/bench/stats_reference.py`, the prior review
`plans/review-phase4-stats-spec-r2-20261212.md`, and the repository contents.
Every worked example cited below was recomputed directly with
`.venv/bin/python` calling `run_repeats.median` / `quantile_type7` /
`iqr_bounds` / `speedup_median` / `speedup_per_round` / `stability` and
cross-checked against `stats_reference.py`. No benchmarks, builds, or local
benchmarks were run. Only this review file was written.

## Finding 1 (stale stability-example values) — CLOSED

The three stale values (`1.4366`, `1.4297`, `0.0048`) that were the sole
blocker in r2 are now absent from the spec body. `grep` shows they survive only
inside the change-log "before → after" description (line 3). Every occurrence of
the released numbers now reads `1.436950`, `1.430353`, `0.004591`:

- §5 speedup_median example (`:403`, `:411`)
- §6 per-round table, sorted list, median, rel_diff, and emitter JSON
  (`:447-477`)
- §7 STABLE case (`:511-513`) and its emitter JSON (`:544-548`)

Recomputation matches the spec exactly as written (6 decimals):

| Quantity | Spec value | Recomputed (run_repeats / reference) | Match |
|---|---|---|---|
| median(7 rounds) | 13.345 | 13.345 | ✓ |
| Q1 / Q3 (7 rounds) | 12.228 / 14.2285 | 12.228 / 14.2285 | ✓ |
| iqr_bounds (7 rounds) | (12.228, 14.2285) | (12.228, 14.2285) | ✓ |
| Q1 / Q3 (8 rounds w/ outlier) | 12.342 / 14.73375 | 12.342 / 14.73375 | ✓ |
| clipped_range (8 rounds) | [11.789, 18.321375] | [11.789, 18.321375] | ✓ |
| speedup_median | 1.436950 | 1.4369500636582262 | ✓ |
| speedup_per_round[0..6] | 1.430353, 1.424966, 1.429719, 1.432900, 1.442879, 1.426062, 1.436950 | identical | ✓ |
| median(speedup_per_round) | 1.430353 | 1.4303530751708429 | ✓ |
| rel_diff | 0.004591 | 0.0045909657226282 | ✓ |
| stability.status | STABLE | STABLE | ✓ |

The UNSTABLE contrived example (`:500-550`) also recomputes correctly
(speedup_median 4.0, per-round median 2.0, rel_diff 0.5, status UNSTABLE).

## Change-log entry — ACCURATE

Line 3 states the correct stale→corrected mapping (`1.4366`, `1.4297`,
`0.0048` → `1.436950`, `1.430353`, `0.004591`), attributes it to r2 finding 1,
and names the functions used (`run_repeats.median` / `quantile_type7` /
`iqr_bounds` / `speedup_median` / `stability`, cross-checked against
`stats_reference.py`). This matches the actual recomputation and the actual
edit. Accurate.

## §5 / §6 ratio-of-medians vs median-of-ratios — CONSISTENT

- §5 (`speedup_median`, `:363-417`) defines `median(py)/median(rust)` — the
  ratio of medians. Docstring/reference note: "Ratio of medians (§5.8)".
- §6 (`speedup_per_round`, `:418-477`) defines paired `py[r]/rust[r]`, and its
  median `median(speedup_per_round)` is the median of ratios, used as the
  stability cross-check. Docstring/reference note: "Per-round py[r]/rust[r]
  (§5.9)".
- §6 justification explicitly labels the two as independent estimators ("ratio
  of medians vs. median of ratios") that must agree within the 10% stability
  threshold. Consistent with `speedup_median` and `speedup_per_round` in both
  modules and with `stability()` in `stats_reference.py:147-158`.

## Other open items — none remaining

r2's only open item was finding 1 (B1). B2 was already closed in r2 and its
resolution is unchanged. Formula/emitter/citation checks from r2 remain valid;
no new discrepancies were found in the recomputation pass.

## Verdict

APPROVED. Finding 1 is fully closed, the released numbers match an independent
recomputation to 6 decimals, the change-log entry is accurate, and §5/§6 remain
consistent definitions of ratio-of-medians and median-of-ratios.
