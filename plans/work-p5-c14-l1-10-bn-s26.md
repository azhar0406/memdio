# P5-C14-L1-10-BN-S26 — L1-10 of `c14-phase4-schema-fixture.json`

**Task:** quote lines 1-10 verbatim of `phase5-results/c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | 9,403 B |
| Lines | `wc -l` = 275 LFs; `awk NR` = 276 — the last line has **no** trailing newline |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| Validity | parses with `json.load` (valid JSON) |

## L1-10 (verbatim)

```
{
  "criterion": 14,
  "plan": "plans/phase5-exit-criteria.md",
  "cli_subcommand_check": {
    "invocation": "python memdio-rs/bench/run_repeats.py --help",
    "has_aggregate_subcommand": false,
    "options_listed": [
      "--host",
      "--workload",
      "--rounds",
```

Indentation is 2-6 spaces by nesting depth. L10 is cut mid-array by request (the range ends at L10); the file itself is valid JSON.

## Result

L1-10 quoted above: the JSON object opening with `criterion: 14` and `plan`, then the start of `cli_subcommand_check` (invocation, `has_aggregate_subcommand: false`, and the first three listed options). File: 9,403 B, SHA-256 `8828a0f0…efcb`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-10-bn-s26.md` | created (this report) |
