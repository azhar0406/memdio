# P5-C14 Median-Speedup Measures Verify (s26) — FIX

**Task:** resolve the required change in `plans/review-work-p5-c14-measures-s26.md` (CHANGES_REQUESTED) against `plans/work-p5-c14-measures-s26.md` (not modified).
**Mode:** Read-only. No fixture, round doc, evidence, source or plan file edited; no Git mutation; no benchmark. Only this report was written. The mediation was recomputed from static JSON.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Corrected measurement semantics

The s26 note said "medians of **round means**" and described each `per_round` value as `python median_ms / rust median_ms`. Both are wrong. Per round doc `gate_snapshot.codec.{python,rust}.mean_ms`:

- **`per_round[i]` = python `mean_ms` / rust `mean_ms`** for round i (a ratio of means, not of medians).
- **`median_of_rounds` = median of the five per-round ratios.**
- **`speedup.median` = ratio of the separately aggregated median round means** (`median(python mean_ms) / median(rust mean_ms)`) — a different statistic, computed from median latencies, not from the ratios.

Recomputed for mac2/short from the five round docs:

```text
per-round python/rust mean ratios: 1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382
median of ratios       = 0.9710127329896368   (median_of_rounds)
median(py)/median(rst) = 0.9751053389721112   (speedup.median)
```

These match the aggregate's `median_of_rounds = 0.9710127329896368` and `median = 0.9751053389721112` exactly, and the per-round ratios equal `speedup.per_round` element for element.

## 2. The four aggregates

| Aggregate | `median_of_rounds` (median of ratios) | `speedup.median` (ratio of medians) |
|---|---:|---:|
| mac2 / short | 0.9710127329896368 | 0.9751053389721112 |
| mac2 / long | 0.9700022028564146 | 0.9682738323980042 |
| a37 / short | 1.2577068955445934 | 1.3368439902900107 |
| a37 / long | 0.9385577780568831 | 0.7852852551383576 |

The two columns differ for every aggregate, so treating `median_of_rounds` as "the median speedup" of latencies would misattribute it.

## 3. Unchanged verified facts

`statistics.median(per_round)` equals the reported `median_of_rounds` for all four aggregates (0 mismatches); all 20 round docs exist and each round doc's `gate_snapshot.codec.speedup` equals the aggregate's `speedup.per_round[i]` in order; the codec-only sequence agrees with the non-codec one; the four aggregate paths, sizes and SHA-256 prefixes (`8c3ddcdf…`, `dda42798…`, `c1ff374a…`, `150d596e…`) match the s24 evidence and the manifests. These parts of the original note stand.

## 4. Verdict

With the semantics corrected (per-round ratio of mean latencies; `median_of_rounds` = median of ratios; distinct from `speedup.median` = ratio of medians), all four constants still verify against their aggregates. The data had no mismatch; only the description was wrong.

## 5. Commands used (read-only)

```bash
python3 - <<'PY'  # load aggregate + 5 round docs; per-round python/rust mean_ms ratio; statistics.median(ratios); median(py)/median(rust)
PY
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-measures-fix-s26.md` | created (this revised report) |
