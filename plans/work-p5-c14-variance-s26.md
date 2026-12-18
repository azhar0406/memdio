# P5-C14-VARIANCE-S26 — median speedup values re-derived from the round files

**Task:** verify the C14 median speedup values against the round files with an independent script.
**Mode:** READ-ONLY. Only this report was written. No fixture, round doc, evidence, source, plan or
decision file was edited; no Git-mutating command; no benchmark, build or test. The verification script
was a stdlib-only Python 3 heredoc that read 24 JSON files and wrote nothing.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` · HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), root `/home/node/work/memdio`.

**Verdict: all four median speedup constants reproduce exactly from the round files (Δ = 0.0), 0
mismatches.** Each `median_of_rounds` equals `statistics.median` of the five per-round ratios
`python.mean_ms / rust.mean_ms` recomputed from the raw round docs, and each per-round ratio itself
matches the round doc's stored `codec.speedup` and the aggregate's `speedup.per_round[i]`.
**Variance note:** `a37/long` is flagged **UNSTABLE** (its two aggregate medians differ by 19.5 %, over
the 10 % threshold) and on `a37` the phrase “median speedup” is ambiguous — `median_of_rounds` and the
median-of-medians (`speedup.median`) differ by 5.9 % (short) and 19.5 % (long). The four quoted
constants are the `median_of_rounds` statistic, and they are correct.

---

## 1. Claim under test and requirement basis

| Source | What it establishes |
|---|---|
| `plans/phase5-exit-criteria.md:18` | Criterion 14: verify the four committed `postfix-parity-*` aggregates directly (each with 5 round files); local-only, no benchmark host |
| `phase5-results/c14-phase4-schema-fixture.json` | Evidence record (9,403 B): `criterion: 14`, `overall: PASS`, 4 fixtures × 5 round docs × 7 checks; lists every aggregate and round path |
| `plans/work-p5-c14-measures-s26.md:21–26,48–51` | The four median constants under test (mac2/short `0.9710127329896368`, mac2/long `0.9700022028564146`, a37/short `1.2577068955445934`, a37/long `0.9385577780568831`) and the claim that each equals `median(per_round)` |
| `plans/work-p5-c14-rounds-verify-s26.md:30` | The same four constants, asserted to equal `median of 5 == median_of_rounds` |
| `plans/work-p5-c14-consistency-s26.md:13–18` | The same four values listed as “Median of rounds (aggregate)” |
| `plans/work-p5-c14-aggregates-s26.md:20–28` | Distinguishes `median_of_rounds` from the separate median-of-medians (`speedup.median` / `codec.speedup_median`) |

The four aggregate files (all tracked):

- `phase4-results/mac2/results/short/postfix-parity-mac.json`
- `phase4-results/mac2/results/long/postfix-parity-mac.json`
- `phase4-results/a37/results/short/postfix-parity-a37.json`
- `phase4-results/a37/results/long/postfix-parity-a37.json`

Each carries five round docs (`postfix-timing-<host>-<workload>-r01..r05.json`) in the same directory;
the fixture list, the aggregate's `workloads.<wl>.round_files`, and the aggregate's `artifacts` roles
`r01`–`r05` name the same five basenames in the same order (verified for all four).

## 2. Method — independent derivation

The script does **not** trust the aggregates' `per_round` arrays for the derivation. It derives each
round ratio from the round doc's raw measurements:

```
ratio_i = round_doc.gate_snapshot.codec.python.mean_ms
        / round_doc.gate_snapshot.codec.rust.mean_ms          # for i = r01..r05
median  = statistics.median([ratio_1 .. ratio_5])              # n=5 -> 3rd sorted value
compare median to aggregate.workloads.<wl>.speedup.median_of_rounds and to the plan constant
```

Full-precision floats, equality tested at `1e-12` (observed difference `0.0` in every case). All 20
round docs have `codec.python.n_ops == codec.rust.n_ops == 4`, so the mean ratio is well-defined.
Round codec blocks contain only `python`, `rust`, `speedup`, `standalone_rust_info` — they carry no
`median_ms`/`speedup_median`; those are aggregate-level statistics (medians of the round means), as the
aggregate `limitations` state.

## 3. Result — the four medians

Per-round ratios below are derived from the round docs' raw `mean_ms` (not read from `per_round`).

| Aggregate | DERIVED per-round ratios (r01→r05) | Derived median | Aggregate `median_of_rounds` | Plan constant | Δ |
|---|---|---|---:|---:|---:|---:|
| mac2 / short | `1.0044852906783306, 0.9850454912481537, 0.9710127329896368, 0.9707695245364313, 0.9697221806155382` | 0.9710127329896368 | 0.9710127329896368 | 0.9710127329896368 | **0.0** |
| mac2 / long | `0.9685763668033254, 0.9733057801306269, 0.9682738323980042, 0.9814263089325662, 0.9700022028564146` | 0.9700022028564146 | 0.9700022028564146 | 0.9700022028564146 | **0.0** |
| a37 / short | `1.2426279367584077, 2.6042896143712047, 1.3368439902900107, 1.0440400954458298, 1.2577068955445934` | 1.2577068955445934 | 1.2577068955445934 | 1.2577068955445934 | **0.0** |
| a37 / long | `0.6797733338597847, 1.1769794118978472, 0.7540246051939111, 1.3443344637590704, 0.9385577780568831` | 0.9385577780568831 | 0.9385577780568831 | 0.9385577780568831 | **0.0** |

All four match bit-for-bit (not merely within 1e-12): aggregate and plan quote the exact float the
script recomputes from the round files.

## 4. Secondary checks (all true for all four aggregates / 20 rounds)

| Check | Result |
|---|---|
| Each derived ratio == round doc `gate_snapshot.codec.speedup` | true (20/20, exact) |
| Each derived ratio == aggregate `speedup.per_round[i]`, in order | true (20/20, exact) |
| `python.total_s / rust.total_s` == `python.mean_ms / rust.mean_ms` | true (20/20, ≤1e-15) |
| Aggregate `codec.speedup_per_round` == same sequence | true (20/20, exact) |
| `codec.speedup_median_of_rounds` == derived median | true (4/4) |
| `round_files` == fixture list == artifact roles, same order | true (4/4) |
| Round doc `round` == 1..5, `valid: true`, `rounds_total: 5` | true (20/20) |

## 5. Variance analysis (why the numbers look different across statistics)

### 5.1 The aggregate `stability.rel_diff` is exactly the gap between the two medians

The aggregate records `stability: {status, rel_diff, threshold: 0.1}` (mirrored under `codec.stability`).
The script reproduced `rel_diff` exactly for all four:

```
rel_diff = |speedup.median − speedup.median_of_rounds| / speedup.median
```

| Aggregate | `median_of_rounds` (quoted constant) | `speedup.median` (median-of-medians) | rel_diff recomputed = recorded | Status at 0.1 |
|---|---:|---:|---:|---|
| mac2 / short | 0.9710127329896368 | 0.9751053389721112 | 0.004197091143802525 | STABLE |
| mac2 / long | 0.9700022028564146 | 0.9682738323980042 | 0.0017850017222193256 | STABLE |
| a37 / short | 1.2577068955445934 | 1.3368439902900107 | 0.05919695590526577 | STABLE |
| a37 / long | 0.9385577780568831 | 0.7852852551383576 | 0.19518069633374285 | **UNSTABLE** |

So `a37/long` is the one unstable aggregate: the median of round ratios and the ratio of median round
means differ by 19.5 %. The quoted constant (`0.9385577780568831`) is the `median_of_rounds` and is
correct; the same aggregate also contains `0.7852852551383576` as `speedup.median` /
`codec.speedup_median`.

### 5.2 Per-round dispersion (descriptive)

| Aggregate | min | max | range | max/min | stdev | Decision grade |
|---|---:|---:|---:|---:|---:|---|
| mac2 / short | 0.969722 | 1.004485 | 0.034763 | 1.0358 | 0.014970 | true |
| mac2 / long | 0.968274 | 0.981426 | 0.013152 | 1.0136 | 0.005469 | true |
| a37 / short | 1.044040 | 2.604290 | 1.560250 | 2.4944 | 0.628267 | false |
| a37 / long | 0.679773 | 1.344334 | 0.664561 | 1.9776 | 0.280380 | false |

The `a37` hosts are noisy: single-round ratios span 1.04×–2.60× (short) and 0.68×–1.34× (long), so the
five-point median is doing real smoothing. A `2.6042896143712047` ratio in a37/short (python mean
22.59 ms vs rust mean 8.68 ms) is the round that the median deliberately excludes. This is dispersion in
the fixture, not a mismatch.

### 5.3 Naming consequence

For `a37`, “the median speedup” is ambiguous unless the statistic is named: `median_of_rounds` is
1.2577 (short) / 0.9386 (long), while the median-of-medians is 1.3368 / 0.7853. Mac2 agrees to <0.5 %.
The plan/cited constants are all the `median_of_rounds`; any future claim that quotes “the median” for
a37 should name `median_of_rounds` explicitly, and no `≥ 1.3×` gate conclusion may rest on the
median-of-medians by itself.

## 6. Provenance (aggregates on disk at capture)

| File | Size (B) | SHA-256 |
|---|---:|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9628 | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9622 | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 9735 | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 9713 | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` |

Sizes match `work-p5-c14-measures-s26.md:64–67`; the SHA-256 values extend the 16-hex prefixes recorded
there.

## 7. Caveats

1. **Static JSON only.** No benchmark was re-run; the check verifies arithmetic consistency among the
   committed fixture files, exactly what criterion 14 authorizes. It does not re-measure runtimes.
2. **Evidence is untracked.** `phase5-results/INDEX.md:5` lists c14 among the untracked evidence files;
   the fixture files themselves are under `phase4-results/` and are tracked.
3. **Decision grade.** Both `a37` aggregates carry `decision_grade: false` (recorded as-is); mac2 are
   true. This analysis is descriptive and does not change that.
4. **Gate context.** All 20 round docs carry `exit_code: 1` and `gate_snapshot.gate.passed: false`
   (frozen gate: Rust semantic measurement missing, speedup ≥ 1.3× data missing) while `valid: true` —
   consistent with the s26 record; it does not affect the median arithmetic.
5. **Statistic semantics.** Per the aggregate `limitations`, these are medians of round means, not of
   pooled samples; `n_ops = 4` per codec per round.

## 8. Result

| Aggregate | Derived from round files | Quoted value | Match |
|---|---:|---:|:---:|
| mac2 / short | 0.9710127329896368 | 0.9710127329896368 | ✓ |
| mac2 / long | 0.9700022028564146 | 0.9700022028564146 | ✓ |
| a37 / short | 1.2577068955445934 | 1.2577068955445934 | ✓ |
| a37 / long | 0.9385577780568831 | 0.9385577780568831 | ✓ |

**4/4 confirmed at Δ = 0.0**; 20/20 per-round ratios reproduce the stored and aggregate sequences. The
only substantive observation is the variance/naming caveat: `a37/long` is UNSTABLE and a37's two
“median” statistics differ, so the statistic must be named — the quoted constants are the correct
`median_of_rounds`. Read-only respected: no file but this report was written; no Git mutation; no
benchmark.

---

*Read-only verification. All values are capture-time facts at HEAD `e1b9066` on the shared worktree.*