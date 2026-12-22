# P6 C1 Checker Issue List (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY synthesis.
**Purpose:** Enumerate the current state of the link checker findings, their categories (Snapshot vs Live), and the resulting impact on the C1 plan.

---

## 1. Current Link Checker State (Live Capture)

Based on `plans/work-p6-c1-current-checker-state-s24.md` (Capture: 2026-12-17T09:40:57Z):
- **Command:** `python3 scripts/check_relative_links.py --root . --strict`
- **Exit Code:** 2 (FAIL)
- **Totals:** OK=531, WARN=0, FAIL=359.
- **Scope:** 2,192 Markdown files scanned, 890 relative links found.

### 1.1 Findings Breakdown (The 359 FAILs)
The failures are distributed across four distinct tree locations:

| Location | FAILs | Category | Nature |
|---|---:|---|---|
| live `plans/` | 101 | **Live Doc Issue** | Current working tree missing targets (mostly `.cao-tasks/` and one typo). |
| `phase5-results/source-snapshot-s24/tree/plans` | 86 | **Snapshot Copy** | Historical failure identical to the original audit. |
| `phase5-results/source-snapshot-final-s24/tree/plans` | 86 | **Snapshot Copy** | Historical failure preserved in the final freeze. |
| Nested Snapshot Tree (final/s24-tree/plans) | 86 | **Snapshot Copy** | Triple-copy of the historical failure. |

**Key Fact:** Only **101 unique missing targets** (88 `.cao-tasks` paths + 1 typo `phase3-wheel极matrix.md`) are responsible for the 359 errors.

---

## 2. Open Issues and Conflicts (from `work-p6-c1-verdict-conflict-s24.md`)

The following issues prevent the "Link Checker" la-plan from being marked as complete:

| Issue | Status | Description |
|---|---|---|
| **O1: Scope Gap** | **OPEN** | fix2 cited a "broken-only" query as proof that "zero checked Markdown links" exist. It failed to prove that OK links are also absent. |
| **O2: Count Inconsistency** | **OPEN** | Fix2's "eight" mentions claim contradicts its own enumerated list; no saved scan evidence exists to resolve the arithmetic. |
| **O3: Predicate Flaw** | **OPEN** | The `grep` predicate used for counts misses brace-expanded names (e.g., `file{1..5}.md`), which are present in some lists. |
| **O4: Missing Artifacts** | **INFO** | Some corroborating parses from reviewers were not saved as durable artifacts, only as prose. |

---

## 3. Impact on C1 Plan

### 3.1 Delivery Gate (The "Strict Gate")
The C1 execution plan is **BLOCKED** by the strict link gate.
- **Requirement:** `FAIL=0 WARN=0` (Exit 0).
- **Current State:** `FAIL=359` (Exit 2).
- **Conclusion:** C1 cannot be called complete until the missing `.cao-tasks` targets are restored or the gate definition is formally re-scoped.

### 3.2 Evidence Consistency
The high number of failures in snapshot directories proves that the a-priori la-plan must distinguish between **live-working-tree failures** and **frozen-snapshot failures**. Failing to do so results in "count drift" that confuses the review process.

### 3.3 Plan Action
The la-plan must be updated to:
1. Use an **all-status** query (not just broken) to prove a zero-link state.
2.- Use **exact counts** based on a durable, time-stamped capture rather than "approximate" or "enumerated" counts.
3. Correct the **provenance of the 359 failures** to explicitly separate the triplicated snapshot copies from the live state.
