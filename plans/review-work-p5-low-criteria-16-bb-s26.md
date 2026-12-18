# REVIEW - work-p5-low-criteria-16-bb-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Line number:** criterion 16 is line 20 of `plans/phase5-exit-criteria.md` (29 lines, 6,116 B). Exact.
- **Criterion name and scope:** the title matches and it is Local-only. Exact.

## Required changes
1. **The Exact Text is not exact - bold and inline-code markup were dropped.** Live L20 reads `16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**`; the report has no `**` around the title or Local-only and no backticks around decisions.md.
2. **The Full Criterion List block is incomplete, renumbered and de-bolded.** The heading says Lines 5-20 (16 criteria), but the block has only 12 lines, numbered 5-16 by line number instead of criteria 1-16, and every title's bold and every inline code span (e.g. decisions.md, _PyMC) is stripped. Criteria 1-4 are missing entirely.

## Why changes
The line number and metadata are right, but both quoted blocks are presented as exact while dropping markup, and the full list omits criteria 1-4.
