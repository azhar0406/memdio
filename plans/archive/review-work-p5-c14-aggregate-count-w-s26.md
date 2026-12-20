# REVIEW — work-p5-c14-aggregate-count-w-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **10 aggregates:** a recursive walk of `phase4-results/` classifies exactly 6 `postfix-parity-<host>.json` (host) + 4 `postfix-parity-crosshost.json` (cross-host) = 10. All ten paths, sizes and sha256 prefixes match the table, and the subtotals are exact: host 6 files / 57,921 B, cross-host 4 files / 7,057 B, total 64,978 B. All mtimes 2026-12-16T12:27:45.39Z and all tracked with `git status --porcelain -- phase4-results` empty.
- **Full census:** 84 JSON files / 311,669 B by `find`-style walk; Python `glob('**/*.json')` returns 80 (dotfiles skipped) - both figures as stated. Breakdown 35 timing (158,661 B) + 35 `bench_gate` (87,296 B) + 4 sentinels (734 B) + 10 aggregates = 84 / 311,669. Exact.
- **Aggregation evidence:** each host file is `postfix-parity-v1` with 5 `artifacts[]`, `round_files[5]`, `rounds_requested`/`rounds_valid`, `status: COMPLETE`; each cross-host file is `postfix-parity-crosshost-v1` with `cells: {a37, mac}`. `decision_grade` is false for both a37 files and true for the four mac/mac2 files. Exact.
- **Generations differ:** `composed/` records `missing_hosts: ["a37"]` with the undefined-median judgement, `composed2/results/` records `missing_hosts: []` with the not-decision-grade judgement - exactly as quoted.
- **Cross-references:** `phase4-repeat-protocol.md:569,586`, `phase4-bench-parity.md:116`, `phase4-orchestration-spec.md:392` (the historical two-host four-file view), and `work-p5-phase4-rounds-i-s26.md:14-15,83,86` (84 / 311,669 B, parity 10, range 1,426-9,735 = exact min/max) all say what is quoted. Exact.

## Required changes
None. Counts, sizes, hashes, the census breakdown, schema observations and every cross-reference reproduce exactly.
