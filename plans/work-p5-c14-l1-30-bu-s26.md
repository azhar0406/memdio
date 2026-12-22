# P5-C14-L1-30-BU-S26 — L1-30 of `c14-phase4-schema-fixture.json`

**Task:** quote lines 1-30 verbatim of `phase5-results/c14-phase4-schema-fixture.json`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Size | 9,403 B |
| Lines | `wc -l` = 275 LFs; `awk NR` = 276 — the last line has no trailing newline |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |

## L1-30 (verbatim)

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
      "--seed",
      "--gate-dir",
      "--workdir",
      "--attestation",
      "--out",
      "--dry-run",
      "--selftest"
    ],
    "verdict": "PASS"
  },
  "fixtures": [
    {
      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",
      "round_docs": [
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",
        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"
      ],
```

No line in L1-30 is empty; two-space JSON indentation. All lines end with a single LF.

## Result

L1-30 quoted above: the fixture document header (`criterion`, `plan`), the CLI subcommand check (invocation, `has_aggregate_subcommand: false`, the 10 listed options, `verdict: PASS`), and the start of the `fixtures` array (first fixture's aggregate path and its five round docs). Whole file: 9,403 B, valid JSON, SHA-256 `8828a0f0…efcb`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l1-30-bu-s26.md` | created (this report) |
