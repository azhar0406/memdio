# REVIEW - work-p5-c4-l15-24-bo-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **The quoted content:** for both files the 9 quoted lines L15-23 are byte-identical to live (the pytest-asyncio deprecation block, the blank L18, the ............ [100%] bar, 12 passed in 14.66s / 12 passed in 9.34s, --- END FULL OUTPUT ---, Exit code: 0). Exact.
- **File identity (not stated in the report):** live c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt is 2,818 B / 34 lines (sha 8787971e...) and ...USE_RUST1.txt is 2,817 B / 34 lines (sha 8d94c63b...).

## Required change
1. **The L15-24 window stops at L23: L24 (a blank line) is missing from both blocks.** The task and heading say lines 15-24 (10 lines), but each fenced block holds only 9 lines and ends at Exit code: 0. L24 is an empty line in both files; append it (an empty line before the closing fence) so the quote really covers 15-24.

## Why changes
Nine of the ten requested lines are exact, but each window is one line short.
