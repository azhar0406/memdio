# P5-C14-L25-60-BC-S26 — L25-60 of `c14-phase4-schema-fixture.json`

**Task:** quote lines 25-60 verbatim of `phase5-results/c14-phase4-schema-fixture.json`.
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

## L25-60 (verbatim)

```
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
        {
          "check": "accuracy.wrong_fraction_max",
          "asserted": "accuracy.wrong_fraction_max == 0.0",
          "observed": 0.0,
          "verdict": "PASS"
        },
        {
          "check": "accuracy.known_divergences",
          "asserted": "accuracy.known_divergences == []",
          "observed": [],
          "verdict": "PASS"
        },
        {
          "check": "accuracy.python.decode_errors_total",
          "asserted": "accuracy.python.decode_errors_total == 0",
```

Indentation is 6, 8, or 10 spaces. L60 is the last quoted line and is cut mid-check (the `decode_errors_total` object continues after it) because the request ends at L60.

## Result

L25-60 quoted above: the tail of the mac2/short round-doc list (r01-r05), `workload: short`, `n_round_docs: 5`, and the start of the `checks` array with four complete PASS checks (python.status, rust.status, wrong_fraction_max, known_divergences) and the opening of a fifth. File: 9,403 B, SHA-256 `8828a0f0…efcb`, valid JSON, 276 lines with an unterminated last line.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-l25-60-bc-s26.md` | created (this report) |
