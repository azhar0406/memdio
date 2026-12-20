# REVIEW - work-p5-c1-l20-33-bl-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** 3,003 B / 51 LF-terminated lines, sha256 `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`. Exact.
- **L20-33 quote:** all 14 lines are byte-identical to live, including the 18-space and 16-space indents and the U+2192 arrow on L33. Exact.

## Required changes
1. **The em-dash line is wrong: it says L26 contains the em dash (U+2014).** Live, the em dash is on **L27** (the Interpreter line); L26 is `                clean-HEAD claim.` and is pure ASCII.
2. **The continuation-line claim is wrong for L31-33.** It says L25-26 and L29-33 are continuation lines indented under the labels. Live, only L25, L26, L29 and L30 carry the 16-space continuation indent; L31 (Exact command), L32 (Working dir) and L33 (Exit code) start at column 0 with their own labels. Say L25-26 and L29-30 instead.

## Why changes
The quote itself is exact, but two of the window notes misidentify lines.
