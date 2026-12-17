# P5-C14 Phase 4 Schema Compatibility — Session 23

Criterion 14 of `plans/phase5-exit-criteria.md`: Phase 4 schema remains compatible —
no `aggregate` CLI subcommand in `memdio-rs/bench/run_repeats.py`, and the seven
required checks PASS against all four committed `postfix-parity-v1` aggregates.

## Method

- CLI check: ran `python memdio-rs/bench/run_repeats.py --help`; confirmed the
  parser exposes only `--host/--workload/--rounds/--seed/--gate-dir/--workdir/
  --attestation/--out/--dry-run/--selftest` and that no `aggregate` subcommand
  appears. `run_repeats.aggregate` (line 628) is a pure function with no argparse
  wiring (`main()` uses flat flags only).
- Re-aggregation check: imported `run_repeats` from `memdio-rs/bench` and called
  `run_repeats.aggregate(round_docs)` with each fixture's five committed round
  docs (`postfix-timing-*.json` in the same directory), then compared the
  regenerated accuracy block byte-for-byte (dict equality) against the committed
  aggregate's accuracy block.
- Script: `/tmp/opencode/c14_check.py` (scratch; not committed). The driver only
  reads Phase 4 fixtures and writes the result JSON.

## Fixture inventory

| Aggregate | Round docs used | Workload |
|---|---|---|
| phase4-results/mac2/results/short/postfix-parity-mac.json | postfix-timing-mac-short-r01..r05.json (5) | short |
| phase4-results/mac2/results/long/postfix-parity-mac.json | postfix-timing-mac-long-r01..r05.json (5) | long |
| phase4-results/a37/results/short/postfix-parity-a37.json | postfix-timing-a37-short-r01..r05.json (5) | short |
| phase4-results/a37/results/long/postfix-parity-a37.json | postfix-timing-a37-long-r01..r05.json (5) | long |

All four aggregates carry `schema == "postfix-parity-v1"`.

## Seven required checks — asserted fields and observed values

Identical values in all four fixtures (each check == PASS for each fixture):

1. `accuracy.python.status == "PASS"` — observed `"PASS"`
2. `accuracy.rust.status == "PASS"` — observed `"PASS"`
3. `accuracy.wrong_fraction_max == 0.0` — observed `0.0`
4. `accuracy.known_divergences == []` — observed `[]`
5. `accuracy.python.decode_errors_total == 0` — observed `0`
6. `accuracy.rust.decode_errors_total == 0` — observed `0`
7. No flat `accuracy.decode_errors_total` field — observed: absent in all four
   committed accuracy blocks (field exists only nested under `python`/`rust`);
   regenerated block likewise has no flat field.
8. (check 7 of the criterion, re-aggregation) regenerated accuracy block ==
   committed accuracy block — exact dict equality in all four cases; empty diff.

## Result

- CLI subcommand check: PASS (`has_aggregate_subcommand: false`).
- All four fixtures: 8/8 recorded checks PASS each, including the re-aggregation
  equality check (`diff: {}`).
- **Overall: PASS.**

Machine-readable record: `phase5-results/c14-phase4-schema-fixture.json`
(structure: `cli_subcommand_check`, then one entry per fixture with
`aggregate_path`, `round_docs`, `n_round_docs`, per-check `asserted`/`observed`/
`verdict`, `reaggregation.invocation`/`verdict`/`diff`, and top-level `overall`).

## Scope

Only `phase5-results/c14-phase4-schema-fixture.json` and this file were created
or edited. No source edits; existing unrelated worktree changes untouched.
