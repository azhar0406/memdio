# REVIEW — work-p5-low-criteria-1-ac-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Location :5:** line 5 is criterion 1 (lines 1-4 are title, blank, intro, blank). Exact.
- **Line-5 byte length:** 120 bytes of content / 121 including LF, 0 non-ASCII, no trailing whitespace, ends `.**`. Exact.
- **Verbatim quote:** the fenced text is byte-identical to the live line 5.
- **Source identity:** 6,116 B, 29 newlines (30 split lines), sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, mtime 2026-12-16T12:49:57.732389Z, tracked-clean, last commit `c1ec536`. Exact.
- **Command not run:** consistent with the read-only task.

## Required change
1. **Wrong byte count for criterion 2.** The report says line 6 is "122 bytes incl. newline"; live line 6 is 122 bytes *excluding* LF and **123** including it. Correct it (or drop the parenthetical).

## Why changes
The criterion-1 deliverable is exact, but one recorded count fact about the neighbouring line is wrong, and byte counting is this task's subject.
