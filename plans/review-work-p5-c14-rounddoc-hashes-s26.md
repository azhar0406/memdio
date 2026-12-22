# REVIEW — work-p5-c14-rounddoc-hashes-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)

- **All 20 referenced round docs:** recomputed `sha256` and byte size against each aggregate's `artifacts` entries (resolved relative to `phase4-results/<host>/`). **0 size mismatches, 0 sha256 mismatches, 0 missing** (20/20).
- **Spot-checked sizes:** mac2/short r01 4,522 B, mac2/short r02 4,519 B, a37/long r05 4,563 B — all exact.
- **Git clean:** `git status --porcelain -- phase4-results` is empty; `mac2/results/short/postfix-timing-mac-short-r01.json` is tracked. Confirmed.
- **Decoy warning is accurate:** `phase4-results/mac/results/short/postfix-timing-mac-short-r01.json` (4,519 B) and `phase4-results/mac/archive-pre-rerun-20261212/postfix-timing-mac-short-r01.json` (4,525 B) exist with different sizes/hashes — basename-only comparison would indeed produce spurious mismatches.
- **"Ten" vs 20 note:** the four aggregates collectively reference 20 round docs (5 × 4); the task's "ten" undercounts. The report verifies all 20, which is the correct set.

## Required changes

None. Every hash, size, tracking flag and clean-tree claim reproduces, and the decoy warning is verified.
