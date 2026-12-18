# REVIEW — work-p5-c14-rounds-verify-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)

- **24 in-scope fixture paths:** the evidence record lists exactly 24 paths (4 aggregates + 20 round docs), all existing. Evidence record is 9,403 B; all parse as JSON (0 failures).
- **Check 2:** each of the 4 aggregate dirs has r01–r05; all 20 round docs have `rounds_total=5`, `valid=true`.
- **Check 3:** all 4 aggregates list roles r01–r05; recorded `bytes`/`sha256` match disk (5/5 per aggregate).
- **Check 4:** `workloads.<wl>.round_files` basenames match actual files for all 4.
- **Check 5:** round `gate_snapshot.codec.speedup` sequences equal `workloads.<wl>.speedup.per_round` in order, and the median equals `median_of_rounds`. The four quoted constants reproduce exactly: 0.9710127329896368 / 0.9700022028564146 / 1.2577068955445934 / 0.9385577780568831.
- **Check 6:** round `harness` equals the aggregate's for all 20 rounds.
- **Check 7:** `criterion: 14`, `overall: PASS`, 4 fixtures × 7 PASS checks, `cli_subcommand_check` PASS.
- **Limits row:** all rounds `exit_code=1`, `gate_snapshot.gate.passed=false`, `gate_snapshot.required_speedup=1.3`, `valid=true`; `workloads.<wl>.claim_eligible=true`; `decision_grade` true for mac2, false for a37. Confirmed.
- **The one reported discrepancy is correct:** `phase4-results/mac/` holds exactly 2 aggregate JSONs (`results/{short,long}/postfix-parity-mac.json`) and 15 `postfix-timing-*.json` round docs — not the "4 aggregates + 20 round docs" in the s25 Scope parenthetical. (My scan of `postfix-parity*` returns 4 files, but 2 are `postfix-parity-summary.md`, not aggregates.) The developer correctly scopes this as non-load-bearing.
- **Path clarifications** (required_speedup at `gate_snapshot.required_speedup`, claim_eligible on the aggregate workload) are accurate.

## Required changes

None. All seven checks, the PASS result, the Limits statements, and the single discrepancy finding reproduce against the live fixture JSONs.
