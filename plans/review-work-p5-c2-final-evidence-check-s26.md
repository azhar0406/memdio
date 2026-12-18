# REVIEW — work-p5-c2-final-evidence-check-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File identity:** `phase5-results/c2-byte-parity-final-s24.txt` = 7,551 B / 148 lines (one trailing LF, no CRLF), SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked-clean. Exact.
- **Line contents:** L14 snapshot `RESULT: PASS`; L54 `RUN 1`; L55 command; L56 cwd; L58-59 window; L60 `exit code: 0`; L61 verbatim-complete marker; L142 the exact 72-passed summary; L146 `VERIFY SUMMARY:`; L147 `  run 1: exit code 0; output_bytes=3010`; L148 `  C2-VERDICT=PASS`. All exact.
- **Structural counts:** exactly 1 `RUN` block, 1 `^  run N:` line, 2 `exit code` occurrences (both 0), and 72 `test ... ok` lines in total. Exact.
- **Uniqueness:** the only `c2-byte-parity-final*` file in the whole worktree. Exact.
- **§4 observations** (loose L14 labelling, HEAD e1b9066 vs the file's own 64fae9b, unchanged mtime/sha) are accurate and correctly non-defect.

## Required change
1. **Wrong line range for the 72 `test ... ok` lines (§2, the "full cargo test run" row).** It says "72 `test … ok` lines (`:67–138`)". Live, the 72 `test ... ok` lines span **:69–140** (first `:69`, last `:140`); `:67` is blank and `:68` is `running 72 tests`. The range `:67–138` contains only **70** such lines. Correct the parenthetical to `:69–140`.

## Why changes
The count (72) and the "precede :142" statement are right, but the cited line range does not reproduce; a line-anchored citation must point at the lines it describes.
