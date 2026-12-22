# P5-C14 Aggregate JSON Verify (s26)

**Task:** Verify the 4 C14 aggregate JSON median constants and their `per_round` keys, read-only.
**Mode:** Read-only. No fixture, round doc, evidence, source or plan file edited; no Git mutation;
no benchmark. Only this report written.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

## Scope
The four C14 aggregate JSONs (5 round docs each, `r01`–`r05`):

| Aggregate | Path |
|---|---|
| mac2 / short | `phase4-results/mac2/results/short/postfix-parity-mac.json` |
| mac2 / long | `phase4-results/mac2/results/long/postfix-parity-mac.json` |
| a37 / short | `phase4-results/a37/results/short/postfix-parity-a37.json` |
| a37 / long | `phase4-results/a37/results/long/postfix-parity-a37.json` |

Two things verified per aggregate:
1. **Median constant** — `workloads/<sub>/speedup/median_of_rounds` equals `statistics.median` of the
   five `per_round` speedups.
2. **`per_round` key** — the `per_round` array (and the equivalent `codec/speedup_per_round`) equals the
   five round docs' `gate_snapshot.codec.speedup` values, in order.

## Method (read-only)
Parse each aggregate; read `workloads/<sub>/speedup/per_round`,
`workloads/<sub>/codec/speedup_per_round`, `workloads/<sub>/speedup/median_of_rounds`, and
`workloads/<sub>/codec/speedup_median` (the *median-of-medians*, reported separately). Load the five
referenced round docs from the aggregate's own directory and read each `gate_snapshot.codec.speedup`.
Recompute `statistics.median(per_round)` and compare. No subprocess benchmark, no toolchain.

## Results

### mac2 / short
- `median_of_rounds` = `0.9710127329896368`; `statistics.median(per_round)` = `0.9710127329896368` ✓
- `per_round` = `[1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382]`
- round-doc `codec.speedup` (r01–r05) = identical sequence ✓ (`per_round` == `codec/speedup_per_round` == docs)
- median-of-medians (`codec/speedup_median`) = `0.9751053389721112` (different metric — not the constant)

### mac2 / long
- `median_of_rounds` = `0.9700022028564146`; `statistics.median(per_round)` = `0.9700022028564146` ✓
- `per_round` = `[0.9685763668033254, 0.9733057801306269, 0.9682738323980042, 0.9814263089325662, 0.9700022028564146]`
- round-doc `codec.speedup` (r01–r05) = identical sequence ✓
- median-of-medians = `0.9682738323980042`

### a37 / short
- `median_of_rounds` = `1.2577068955445934`; `statistics.median(per_round)` = `1.2577068955445934` ✓
- `per_round` = `[1.2426279367584077, 2.6042896143712047, 1.3368439902900107, 1.0440400954458298, 1.2577068955445934]`
- round-doc `codec.speedup` (r01–r05) = identical sequence ✓
- median-of-medians = `1.3368439902900107`

### a37 / long
- `median_of_rounds` = `0.9385577780568831`; `statistics.median(per_round)` = `0.9385577780568831` ✓
- `per_round` = `[0.6797733338597847, 1.1769794118978472, 0.7540246051939111, 1.3443344637590704, 0.9385577780568831]`
- round-doc `codec.speedup` (r01–r05) = identical sequence ✓
- median-of-medians = `0.7852852551383576`

## Summary table

| Aggregate | median_of_rounds | median(per_round) | per_round == docs | per == codec_per |
|---|---:|---:|:--:|:--:|
| mac2/short | 0.9710127329896368 | 0.9710127329896368 | ✓ | ✓ |
| mac2/long | 0.9700022028564146 | 0.9700022028564146 | ✓ | ✓ |
| a37/short | 1.2577068955445934 | 1.2577068955445934 | ✓ | ✓ |
| a37/long | 0.9385577780568831 | 0.9385577780568831 | ✓ | ✓ |

All four median constants equal `statistics.median(per_round)` (0 mismatches), and every aggregate's
`per_round` array matches its five round docs' `gate_snapshot.codec.speedup` in order.

## Key distinction (avoid conflation)
`median_of_rounds` is the **median of the five per-round speedups**. It is *not* the same as
`codec/speedup_median` (the **median-of-medians**), which is derived from per-round python/rust
`median_ms` pairs and differs for every aggregate (0.9751053389721112, 0.9682738323980042,
1.3368439902900107, 0.7852852551383576). This report validates the median-of-rounds constant, per the
consistency plan `plans/work-p5-c14-consistency-s26.md` §1.

## Provenance
- Round docs are git-tracked and `phase4-results` is clean (`git status --porcelain -- phase4-results`
  empty); the round-doc hashes were independently confirmed in `plans/work-p5-c14-rounddoc-hashes-s26.md`.
- Reproduces the fixture-recorded values in
  `phase5-results/c14-phase4-schema-fixture.json` and the consistency check in
  `plans/work-p5-c14-consistency-s26.md` §2.

## Verdict
All 4 aggregate JSONs verified: each `median_of_rounds` constant equals `statistics.median(per_round)`,
and each `per_round` array equals its round docs' `gate_snapshot.codec.speedup` values in order —
0 mismatches across both checks. Read-only; no fixture, evidence, source, plan or Git state modified.
