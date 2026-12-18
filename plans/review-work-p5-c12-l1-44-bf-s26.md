# REVIEW - work-p5-c12-l1-44-bf-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **SHA-256:** `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` for `phase5-results/c12-rust-verification-loop.txt` (107 lines). Exact.
- **Lines 1-34 and 36-44** of the fenced block are byte-identical to live, and the block has 44 lines.

## Required changes
1. **Quoted line 35 is corrupted, so it is not verbatim.** The report contains `#   65fe7ㄴC62248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml` (80 chars), where `ㄴ` is the Hangul syllable U+B3C4 (3 bytes in UTF-8). Live L35 is pure ASCII and 79 chars: `#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml`. Replace the line with the exact ASCII text.

## Why changes
The block is presented as verbatim, but one line was altered - ASCII `5622` became `ㄴC6` - so the quoted window differs from the source even though the whole source window is ASCII.
