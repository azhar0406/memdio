# WORK — P5 C14 aggregate JSON constants vs round files (s26)

**Task:** verify the four C14 aggregate JSON constants against their round files, read-only.

**Mode:** READ-ONLY. Only this report file was written in the workspace. All checks parsed JSON and
read bytes; no fixture, round doc, evidence, source or plan file was edited; no Git-mutating
command; no benchmark or subprocess test run.

**Capture:** 2026-12-17T14:16:08Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Scope

The four aggregate fixtures and their five round docs each (`r01`–`r05`, 20 total):

| Aggregate | Path |
|---|---|
| mac2 / short | `phase4-results/mac2/results/short/postfix-parity-mac.json` |
| mac2 / long | `phase4-results/mac2/results/long/postfix-parity-mac.json` |
| a37 / short | `phase4-results/a37/results/short/postfix-parity-a37.json` |
| a37 / long | `phase4-results/a37/results/long/postfix-parity-a37.json` |

For each aggregate, `workloads.<sub>.speedup.per_round` was compared element-by-element with the
five referenced round docs' `gate_snapshot.codec.speedup`, and `statistics.median(per_round)` was
compared with the stored `median_of_rounds` constant. `codec.speedup_per_round` and the distinct
median-of-medians field were read for context. Each `artifacts[]` entry's `bytes`/`sha256` was
checked against the live round file.

## Results (exact float equality, no tolerance)

| Aggregate | `median_of_rounds` | `median(per_round)` | Equal | `per_round ==` round docs | `per_round ==` codecPer | Median-of-medians |
|---|---:|---:|:--:|:--:|:--:|---:|
| mac2/short | 0.9710127329896368 | 0.9710127329896368 | ✓ | 5/5 ✓ | ✓ | 0.9751053389721112 |
| mac2/long | 0.9700022028564146 | 0.9700022028564146 | ✓ | 5/5 ✓ | ✓ | 0.9682738323980042 |
| a37/short | 1.2577068955445934 | 1.2577068955445934 | ✓ | 5/5 ✓ | ✓ | 1.3368439902900107 |
| a37/long | 0.9385577780568831 | 0.9385577780568831 | ✓ | 5/5 ✓ | ✓ | 0.7852852551383576 |

**All four constants reproduce; zero mismatches.** The per-round sequences used:

- mac2/short: `[1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382]`
- mac2/long: `[0.9685763668033254, 0.9733057801306269, 0.9682738323980042, 0.9814263089325662, 0.9700022028564146]`
- a37/short: `[1.2426279367584077, 2.6042896143712047, 1.3368439902900107, 1.0440400954458298, 1.2577068955445934]`
- a37/long: `[0.6797733338597847, 1.1769794118978472, 0.7540246051939111, 1.3443344637590704, 0.9385577780568831]`

The `speedup.median` / `codec.speedup_median` values in the last column are a **different metric**
(median-of-medians) and correctly differ from `median_of_rounds` for all four aggregates; they were
read but not used as the constant under test.

**Artifact integrity:** all **20/20** round files exist with live size and sha256 equal to the
aggregate's `artifacts[]` records.

## Cross-checks and limits

- Results reproduce `plans/work-p5-c14-aggregates-s26.md:35–68`, `work-p5-c14-median-recheck-s26.md:13–23`,
  `work-p5-c14-measures-facts-s26.md:13–18`, and the latest verification
  `plans/work-p5-c14-aggregate-facts-s26.md:11–27`.
- `phase4-results` is git-clean (`git status --porcelain -- phase4-results` empty).
- This is a read-only JSON/bytes recomputation. No benchmark, no pytest, no regeneration, no
  criterion acceptance; nothing was modified.

## Verdict

All four C14 `median_of_rounds` constants equal `statistics.median(per_round)` of their five round
docs, every `per_round` value equals the corresponding round doc's `gate_snapshot.codec.speedup`,
and 20/20 round files match their recorded size and hash. No defect found.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-aggregate-check-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
