# REVIEW - work-p5-c4-header-lines-fix-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## The 3 required changes from the prior review: all 3 addressed
1. **Sizes** - now 2,818 B (L37), 2,817 B (L78), total 5,635 B (L143, L243), and in the Files Verified table (L238-239). Live `wc -c`/`stat`: 2,818 / 2,817 / 5,635. Correct.
2. **Field count** - the overview (L22) now says 19, and both inventories (19 rows each), the comparison (19 rows) and the summary agree on 19.
3. **C4 closure claim** - "fully satisfied" is withdrawn: L205-230 give a qualified conclusion, the status table separates "locally satisfied (historical s24 record)" (L214) from "fully closed ... NO - G8 open" (L215), and the correction log records both (rows 7-8). Correct.

## Required changes (remaining line-number errors in the inventory)
The two evidence files are tracked and unchanged (`git diff --quiet HEAD` is clean for both), so these are report errors, not drift. In the File 1 and File 2 inventories:
1. **Field 12 "Test Result Header" (L13-15) is wrong.** Live L13 is the OS note, L14 the gate line, L15 `--- BEGIN FULL OUTPUT ---`. There is no `# --- output ---` line and no blank line at 13-15.
2. **Field 13 "Test-count" (L16-19) is wrong.** L16-19 are the pytest_asyncio deprecation warning lines; the `12 passed` line is L21.
3. **Field 14 "Result Summary" (L20-21) is wrong.** L20 is the dots line and L21 is `12 passed in 14.66s` (no `#` prefix); there is no `# 12 passed` line in the file.
4. **Field 19 "Skip Policy Verdict" spans L33-34**, not L33 alone (L34 is the continuation `# skipped" rule does not trigger; this evidence file stands as PASS.`).
5. **L66-67: "L34 is the trailing blank line" is false** - L34 carries text and the file is newline-terminated. Also L22 is `--- END FULL OUTPUT ---`, not a `# ---`-closing sub-marker.

## Why changes
The three review items are fixed, but the deliverable is a line-number inventory and five of its recorded positions do not match the live files.
