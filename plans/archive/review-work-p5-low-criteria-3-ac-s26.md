# REVIEW - work-p5-low-criteria-3-ac-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`, `plans/phase5-exit-criteria.md` tracked-clean, sha `3f72eb3b...`). Only this review file was written.

## Claims re-verified (these hold)
- **Line number:** criterion 3 is on line 7 (6,116 B / 29 L file; lines 1-4 are title, blank, intro, blank).
- **Exact text:** the quoted line is byte-identical to live L7 (171 bytes, pure ASCII), so the proof command and `Local-only` scope in the File Information table are right.
- **Range:** criteria 1-16 are on lines 5-20, as the list heading says.

## Required changes
1. **The list is numbered by line number, not by criterion number.** The quoted block starts `5. Golden vectors...`, `6. Rust byte parity...`, `7. Python/native...` - live L5 is criterion **1**, L6 criterion **2**, L7 criterion **3**. Each line keeps its original criterion number; relabel (or drop the numbers) so criterion 1 is not presented as "5.".
2. **Criterion 9 (L13) is truncated.** Live L13 continues after `**Local-only.**` with the scope note: `Scope note (supervisor decision, 2026-12-13, in decisions.md): the grep runs on exactly this file set; tests/test_rust_dsp_cross_language.py is out of scope - its abs(denom) -> 1e-10 line is a divide-by-zero guard inside _PyMC parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.` Quote it in full.
3. **Criterion 15 (L19) has altered quotes.** Live uses curly quotes around "approximate parity" (U+201C/U+201D); the report shows straight quotes.

## Why changes
The criterion-3 deliverable itself is exact, but the supporting list mislabels every criterion, drops a clause of one line and changes characters in another.
