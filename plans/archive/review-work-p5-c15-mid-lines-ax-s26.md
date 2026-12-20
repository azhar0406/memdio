# REVIEW - work-p5-c15-mid-lines-ax-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c15-parity-doc-set-equality.txt` = 2,342 B / 41 lines, sha256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`. Exact.
- **L25-L41 quote:** all 17 lines are byte-identical to live (the block has a trailing empty element from the closing fence, not an extra quoted line).
- **L26 empty:** exact.
- **Indents:** 4-space-indented output lines are L28-L33 and L37 - the report's statement is correct (it only says "output lines are indented 4 spaces").
- **Exit codes and verdict:** `Exit code 1: 0`, `Exit code 2: 1`, `Verdict: PASS` all reproduce.

## Required changes
1. **The `∩` line number is wrong.** The report says L31 contains `∩` (U+2229); live L31 is `    missing (actual - listed): []`. `∩` is on L29 (and L12). Correct to L29.
2. **The em-dash line numbers are wrong.** The report says L37 and L39 contain em dashes. Live, they are on L37 and L40 (L39 is blank). Correct the second to L40.
3. **The wrapped-verdict span is wrong.** The report says L39-40 are one wrapped verdict sentence. Live, the verdict starts at L40 (`Verdict: PASS - ...`) and wraps onto L41. Correct to L40-41.

## Why changes
The quote and identity are exact, but three line-number citations in the notes are off by two/one lines and do not reproduce against the live file.
