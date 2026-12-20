# REVIEW — work-p5-c11-criteria-exact-ac-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Location :15:** line 15 is criterion 11 (the only line starting `11.`), 165 bytes / 165 characters, pure ASCII (0 non-ASCII, 0 em dashes), no trailing whitespace. Exact.
- **Byte length:** 165 bytes excluding LF / 166 including LF. Exact.
- **Verbatim quote:** the fenced quote is byte-identical to the live line (bold markers, backticks, `!`, quotes and semicolon intact).
- **File identity:** 6,116 B / 29 L, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked-clean. Exact.
- **Grep claim:** `grep -n 'except ImportError' memdio/core/encoder.py` live exits 1 with no output, so the negated form exits 0 as described; `memdio/core/encoder.py` exists and the cited cross-reference plan `work-p5-c11-command-exit-verify-y-s26.md` exists.

## Required changes
1. **The trailing-whitespace row's parenthetical is wrong.** It reads "none (line ends directly with `.` then newline)", but the line ends with `*` - the closing asterisk of `**Local-only.**` (the last two characters are `.*`). The measure itself ("no trailing whitespace") is correct; correct the explanation, e.g. "none (line ends with `**Local-only.**`, i.e. `.` then `*`, then newline)".

## Why changes
Line number, byte length and the verbatim quote all reproduce, but one recorded fact about the line's content is false, and byte-exact line characterisation is this task's deliverable.
