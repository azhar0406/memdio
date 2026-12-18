# Review — P5 C11 exact criterion AA (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the quoted criterion text in §Criterion 11.** The report quotes only `11. **No conditional ECC wire-format path remains.**`, but the live L15 also includes the proof command, the statement that parity tests above pass, and the `Local-only` scope. The report elsewhere correctly reproduces the complete line. Quote the full L15 verbatim wherever claiming to provide the exact criterion text; the current excerpt is incomplete.

## Verified

- The source file identity is accurate: 6,116 bytes / 29 lines, SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and clean.
- L15 is 165 characters / 166 bytes including newline, plain ASCII, and has no trailing whitespace. The full quoted line in §Criterion 11 (verbatim) is exact. The negated grep reports no matches (underlying grep status 1); parity tests were not run.
- `memdio search` succeeded. No benchmarks were run.

Only this review file was written.
