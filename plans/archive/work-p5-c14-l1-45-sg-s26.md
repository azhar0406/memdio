# P5-C14 L1–45 Quote SG (s26)

**Task:** Quote L1–45 of `phase5-results/c14-phase4-schema-fixture.json` verbatim, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-18T05:12Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

9,403 B, 275 lines, SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, Git blob `dd901da2e0b2493b88a89f1dae1aac176a555dd4`, tracked and unmodified. Pure ASCII; no trailing whitespace on L1–45.

## Lines 1–45 (verbatim)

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
      "workload": "short",
      "n_round_docs": 5,
      "checks": [
        {
          "check": "accuracy.python.status",
          "asserted": "accuracy.python.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
        {
          "check": "accuracy.rust.status",
          "asserted": "accuracy.rust.status == PASS",
          "observed": "PASS",
          "verdict": "PASS"
        },
```

## Verdict

Quoted all 45 lines exactly (programmatic check: exact ordered match against the live file; L45 is `        },`).
