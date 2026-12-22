# P5-INDEX-C1-ROW-S26 Verification Report

**Task:** Compare the `INDEX.md` row for Criterion 1 against live C1 evidence identity and report mismatches.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. INDEX Row Analysis
The row for Criterion 1 was extracted from `phase5-results/INDEX.md` (line 11):
- **Criterion**: 1 | Golden vectors stable
- **Expected File**: `c1-goldens-check.txt`
- **Status**: **PRESENT**
- **Notes**: "Command echo + exit 0 + empty diff required. Proper evidence header (Host OS, UTC timestamp, tool versions)."

## 2. Live Evidence Identity
The expected file `phase5-results/c1-choices-check.txt` was verified live.

| Property | Live Value |
| :--- | :--- |
| **Path** | `phase5-results/c1-goldens-check.txt` |
| **Size** | 3,003 bytes |
| **Line Count** | 51 lines |
| **SHA-256** | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |

## 3. Mismatch Analysis
The verification identified the following status relative to the `INDEX.md` claim:

- **File Existence**: The file `c1-goldens-check.txt` exists, matching the **PRESENT** status in the index.
- **Sourcing Conflict**: While `INDEX.md` identifies `c1-goldens-check.txt` (3,003 B) as the record, current la-plans (e.g., `plans/work-p5-c1-approval-status-s26.md`) identify `c1-goldens-check-final-s24.txt` (5,093 B) as the final, binding evidence of record.
- **INDEX Status**: The la-report (`plans/work-p5-c1-latest-facts-s26.md`) correctly notes that the `INDEX.md` row is **stale**, as it refers to the historical original rather than the final frozen evidence.

## Conclusion
The `INDEX.md` row for Criterion 1 is technically accurate in that the named file exists, but it is **stale** because it does not reference the final, frozen evidence file `c1-goldens-check-final-s24.txt`.
