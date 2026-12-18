# REVIEW — work-p5-c14-count-fix-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Counts (§1, §3):** the C14 spec names 4 fixtures -> 4 aggregates + 20 round docs = 24 distinct paths. Exact.
- **Bytes:** the 24 live files sum to 129,532 B (`wc -c`). Exact.
- **Presence and tracking:** 24/24 on disk, 24/24 tracked in the index, 24/24 present in the `e1b9066` tree, working tree clean for `phase4-results`; added in `27976d7` (2026-12-12T22:39:18+05:30). Exact. The prior "0 tracked / all untracked" statement was indeed wrong.
- **Invalid command #1 (§2.1):** `git ls-files --error-unmatch -q <path>` exits **129** ("unknown switch `q'"). Exact.
- **Invalid command #2 (§2.2):** `git ls-files phase4-results -- '*.json'` returns **461** paths (a pathspec union), starting with the four `docs/releases/phase0/postfix-gate-*.json`. Exact.
- **Scoped command:** `git ls-files -- 'phase4-results/**/*.json'` = **84**. Exact.
- **Aggregate sizes (§4):** 9,628 / 9,622 / 9,735 / 9,713. Exact. **Round range:** 4,516-4,567 B. Exact.
- **Per-config 6 JSON each:** each of the four `phase4-results/{mac2,a37}/results/{short,long}` directories holds exactly 6 JSON (1 aggregate + 5 rounds). Exact.

## Required changes
None. Both required changes from the prior CR (tracked, not untracked; corrected commands) are applied correctly, and every count, byte total, tracking fact and command output reproduces.
