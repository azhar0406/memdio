# REVIEW — work-p5-c15-criteria-exact-ad-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Re-verified
- **Line number is correct:** `plans/phase5-exit-criteria.md:19` is criterion 15 (241 bytes live, 237 characters, 2 curly quotes).

## Required change
1. **The quote is not exact - all four backticks were dropped.** Live, line 19 is:
   `15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**`
   The report renders `PARITY.md` and `tests/test_*parity*.py` as plain text (0 backticks vs the live 4), so the quoted text is 233 chars / 237 bytes rather than the live 237 chars / 241 bytes. Restore them and quote verbatim; the 241 B then correctly describes the line.

## Why changes
The task is an exact quote plus its byte length; the quote drops its inline-code markers, so the recorded length does not match the string shown.
