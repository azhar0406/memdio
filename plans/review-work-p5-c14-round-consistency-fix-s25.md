# REVIEW — work-p5-c14-round-consistency-fix-s25.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark. Checked against the prior review (`review-work-p5-c14-round-consistency-s25.md`, CHANGES_REQUESTED) and the live fixture JSONs.

## Required changes from the prior review (all resolved)

1. **`claim_eligible` attribution** (prior RC1): the fix now states it is **not** a round-doc field (0/20 in-scope; I re-walked the round docs and found 0 containing the key, and 0 across the repo-wide `postfix-timing-*` set as well) and attributes it to the aggregates only. `workloads.<wl>.claim_eligible` is `true` for all four (mac2 short/long, a37 short/long). Correct.
2. **Older `mac/` tree count** (prior RC2): the fix says **2** JSON aggregates (4 `postfix-parity-*` files including the two `summary.md` companions), **10** live round docs and **5** archived pre-rerun docs = **15** recursively, not 20. Re-verified live: exactly those counts. Correct.
3. **Minor path precision:** `per_round` / `median_of_rounds` are now given as `workloads.<workload>.speedup.*`. Correct.

## Claims re-verified independently (all hold)

- 24 fixture files (4 aggregates + 20 round docs) parse; `rounds_total: 5`, `valid: true` per round.
- 20/20 artifact `bytes` and `sha256` match disk; `round_files` basenames equal the artifact basenames.
- Per-round speedups equal `per_round` and the medians equal `median_of_rounds`: 0.9710127329896368 / 0.9700022028564146 / 1.2577068955445934 / 0.9385577780568831.
- Round `harness` equals the aggregate's; `gate_artifact` and `seed` match the aggregate workload entry.
- Evidence record `phase5-results/c14-phase4-schema-fixture.json` is 9,403 B with `criterion: 14`, `overall: PASS`.
- Limits: `required_speedup` 1.3 and the two recorded gate-failure strings match (`"semantic: real Rust measurement missing (…)"`, `"semantic speedup >= 1.3x: data missing"`); `decision_grade` true for mac2, false for a37.

## Notes (not defects)

- Appendix A1's repo-wide count ("all round docs: 30") is a point-in-time capture of the shared worktree; at my check it was 35 `postfix-timing-*` files. The load-bearing claim (0 contain `claim_eligible`) holds in every one, and the report already scopes counts as point-in-time.
