# P5-C14-ROUNDDOCS-K-S26 — round docs per phase4-results cell

**Task:** count the round documents in each C14 cell under `phase4-results` and record their names.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Counts

**5 round docs per cell, 20 in total.** Each cell also holds `postfix-MANIFEST.txt`, the aggregate `postfix-parity-*.json`, `postfix-parity-summary.md` and 5 `raw-*-rNN-a1` directories; those are not round docs.

| Cell | Count |
|---|---:|
| `phase4-results/mac2/results/short` | 5 |
| `phase4-results/mac2/results/long` | 5 |
| `phase4-results/a37/results/short` | 5 |
| `phase4-results/a37/results/long` | 5 |
| **Total** | **20** |

## Names

**mac2 / short**
- `postfix-timing-mac-short-r01.json`
- `postfix-timing-mac-short-r02.json`
- `postfix-timing-mac-short-r03.json`
- `postfix-timing-mac-short-r04.json`
- `postfix-timing-mac-short-r05.json`

**mac2 / long**
- `postfix-timing-mac-long-r01.json`
- `postfix-timing-mac-long-r02.json`
- `postfix-timing-mac-long-r03.json`
- `postfix-timing-mac-long-r04.json`
- `postfix-timing-mac-long-r05.json`

**a37 / short**
- `postfix-timing-a37-short-r01.json`
- `postfix-timing-a37-short-r02.json`
- `postfix-timing-a37-short-r03.json`
- `postfix-timing-a37-short-r04.json`
- `postfix-timing-a37-short-r05.json`

**a37 / long**
- `postfix-timing-a37-long-r01.json`
- `postfix-timing-a37-long-r02.json`
- `postfix-timing-a37-long-r03.json`
- `postfix-timing-a37-long-r04.json`
- `postfix-timing-a37-long-r05.json`

Every cell has exactly rounds r01-r05, matching the 5-round design of the C14 aggregates.

## Result

20 round docs (5 per cell), named above.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-rounddocs-k-s26.md` | created (this report) |
