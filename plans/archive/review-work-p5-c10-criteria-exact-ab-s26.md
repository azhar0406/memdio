# REVIEW — work-p5-c10-criteria-exact-ab-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Re-verified
- **Line number is correct:** `plans/phase5-exit-criteria.md:14` is criterion 10 (181 bytes).
- The words and the overall sentence order match the live line.

## Required change
1. **The quote is not exact - all four backticks were dropped.** Live, line 14 is:
   `10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**`
   (4 backticks: around `_PyMC` and around the whole proof command). The report quotes it with 0 backticks, so it is 173 characters instead of the live 181 bytes. Restore the backticks and quote verbatim.

## Why changes
The task is an exact quote; dropping the inline-code markers is a formatting change, not a verbatim copy.
