# REVIEW — work-p5-c13-criteria-exact-ac-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Re-verified
- **Line number is correct:** `plans/phase5-exit-criteria.md:17` is criterion 13 (340 bytes live).

## Required changes
1. **The quote is not exact - all six backticks were dropped.** Live, line 17 is:
   `13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS x Python 3.11-3.14 x `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**`
   The report renders `.github/workflows/parity.yml`, `MEMDIO_USE_RUST=0,1` and `gh run list --workflow=parity.yml --limit 1` as plain text (0 backticks vs the live 6).
2. **The byte length does not describe the quoted text.** 340 B is the live line's length; the text as quoted is 330 chars / 334 UTF-8 bytes. Quote verbatim first, then record the length of the actual line (340 B).

## Why changes
The task is an exact quote plus its byte length; the quote is missing its inline-code markers and the recorded length belongs to a different string than the one shown.
