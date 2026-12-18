# REVIEW - work-p5-low-criteria-14-aq-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Location :18:** criterion 14 is line 18 of `plans/phase5-exit-criteria.md` (L17 = criterion 13, L19 = criterion 15). Exact.
- **Criterion 14 exact text:** the first fenced block is byte-identical to live (1,346 bytes, bold and backticks included). Exact.
- **Criterion 14 line in the full list:** identical to live except the bold markers are dropped.
- **Seven checks, fixture paths:** each listed check matches the criterion text; all four fixture paths exist, each carries 5 round docs, and `postfix-timing-mac-short-r01..r05.json` are present in that directory. Exact.

## Required changes
1. **The "Full Criterion List (Lines 5-20)" block is not the live list.** It has 11 lines, not 16, and is renumbered 5-15 instead of 1-16. Missing entirely: criteria 10 (`_PyMC` framing authority), 11 (conditional ECC path), 12 (Rust verification loop), 13 (CI parity matrix) and 16 (no divergent shipped path). The line the block numbers "13." is actually criterion 9 (Determinism). Quote all 16 lines with their real numbers.
2. **Bold markup was stripped from every title in that block** (e.g. `5. Golden vectors are stable.` instead of `1. **Golden vectors are stable.**`). Restore the exact text of each line.

## Why changes
The assigned deliverable (criterion 14 at line 18) is exact, but the appended full list is an incomplete, renumbered and de-bolded copy of lines 5-20.
