# REVIEW - work-p5-c1-l1-19-bk-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Path:** `phase5-results/c1-goldens-check.txt` exists (3,003 B / 51 lines, sha256 `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`).
- **Lines 1-6 and 8-19** of the quote are byte-identical to live, including the em dash on L2, the en dash on L5, the middle dot on L6 and the backticks on L8.

## Required change
1. **Quoted L7 is corrupted, so it is not verbatim.** The report has `                HEAD 64fae9be3e4e729893fcbe87dc66d3e4_full SHA)`. Live L7 is `                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` - the SHA tail `2e71062e` and the opening parenthesis were lost and the literal text `_full SHA)` inserted. Replace the line with the exact live text.

## Why changes
18 of 19 lines reproduce, but one quoted line was altered inside a block presented as verbatim.
