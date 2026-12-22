# REVIEW - work-p5-low-criteria-2-bb-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Line number:** criterion 2 is line 6 of `plans/phase5-exit-criteria.md` (29 lines, 6,116 B). Exact.
- **Criterion name, proof command, exit code and scope:** "Rust byte parity passes", `(cd memdio-rs && cargo test --locked --test byte_parity)`, exit 0, local-only. Exact.
- **16 criteria exist on lines 5-20.** Exact.

## Required changes
1. **The "Exact Text" quote is not exact - the bold markup was dropped.** Live line 6 begins `2. **Rust byte parity passes.** Proof:`; the report has `2. Rust byte parity passes. Proof:` with no `**`.
2. **The full-list block is renumbered by line and de-bolded.** The report labels the block "Full Criterion List (Lines 5-20)" but numbers the entries 5-20 (their line numbers) instead of criteria 1-16, and strips every criterion title's bold (`**Golden vectors are stable.**` -> `Golden vectors are stable.`, and so on for all 16). Reproduce lines 5-20 with their live numbering (1-16) and markup.

## Why changes
The line number and metadata are right, but two quoted blocks are presented as exact while omitting bold markup, and the full list is renumbered by line rather than criterion.
