# REVIEW — work-p5-index-c10-row-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **INDEX file:** 8,095 B / 83 L, tracked. Exact. `L20`, `L41` and `L67` quoted correctly.
- **Evidence identity (§2):** `c10-no-pymc-grep.txt` = 447 B / 9 lines / sha `311b2b00...`, tracked-clean at `dfdef82`. Exact. All nine content lines match.
- **M1 (verified):** the file has tool version (`:3`), host OS (`:4`) and UTC (`:5`); the INDEX "INCOMPLETE HEADER / missing ... header" claim is false.
- **M2 (verified):** the file is tracked, so "Untracked" is false.
- **M3 (verified):** command present (`:2`), empty output (`:9`), exit 0 (`:7`); the live criterion re-run exits 0.
- **Command identity:** the criterion's proof command and `ev :2` are both 101 chars and identical.

## Required change
1. **The quoted criterion text is corrupted (§3).** It renders as "`!0. **No _PyMC framing authority remains.** ...`" - `!0.` is not in the source; `phase5-exit-criteria.md:14` begins `10. **No _PyMC framing authority remains.**`. The inner `\|` is also a literal escape inside a code span. Quote the criterion line exactly (or mark the elision explicitly), so a reader can trust the quoted spec.

## Why changes
The row comparison, the two mismatches and the severity reasoning all reproduce, but the verbatim criterion quotation is wrong at its first token, in a report whose value rests on exact quotes.
