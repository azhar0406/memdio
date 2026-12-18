# P5-INDEX-C9-ROW-S26 Verification Report

**Task:** Compare the `INDEX.md` row for Criterion 9 against live C9 evidence identity and report mismatches.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## 1. INDEX Row Analysis
The row for Criterion 9 was extracted from `phase5-results/INDEX.md` (line 19):
- **Criterion**: 9 | No numeric tolerance
- **Expected File**: `c9-no-tolerance-grep.txt`
- **Status**: **PRESENT, NOT ACCEPTANCE-GRADE**
- **Notes**: "Untracked; its command (`grep -r -v ... plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed."

## 2. Live Evidence Identity
The expected file `phase5-results/c9-no-tolerance-grep.txt` was verified live.

| Property | Live Value |
| :--- | :--- |
| **Path** | `phase5-results/c9-no-tolerance-grep.txt` |
| **Size** | 720 bytes |
| **Line Count** | 13 lines |
| **SHA-256** | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |

## 3. Mismatch Analysis
The verification identified the following discrepancies between the `INDEX.md` row and the live state:

- **Existence**: The file exists, matching the **PRESENT** status.
- **Tracking Status**: `INDEX.md` states the file is "Untracked". However, `git ls-files` confirms that `phase5-results/c9-no-tolerance-grep.txt` is **tracked**.
- **Command/Sourcing**: The la-report (`plans/work-p5-c9-evidence-sha-s26.md`) and live file content verify that the command recorded in the file is indeed the correct criterion-9 grep (inverted `!`, correct file set). The `INDEX.md` note claiming the command is "not the criterion-9 grep" is therefore **stale** or refers to an older version of the file.

## Conclusion
The `INDEX.md` row for Criterion 9 is **partially inaccurate**. While the file is present, the notes claiming the file is "Untracked" and has the "wrong file set" are incorrect relative to the current live state. The file is tracked and contains the correct criterion-9 command.
