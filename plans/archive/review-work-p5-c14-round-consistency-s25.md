# REVIEW — work-p5-c14-round-consistency-s25.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only against the live tree (HEAD e1b9066, branch phase5-parity). No source, plan or evidence files edited; this review file is the only write.

## Verified correct

- **HEAD/branch:** `e1b9066`, `phase5-parity` — confirmed.
- **Evidence record** `phase5-results/c14-phase4-schema-fixture.json` (9,403 B): `criterion: 14`, `overall: PASS`, 4 fixtures each with 7 PASS checks and verdict PASS, `cli_subcommand_check` verdict PASS. Confirmed.
- **Scope / 24 files:** 4 aggregates + 20 round docs (5 per aggregate, r01–r05). All exist; each round doc has `rounds_total: 5`, `valid: true`. Confirmed.
- **Aggregate artifacts vs rounds:** each aggregate lists exactly its 5 round docs (roles r01–r05); every recorded `bytes` and `sha256` matches the file on disk (20/20 hashes OK, 0 mismatches, 0 missing). Confirmed.
- **`round_files` vs actual:** basenames identical for all four aggregates (field at `workloads.<wl>.round_files`). Confirmed.
- **Per-round speedups vs aggregate:** each round's `gate_snapshot.codec.speedup` equals `workloads.<wl>.speedup.per_round`; median of the five equals `median_of_rounds`. Confirmed, and all four medians match the plan's listed values exactly:
  - mac2/short `0.9710127329896368`, mac2/long `0.9700022028564146`, a37/short `1.2577068955445934`, a37/long `0.9385577780568831`.
- **Shared provenance:** round `harness` block equals the aggregate's; `gate_artifact` and `seed` match the aggregate workload entry. Confirmed.
- **decision_grade:** mac2 aggregates `true`, a37 `false`. Confirmed.
- **Round exit/gate:** `exit_code: 1`, `gate_snapshot.gate.passed: false`, `valid: true`. Confirmed.

## Required changes

1. **`claim_eligible` is wrong.** The Limits section says "The round docs carry `exit_code: 1` and `gate_snapshot.gate.passed: false` … while `valid: true` and `claim_eligible: true`." None of the 20 round docs contain `claim_eligible` (0/20). The field exists only in the aggregates. Re-attribute `claim_eligible` to the aggregate documents, or drop it from the round-doc sentence.

2. **Older `mac/` tree count is wrong.** Line 21 says the older `phase4-results/mac/` tree holds "4 aggregates + 20 round docs". Live count is 4 aggregates and **15** round docs (`postfix-timing-*` files). Correct the number (or justify the count if 20 was intended by a different glob).

## Minor

- Field names used in the narrative (`median_of_rounds`, `per_round`) are correct but live under `workloads.<wl>.speedup.*`; noting the full path would make the checks reproducible.
