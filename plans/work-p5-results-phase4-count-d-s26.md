# P5-RESULTS-PHASE4-COUNT-D-S26 — count files directly under `phase4-results`

**Task:** count the files directly under `phase4-results` and record their names.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Count

`ls -1 phase4-results` gives **14 direct entries**: **9 regular files** and **5 directories** (`a37`, `composed`, `composed2`, `mac`, `mac2`). No hidden entries.

## Names (direct children, in `ls` order)

| # | Name | Type |
|---:|---|---|
| 1 | `a37` | directory |
| 2 | `artifact-schema-check.md` | file |
| 3 | `compose-run.md` | file |
| 4 | `composed` | directory |
| 5 | `composed2` | directory |
| 6 | `final-evidence-20261212.md` | file |
| 7 | `gate-integrity.md` | file |
| 8 | `mac` | directory |
| 9 | `mac2` | directory |
| 10 | `speedup-discrepancy.md` | file |
| 11 | `stats-recompute-mac.md` | file |
| 12 | `test-suite.md` | file |
| 13 | `verification-manifest.md` | file |
| 14 | `verification.md` | file |

The five directories (`a37`, `composed`, `composed2`, `mac`, `mac2`) contain nested results; `git ls-files phase4-results` lists 153 tracked paths including those subtrees. The count requested is direct children only.

## Result

**14 direct entries: 9 files + 5 directories.**

## Files

| Path | Status |
|---|---|
| `plans/work-p5-results-phase4-count-d-s26.md` | created (this report) |
