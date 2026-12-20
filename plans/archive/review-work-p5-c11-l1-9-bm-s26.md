# REVIEW - work-p5-c11-l1-9-bm-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** phase5-results/c11-no-conditional-ecc-grep.txt = 399 B / 9 LF-terminated lines, sha256 8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e. Exact.
- **The 9 lines:** the fenced block is byte-identical to all 9 live lines. Exact.
- **L2 and L6:** L2 begins with 4 spaces and L6 is empty. Exact.
- **L9:** begins with 4 spaces and carries the only non-ASCII character in the file, the em dash U+2014. Exact.

## Required change
1. **The indent note is wrong for L8.** It says L8-9 begin with 4 spaces. Live, L8 is Output: at column 0 (no indent); only L9, the (no output - empty match set) line, begins with 4 spaces. Say L9 only, or L2 and L9.

## Why changes
The quote and identity are exact, but one window note misstates an indent.
