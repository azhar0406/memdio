# REVIEW — work-p5-c9-criteria-exact-ae-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Location :13:** line 13 is criterion 9. Exact.
- **Character / byte length:** 580 characters, 582 bytes excluding LF, 583 including LF, exactly 1 em dash (U+2014) at character position **420**, net +2 bytes. Every figure, including the position, is exact.
- **Verbatim quote:** the quoted line is byte-identical to the live line 13.
- **Source identity:** 6,116 B / 29 L, sha256 prefix `3f72eb3b780c0008`, tracked-clean. Exact.
- **Evidence identity:** `phase5-results/c9-no-tolerance-grep.txt` = 720 B / 13 L / sha prefix `a3e5cb74`. Exact.

## Required change
1. **The evidence line numbers are wrong.** The report says "L9 is the empty grep output ... and L7 is `Exit code: 0`". Live: the exit line is **L11** (`Exit code: 0 (expected: inverted grep found no matches)`) and the empty match set is **L13** (`(no output - empty match set)`); L7-9 are the scope note. Correct the citations to L11 and L13.

## Why changes
The criterion quote and every byte figure are exact, but two cited line numbers for the evidence file do not point at what they claim.
