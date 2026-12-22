# P5 C14 round consistency — s25

**Task:** verify the 24 C14 fixture JSON files parse and match the evidence aggregates; record result.
**Mode:** READ-ONLY. Only this file was written: no fixture, round doc, evidence file, source or Git change; no benchmark.
**HEAD:** `e1b9066` · branch `phase5-parity`.

## Scope

The 24 fixture JSON files are the four aggregate `postfix-parity-*.json` files plus their 20
`postfix-timing-*-r*.json` round documents (5 per aggregate), as listed in
`phase5-results/c14-phase4-schema-fixture.json` and in the s24 manifest
(`plans/work-p5-c14-live-fixture-manifest-s24.md`):

| Aggregate | Round docs |
|---|---|
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `postfix-timing-mac-short-r01..r05` |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `postfix-timing-mac-long-r01..r05` |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `postfix-timing-a37-short-r01..r05` |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `postfix-timing-a37-long-r01..r05` |

(An older `phase4-results/mac/` tree also holds 4 aggregates + 20 round docs; it is not part of the
C14 fixture set, which references `mac2`.)

## Checks run (Python, read-only)

1. **Parsing:** all 24 files (and the 9,403 B evidence record) load as JSON. **0 parse failures.**
2. **Counts:** 4 aggregates + 20 round docs = 24; every aggregate directory holds exactly 5 round
   docs (`r01`–`r05`, `rounds_total: 5`, `valid: true` in each).
3. **Aggregate `artifacts` vs round docs:** each aggregate lists exactly its 5 round docs as roles
   `r01`–`r05`, and each listed file's recorded `bytes` and `sha256` match the file on disk.
   **0 size/hash mismatches, 0 missing.**
4. **Aggregate `round_files` vs actual files:** identical basenames for all four aggregates.
5. **Per-round speedups vs aggregate:** each round doc's `gate_snapshot.codec.speedup` equals the
   corresponding aggregate `speedup.per_round` entry, and the median of the five round values
   equals the aggregate `median_of_rounds`:
   - mac2/short: median `0.9710127329896368`
   - mac2/long: median `0.9700022028564146`
   - a37/short: median `1.2577068955445934`
   - a37/long: median `0.9385577780568831`
6. **Shared provenance:** round doc `harness` block equals the aggregate's; `gate_artifact` and
   `seed` match the aggregate workload entry.
7. **Evidence record:** `phase5-results/c14-phase4-schema-fixture.json` (`criterion: 14`,
   `overall: PASS`) has 4 fixtures, each with 7 PASS checks and fixture verdict PASS; `cli_subcommand_check`
   PASS. Every listed aggregate path exists and every listed round doc exists.

## Result

**PASS.** All 24 fixture JSON files parse, and each matches its evidence aggregate by count,
file list, size, sha256, per-round speedup sequence and median. No mismatch was found.

## Limits (recorded, not failures)

- This is identity/consistency verification, not a re-execution of the benchmark; the aggregates
  were not regenerated.
- The round docs carry `exit_code: 1` and `gate_snapshot.gate.passed: false` (the frozen gate's
  `required_speedup` 1.3 was not met), while `valid: true` and `claim_eligible: true`. The
  aggregates are consistent with their rounds; this check does not assess the speedup claim.
- The `a37` aggregates have `decision_grade: false`; the `mac2` ones `true`. Recorded as-is.
- Counts and hashes are a point-in-time observation of the shared worktree.
