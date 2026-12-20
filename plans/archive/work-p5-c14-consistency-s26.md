# P5-C14 Fixture Consistency Verify (s26)

**Task:** Verify aggregate-versus-round counts and hashes for the C14 fixtures, read-only.
**Mode:** Read-only. No fixture, round doc, evidence, source or plan file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Scope and counts

24 fixture JSON files (4 aggregates + 20 round docs, `r01`–`r05` per aggregate) under
`phase4-results/{mac2,a37}/results/{short,long}/`: **all 24 exist**, 0 missing.
Each aggregate has `round_files` of length 5 and `rounds_valid: 5`; each round doc has `rounds_total: 5` and `valid: true`.

| Aggregate | Round docs | Median of rounds (aggregate) |
|---|---:|---:|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | 5 | 0.9710127329896368 |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | 5 | 0.9700022028564146 |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | 5 | 1.2577068955445934 |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | 5 | 0.9385577780568831 |

## 2. Hashes

For each aggregate's `artifacts` entries (roles `r01`–`r05`), the recorded `bytes` and `sha256` were recomputed from disk (paths resolved relative to `phase4-results/<host>/`, since the entries read `results/<sub>/…`): **0 size mismatches, 0 sha256 mismatches, 0 missing**. `round_files` basenames match the artifact roles for all four aggregates.

## 3. Speedups and provenance

- Each round doc's `gate_snapshot.codec.speedup` equals the aggregate `speedup.per_round` entry, in order, for all four aggregates, and `statistics.median` of the five round values equals `median_of_rounds` (values in §1). **0 mismatches.**
- Round-doc `harness` blocks equal the aggregate's; `gate_artifact` and `seed` match the workload entry (e.g. mac short seed 3135440894, a37 short seed 3212015059).

## 4. Evidence record

`phase5-results/c14-phase4-schema-fixture.json` (9,403 B) parses: `criterion: 14`, `overall: PASS`, 4 fixtures, each with 5 round docs listed and 7 checks, all PASS, fixture verdict PASS; `cli_subcommand_check` verdict PASS. Every listed aggregate and round path exists.

## 5. Notes

- `decision_grade`: `true` for mac2, `false` for a37 (recorded as-is).
- All 20 round docs carry `exit_code: 1` and `gate_snapshot.gate.passed: false` (frozen gate: semantic Rust measurement missing / speedup >= 1.3x data missing), while `valid: true`. This is a consistency check only; it does not assess the speedup claim.
- Minor wording: `claim_eligible: true` lives on the aggregate workload entries, not on the round docs (round docs have no `claim_eligible` key). The s25 statement that round docs "carry … claim_eligible: true" is imprecise, but the aggregate value is true and nothing else in the claim is wrong.

## 6. Verdict

Aggregate-versus-round counts, file lists, sizes, sha256 values, per-round speedup sequences and medians are all consistent. One imprecise wording (claim_eligible location) noted in §5; no data mismatch.
