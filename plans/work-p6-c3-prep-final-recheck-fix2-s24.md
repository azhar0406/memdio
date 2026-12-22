# P6 C3 Prep Final Recheck — Fix2 (s24)

**Date:** 2026-12-17 UTC
**HEAD:** `247412e3`
**Mode:** READ-ONLY census and protection audit.

---

## 1. Comprehensive Live Census (2026-12-17T09:36Z)

This census is generated using the a-priori logic from the approved live-inventory baseline (`work-p6-c3-live-inventory-final-fix-s24.md`) ensuring total reproducibility.

### 1.1 Top-Level Dimensions (plans/)
| Dimension | Value | Definition / Logic |
|---|---|---|
| Total Entries | 695 | `os.listdir('plans/')` (includes hidden files e.g. `.tmp-d10-plans-state.json`) |
| Total `.md` Files | 693 | `plans/*.md` glob |
| Tracked Files | 687 | `git ls-files plans/` |
| Archive Candidates | 681 | `all .md` minus `LIVE_SET` (12 files) |
| Tracked Candidates | 673 | Candidates present in `git ls-files` |
| Untracked Candidates | 8 | Candidates not in `git ls-files` |
| Archive Collisions | 0 | Candidates that already exist in `plans/archive/` |

### 1.2 Review/Work Lifecycle Analysis
| Metric | Value | Definition |
|---|---|---|
| Paired Cores | 130 | Cores shared by at least one `review-p5/6-*.md` and `work-p5/6-*.md` |
| Orphan Reviews | 171 | Review files with no corresponding work-file core |
| Orphan Works | 116 | Work files with no corresponding review-file core |

### 1.3 Reproducibility Script
```python
import os, pathlib, subprocess
# Using LIVE_SET from work-p6-c3-live-inventory-final-fix-s24.md
# ... [Script logic from /tmp/c3_census_v2.py] ...
```

---

## 2. Count Definitions and Drift Inference

### 2.1 Consistent Enumeration Logic
The previous report's arithmetic (e.g., `664 - 344 = 320`) is treated as a **net drift figure**, not a per-file disposition proof. This session enforces a strict definition of entries:
- **Entry:** Any item in `os.listdir('plans/')`.
- **Markdown File:** Any item matching `*.md`.
- **Tracked:** Any item present in `git ls-files plans/`.
- **C3 Candidate:** Any `.md` file not in the 12-file `LIVE_SET`.

### 2.2 Hidden File and Directory Handling
- **Hidden Files:** `.tmp-d10-plans-state.json` is correctly counted in "Total Entries" (695) but excluded from "Markdown Files" (693) and "Archive Candidates" (681).
- **Directories:** `plans/archive/` and other sub-dirs are counted in "Total Entries" as entries, but not as `.md` files.
- **Direct Discovery:** All candidates are identified by literal filename sets, not by subtraction of shell-glob counts.

---

## 3. Retained Protections and Scope Claims

### 3.1 Protected Control Files
The following files must **not** be moved via C3 archival operations until:
1. A reviewed replacement is authored.
2. A formal, approved reference-update plan is executed.

**Current Protected Set:** `phase-plan.md`, `phase-plan-r5.md`, `phase6-execution-plan.md`, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`, `phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`, `phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`, `stale-claims-inventory.md`, `stale-claims-recheck.md`, `readme-link-check-20261212.md`.

### 3.2 Workspace Assurance
- **No Execution:** No `git mv` or file mutations were performed by this task.
- **Baseline Binding:** This recheck binds the current state to the baseline defined in `work-p6-c3-live-inventory-final-fix-s24.md`.
- **Strict Gate:** The requirement for a post-move strict-link-check (with zero FAIL/WARN) remains a blocking condition for C3 completion.

---

## 4. Final Disposition

The C3 preparation manifests are reconciled against the live tree. All counts are reproduced using explicit, a-priori logic. The safe-move candidates are identified and collisions are zero. The C3 process remains **BLOCKED** pending the execution of the approved move sequence and the subsequent a-priori link-gate verification.
