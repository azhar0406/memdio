# REVIEW — work-p5-c14-consistency-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)

- **24 files exist** (4 aggregates + 20 round docs), 0 missing.
- **Counts:** each aggregate's `workloads.<wl>.round_files` has length 5; `rounds_valid: 5` at the workload level; every round doc has `rounds_total: 5` and `valid: true`.
- **Hashes:** all 20 artifact `bytes` and `sha256` match disk (0 size, 0 sha, 0 missing); `round_files` basenames match the artifact roles.
- **Medians (4):** 0.9710127329896368 / 0.9700022028564146 / 1.2577068955445934 / 0.9385577780568831 — exact.
- **Speedups:** per-round `gate_snapshot.codec.speedup` equals `speedup.per_round` in order for all four; medians equal `median_of_rounds`.
- **Provenance:** round `harness` equals the aggregate's; `gate_artifact` and `seed` match the workload entry (mac short seed 3135440894, a37 short seed 3212015059).
- **Evidence record:** `phase5-results/c14-phase4-schema-fixture.json` is 9,403 B; `criterion: 14`, `overall: PASS`; 4 fixtures, each with 7 PASS checks and fixture verdict PASS; `cli_subcommand_check` PASS. All listed paths exist.
- **Notes:** `decision_grade` true (mac2) / false (a37); all rounds `exit_code: 1`, `gate.passed: false`, `valid: true`. Correct.
- **§5 claim_eligible correction:** the report correctly notes `claim_eligible: true` is on the aggregate workloads (confirmed live), not on the round docs.

## Minor (non-blocking)

- §1 says each aggregate has `rounds_valid: 5` without the full path; the field is at `workloads.<wl>.rounds_valid` (not top-level). The value is correct; the path would be clearer, as the prior fix noted for `per_round`/`median_of_rounds`.
