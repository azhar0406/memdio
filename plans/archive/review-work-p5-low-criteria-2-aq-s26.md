# REVIEW - work-p5-low-criteria-2-aq-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Location:** criterion 2 is on line 6 of `plans/phase5-exit-criteria.md` (L5 = criterion 1, L7 = criterion 3). Exact.
- **Identity:** the source is 6,116 B / 29 lines, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`. Exact.
- **Metadata table:** criterion number 2, name "Rust byte parity passes", proof command `(cd memdio-rs && cargo test --locked --test byte_parity)`, expected exit 0, scope Local-only, and "second of 16" all match L6 and the surrounding list.

## Required changes
1. **The "Exact Text" block is not exact.** Live L6 is `2. **Rust byte parity passes.** ...` (122 bytes); the report renders `2. Rust byte parity passes. ...` (119 bytes), dropping the bold markup around the criterion name. Quote the line byte-for-byte, bold markers included.
2. **The "Full Criterion List (Lines 5-20)" block is a normalized rendering, not the verbatim lines it claims.** Live L5-L20 are numbered 1-16; the report renumbers them 5-20 and strips the bold around every criterion name. It also differs in content: the live L13 carries a trailing "Scope note (supervisor decision, 2026-12-13, in `decisions.md`) ... no allowlist filter is needed." that the report omits, and live L19 uses curly quotes around "approximate parity" where the report has straight quotes. Either quote L5-L20 verbatim or label the block explicitly as a renumbered/de-bolded excerpt and include the full L13 text.

## Why changes
The deliverable is the exact criterion text, and both quoted blocks deviate from the live file (markup stripped, numbering rewritten, one line truncated, one punctuation change).
