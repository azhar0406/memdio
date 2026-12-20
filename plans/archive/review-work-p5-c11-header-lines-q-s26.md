# REVIEW — work-p5-c11-header-lines-q-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File identity (§3):** `phase5-results/c11-no-conditional-ecc-grep.txt` = 9 lines / 399 B, sha256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, tracked-clean. Exact.
- **Quoted content (§1):** L1-L5, L7-L9 reproduce byte-exactly (command, tool version, host OS, UTC, exit code, output, empty match set).
- **Tool field:** L3 `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` matches the live `grep --version` / `bash --version`. Correct.
- **Host field:** L4's `Linux 7.0.0-38-generic x86_64` is consistent with the live `uname -a`. Correct.
- **Exit field:** `grep -n 'except ImportError' memdio/core/encoder.py` exits 1 with no output, so the inverted command exits 0, as L7 records. Correct.

## Required changes
1. **The "Verbatim Header (Lines 1-12)" block omits line 6 and misstates the extent.** The file has only 9 lines, so there are no lines 10-12, and L6 is a blank line that was silently dropped from the quoted block. State that the file is 9 lines (the whole file is the header) and include L6 (or number the quoted lines so the gap is visible).

## Why changes
Sizes, hash, fields and the quoted text all reproduce, but the block is labelled verbatim for lines 1-12 while it is neither complete (L6 missing) nor 12 lines long; a reader cannot tell that from the report.
