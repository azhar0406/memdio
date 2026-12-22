# REVIEW — work-p5-c3-test-count-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently
- **Test function count = 11:** CONFIRMED. Exactly 11 `def test_` definitions in `tests/test_native_python_byte_parity.py`, and all 11 cited line numbers (`:247, :257, :271, :284, :300, :322, :344, :364, :379, :405, :420`) match live.
- **Criterion citation (`exit :7`):** CONFIRMED - criterion 3 with the `MEMDIO_PARITY_REQUIRE=1 pytest -q ...` proof command.

## Required change
1. **Line count is wrong (`:118, :211, :220`).** The report states "425 lines" three times. Live the file is **436 lines** (`wc -l` = 436; 436 lines / 436 newline-terminated). The test file has not changed since 2026-12-16 18:55:18Z (tracked-clean, last commit dfdef82), i.e. it was already 436 lines when the report was written at 14:26Z today - so this is not drift. Correct all three occurrences to 436 (or drop the line-count claim).

## Non-blocking note
The test count and every cited line number are exact; only the file line count is off by 11.
