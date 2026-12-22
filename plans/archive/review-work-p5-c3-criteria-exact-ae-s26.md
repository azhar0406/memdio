# REVIEW — work-p5-c3-criteria-exact-ae-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Location :7:** line 7 is criterion 3, 171 bytes / 171 characters, pure ASCII. Exact.
- **Byte length:** 171 excluding LF / 172 including LF. Exact.
- **Verbatim quote:** the quoted line is byte-identical to the live line 7.
- **Source identity:** 6,116 B / 29 L, sha256 prefix `3f72eb3b780c0008`, tracked-clean. Exact.
- **Test file:** `tests/test_native_python_byte_parity.py` = 436 L / 17,529 B / sha prefix `1b7c3a75` / 11 test functions. Exact.
- **Evidence:** `phase5-results/c3-native-python-byte-parity.txt` exists and records 11 passed / exit 0. Exact.

## Required change
1. **The proof command's length is wrong.** The report says "Proof command (75 chars)", but `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` is **73 characters**. Correct it to 73.

## Why changes
The quote and byte lengths of the line are exact, but one recorded count in the structure section is wrong, and this task is about exact counts.
