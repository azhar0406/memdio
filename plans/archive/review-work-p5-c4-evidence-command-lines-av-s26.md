# REVIEW - work-p5-c4-evidence-command-lines-av-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity USE_RUST0:** 2,818 B / 34 lines, sha256 `8787971e...748b`, blob `46270b04`, tracked-clean. Exact.
- **Identity USE_RUST1:** 2,817 B / 34 lines, sha256 `8d94c63b...f246`, blob `0b56d602`, tracked-clean. Exact.
- **Both L1-L24 quotes:** byte-identical to live, including the two long warning lines, the dotted progress line and `Exit code: 0`. Exact.
- **34-line totals, L25-L34 remainder, 12 passed, exit 0, em dashes on header lines 1/4/11/13:** Exact.

## Required change
1. **The "distinguishing lines" list is incomplete.** The report says the distinguishing lines are line 1, line 8 and line 21. Live, line 2 also differs: `# Evidence file: ...USE_RUST0.txt` vs `...USE_RUST1.txt`. List line 2 as well (or drop the exhaustive enumeration and keep only the general statement).

## Why changes
All quoted content is exact, but one census claim does not reproduce against the live files.
