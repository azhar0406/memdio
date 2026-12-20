# REVIEW — work-p5-c6-criteria-exact-ad-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Re-verified
- **Line number is correct:** `plans/phase5-exit-criteria.md:10` is criterion 6 (135 bytes live).

## Required change
1. **The quote is not exact - both backticks around the proof command were dropped.** Live, line 10 is:
   `6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**`
   The report renders the command without its surrounding backticks (0 backticks vs the live 2), so it is 133 UTF-8 bytes of quoted text rather than the live 135-byte line. Restore them and quote verbatim; the 135 B then correctly describes the line.

## Why changes
The task is an exact quote plus its byte length; the quote drops its inline-code markers, so the recorded length does not match the string shown.
