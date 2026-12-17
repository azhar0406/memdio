# Phase 6 Consolidation Summary

This document catalogs all move decisions for Phase 6 (docs-only commit, not pushed).

## Scope

- **Source tree:** `plans/` (current phase files) and `docs/history/`, `docs/releases/phase0/`.
- **Target archive:** `plans/archive/` — leaf-move only; filenames preserved so existing `phase-plan` references still resolve.
- **Legacy consolidation:** docs moved from `docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md` to `docs/history/legacy-plans/...`.

## Moves cataloged (C3 ownership)

| # | Current | Target | Owner (chunk) |
|---|---|---|---|
| 1 | `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | C1 |
| 2 | `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | C1 |
| 3 | `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | C1 |
| 4 | `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | C1 |
| 5 | none → `docs/README.md` (new) | `docs/README.md` | C1 |
| 6 | `GEMINI.md` / banner | delete or banner as secondary pointer | C2 |
| 7 | `memdio-issues.md` keep-root or move to `docs/history/` | root or `docs/history/` | C2 |
| 8 | `README.md` L18–26 perf table | inline-source or "UNVERIFIED" banner | C2 |
| 9 | `plans/phase-plan.md` D5 row fix | file deleted per stale claim | C4 |
| 10 | `plans/review-phase-plan-r4-staleness-20261212.md:75` live count 11→8 | archived by C3, fix-or-bump | C3/C4 |
| 11 | ~90 flat `plans/*.md` | `plans/archive/` (leaf moves only, filename preserved) | C3 |

## Rename (Flag 4)

- `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` → **`plans/archive/CONSOLIDATION-SUMMARY.md`** (target location per migration-table row 13, owner C5). Create `plans/archive/` dir; file content pending dry-run draft (`phase6-consolidation-dryrun.md`); treat as leaf-move only.

## Disjoint-file rule (ownership)
No chunk writes a file owned by another:
- C2 owns root `README.md`; C1 owns `docs/README.md`; C7 owns `docs/release/` (runbook, release-state, ops, README, evidence-index, scripts/doc_drift_sweep.py).
- C4 never touches `README.md`.

## References to this summary
- Execution plan line 92: `plans/archive/CONSOLIDATION-SUMMARY.md` (was `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`).
- Dry-run line 342 & 424 list the same target path.

---

*Prepared for session 21 (Phase 6 execution plan).*
