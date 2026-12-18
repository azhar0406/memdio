# REVIEW - work-p5-c13-index-row-bg-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Line number:** the C13 row is line 23 of `phase5-results/INDEX.md` (the only row mentioning c13), with `**CI-ONLY**` in the presence column.

## Required changes
1. **The quote is not verbatim - the inline-code backticks were dropped.** Live, the row is
   `| 13 | CI parity matrix green | `c13-parity-ci-run.json` + `ci/<run-id>/matrix-jobs.json` | **CI-ONLY** | Only CI-produced criterion; needs `gh run view <id> --json jobs`. Requires GitHub REST access (no secrets/tokens needed). |`
   The report has `c13-parity-ci-run.json + ci/<run-id>/matrix-jobs.json` and `gh run view <id> --json jobs` without their backticks. Reproduce the row byte-for-byte, backticks included.

## Why changes
The row and its line number are correctly identified, but a "verbatim" quote that silently drops the code-span markers is not exact.
