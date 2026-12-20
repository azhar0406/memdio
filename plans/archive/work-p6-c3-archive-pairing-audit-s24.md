# P6 C3 Archive Pairing Audit (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY verification.
**Purpose:** Audit the pairing and protection requirements for C3 archive candidates as defined in the draft execution plan.

---

## 1. Archive Candidate Inventory Analysis (S24 Live)

Based on the latest census run (2026-12-17T10:37Z, HEAD `f206b1b`), the current tree state is as follows:

| Dimension | Value | Observation |
|---|---|---|
| Total `.md` Candidates | 878 | All `.md` files in `plans/` minus `LIVE_SET` (12 files) |
| Tracked Candidates | 873 | In `git ls-files plans/` |
| Untracked Candidates | 5 | Not in Git index |
| Archive Collisions | 0 | Zero basenames collide with `plans/archive/` |
| Review/Work Pairs | 178 | Exact stem match (`review-<stem>.md` $\leftrightarrow$ `work-<stem>.md`) |
| Orphan Reviews | 172 | No exact work-side partner |
| Orphan Works | 209 | No exact review-side partner |

---

## 2. Historical Lead Audit (The "Nine-File" Set)

The following files were identified in superseded rechecks as high-priority leads. This audit confirms their current status under the fix3 pairing and protection rules.

| Historical Name | Exist? | Partner Status | Protection / Hold |
|---|---:|---|---|
| `e6-acceptance-checklist.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `e6-verify-completion.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `phase3-abi3-decision.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `phase3-linux-targets.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `phase3-wheel-matrix.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `phase4-orchestration-spec.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `phase4-runbook-mac.md` | Yes | Orphan Review | candidate; requires review purpose/owner |
| `release-cut-workflow.md` | Yes | Orphan Review | **C7 Dependency Hold** (do not archive without C7 owner review) |
| `review-phase3-ci-matrix-analysis-20261212.md` | Yes | Orphan Review | candidate; review/work pairing requires review |

**Finding:** All nine historical leads exist and currently have zero archive collisions. However, none are authorized for movement; they remain candidates for individual per-file review.

---

## 3. Pairing and Protection Requirements

### 3.1 Exact Pairing Rule
Movement of any partner in a pair (`review-<stem>.md` $\leftrightarrow$ `work-<stem>.md`) must be handled as a a-priori unity. If one member is archived, the other's status must be explicitly resolved (e.g., archived together or documented as a surviving live reference).

### 3.2 Protected Control Files (The "Hold" Set)
The following files are strictly protected and must not be moved until a reviewed replacement is authored and a reference-update plan is approved:
- `phase6-docs-merge-map.md`
- `phase6-chunk-precheck.md`
- `phase6-user-gated-items.md`
- `phase6-c2-rulings-brief.md`
- P6 Execution/Ops/Dry-run/Readiness/C3-C6 Prep records.

### 3.3 General Constraints
- **No Globbing:** Candidates must be listed by exact path; no `*.md` or filter-based moves.
- **No Content Edits:** Move-only scope; link repairs are separate approved tasks.
- **No Filename Workarounds:** If a collision is found at execution time, the task must stop immediately.

---

## 4. Final Disposition

The current census confirms that while 878 candidates exist, **zero candidates are approved** for archival. The a-priori audit of historical leads confirms they exist and are not blocked by collisions, but they are blocked by the lack of individual signed dispositions. C3 remains **BLOCKED** pending a signed candidate artifact and formal execution authorization.
