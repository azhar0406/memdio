# REVIEW - work-p5-c15-l25-41-bb-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c15-parity-doc-set-equality.txt` = 2,342 B / 41 lines, sha256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, newline-terminated. Exact.
- **L25-41 quote:** all 17 quoted lines are byte-identical to live (the block has a trailing empty element from the closing fence, not an extra quoted line). Exact.
- **Notes:** L26, L35 and L39 are empty; the output lines on L28-L33 and L37 are 4-space indented; L29 contains U+2229; L40-41 are one wrapped verdict sentence. Exact.
- **Result summary:** 6 listed / 4 parity-glob / 4 actual / no missing or extra / SET EQUALITY: PASS, exit codes 0 and 1, and the two-line Verdict: PASS explanation all describe the live lines. Exact.

## Required changes
1. **Wrong em-dash line number.** The report says "L37 and L41 contain em dashes". Live, the em dash (U+2014) is on L37 (`    (no output — empty match set)`) and on **L40** (`Verdict: PASS — filenames listed ...`); L41 has none. Change L41 to L40.

## Why changes
Identity, the quote and every other note reproduce, but one line-number citation in the notes is wrong.
