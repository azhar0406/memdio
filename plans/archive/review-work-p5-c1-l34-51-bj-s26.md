# REVIEW - work-p5-c1-l34-51-bj-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c1-goldens-check.txt` = 3,003 B / 51 LF-terminated lines, sha256 `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`, tracked-clean. Exact.
- **L34-51 table:** all 18 rows are byte-identical to live and the window is an 18-line trailing window ending at L51. Exact.
- **Borders and rules:** L34 and L51 are 80 `=` chars; L36, L39 and L46 are 80 `-` chars. Exact.
- **Window reading:** the COMMAND OUTPUT header, `--check OK: no drift`, `EXIT=0`, the three goldens, the NOTES block and the supersession note describe the live lines. Exact.

## Required change
1. **The file-level ASCII claim is false.** The identity table says "Non-ASCII: none - the entire file is pure ASCII" and the conclusion repeats "entirely pure ASCII". Only the L34-L51 window is pure ASCII; the file has non-ASCII on L2 (em dash), L5 (en dash), L6 (middle dot), L8 (em dash), L27 (em dash) and L33 (U+2192 arrow). Restrict the claim to the quoted window.

## Notes
- The cross-check repeats an earlier report's "72-`=` closing rule" framing; live L51 (and L1) are 80 `=` chars, and this report's own table correctly says 80, so the reference is only confusing, not wrong here.

## Why changes
The quote and identity are exact, but a stated file-level property does not reproduce.
