# REVIEW — work-p5-c15-approval-status-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Evidence identity:** `phase5-results/c15-parity-doc-set-equality.txt` = 2,342 B / 41 lines, SHA-256 `5d62a968...`, git blob `2adfcc8e...`, tracked and clean; the only C15 evidence file on disk. L34 `Exit code 1: 0`, L38 `Exit code 2: 1 (...)`, L40-41 PASS verdict. Exact.
- **Criterion text (`exit :19`)** and **status PASS (local)** (`exit-table :81`): exact.
- **Census of 10 C15-scoped reviews at capture (<=14:19Z):** three APPROVED (`review-p5-c9101115-audit-s23` 04:00:57, `review-p5-c10-c11-c15-verify-fix-s24` 07:44:44, `review-work-p5-c9-c10-c15-status-fix-s24` 09:53:59) and seven CHANGES_REQUESTED. Each table row's timestamp and verdict matches live. (Five more reviews appeared after capture - expected drift.)
- **Latest verdict:** the newest pre-capture review is `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` (14:06:43, CHANGES_REQUESTED). Exact.
- **INDEX staleness (G7):** `INDEX :25` says "PRESENT, INCOMPLETE HEADER / Untracked", contradicted by the tracked, header-complete file; `exit-table :81, :224` flag it; `report-draft :126` lists the INDEX rows as wrong. Exact.

## Required change
1. **§3 line 111 tally is wrong.** It states "**4 APPROVED** and **6 CHANGES_REQUESTED**". Live count over the 10 pre-capture reviews is **3 APPROVED and 7 CHANGES_REQUESTED** - which is also what the report's own §3 table shows (3 APPROVED rows, 7 CHANGES_REQUESTED rows). Correct the sentence to 3 / 7.

## Non-blocking note
- The report is otherwise careful: it separates the criterion-evidence approval from CHANGES_REQUESTED verdicts on the reporting chain and flags the s26 fixes as unreviewed. Only the tally sentence is factually wrong.

## Why changes
The tally is a stated count that contradicts both the live file set and the report's own table; a status-consolidation report must not carry an internal count contradiction. All other load-bearing facts reproduce exactly.
