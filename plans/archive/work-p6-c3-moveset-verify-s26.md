# P6-C3-MOVESET-VERIFY-S26 — Historical lead sizes (and live-set sizes) re-measured live

**Task:** Verify, live and read-only, the historical lead sizes recorded in
`plans/work-p6-c3-move-set-s26.md`.
**Mode:** READ-ONLY. Only this file was written. No source, plan, decision, or evidence file
edited; no move/rename/deletion; no Git-mutating command; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. The 9 historical leads — live re-measurement

Path prefix `plans/`. All 9 exist, all 9 are Git-tracked (`git ls-files --error-unmatch` clean),
and every live size matches the document's claim **exactly** (byte-for-byte).

| # | Lead (in `plans/`) | Claimed size (B) | Live size (B) | Match | Git | Live SHA-256 (short) |
|---|---|---:|---:|---|---|---|
| 1 | `e6-acceptance-checklist.md` | 9,758 | 9,758 | ✓ | T | `aeafc29ad492…` |
| 2 | `e6-verify-completion.md` | 15,172 | 15,172 | ✓ | T | `98d9bd185830…` |
| 3 | `phase3-abi3-decision.md` | 22,008 | 22,008 | ✓ | T | `c2556350562f…` |
| 4 | `phase3-linux-targets.md` | 24,432 | 24,432 | ✓ | T | `e9ca134b5346…` |
| 5 | `phase3-wheel-matrix.md` | 11,426 | 11,426 | ✓ | T | `feb8f81f231d…` |
| 6 | `phase4-orchestration-spec.md` | 32,121 | 32,121 | ✓ | T | `ee31bc31a1fe…` |
| 7 | `phase4-runbook-mac.md` | 25,892 | 25,892 | ✓ | T | `d1e716cc1cbf…` |
| 8 | `release-cut-workflow.md` | 12,448 | 12,448 | ✓ | T | `297ae3d601f4…` |
| 9 | `review-phase3-ci-matrix-analysis-20261212.md` | 3,619 | 3,619 | ✓ | T | `667559a91cd7…` |

- **9 / 9 present**, **9 / 9 tracked**, **0 size drift**, **0 missing**, **0 untracked**.
- 9-lead total: **156,876 B**.
- SHA-256 short prefixes all match the document's `SHA-256 (short)` column.

## 2. The 12 live-set files — live re-measurement (for completeness)

Same method, same result: all 12 present, all 12 tracked, all sizes match the document exactly.

| # | Live-set file (in `plans/`) | Claimed (B) | Live (B) | Match | Git |
|---|---|---:|---:|---|---|
| 1 | `phase-plan.md` | 13,200 | 13,200 | ✓ | T |
| 2 | `phase-plan-r5.md` | 54,803 | 54,803 | ✓ | T |
| 3 | `phase6-execution-plan.md` | 22,875 | 22,875 | ✓ | T |
| 4 | `phase6-docs-consolidation-plan.md` | 22,873 | 22,873 | ✓ | T |
| 5 | `phase6-ops-docs.md` | 32,963 | 32,963 | ✓ | T |
| 6 | `phase6-dryrun-path-audit.md` | 10,067 | 10,067 | ✓ | T |
| 7 | `phase6-readiness-s23.md` | 25,712 | 25,712 | ✓ | T |
| 8 | `phase6-c2-rulings-brief.md` | 11,316 | 11,316 | ✓ | T |
| 9 | `phase6-c3-prep-s23.md` | 22,601 | 22,601 | ✓ | T |
| 10 | `stale-claims-inventory.md` | 19,496 | 19,496 | ✓ | T |
| 11 | `stale-claims-recheck.md` | 19,995 | 19,995 | ✓ | T |
| 12 | `readme-link-check-20261212.md` | 4,200 | 4,200 | ✓ | T |

12-lead total: **260,101 B**.

## 3. Verdict

The document's **historical lead sizes are all confirmed live** (9/9 byte-exact, 9/9 tracked,
0 drift), and, for completeness, the 12 live-set sizes are also all confirmed (12/12 byte-exact,
12/12 tracked). No path is missing, misnamed, or untracked, and every recorded SHA-256 short
prefix reproduces. These are capture-time re-measurements on the shared worktree and are not an
approval of any move.

*Read-only. No move, rename or deletion was performed; no Git-mutating command was run; no test,
build, or benchmark was executed.*