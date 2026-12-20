# Review — P5 C2 exact criterion AD (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Restore the literal backticks around the proof subshell.** The report quotes `(cd memdio-rs && cargo test --locked --test byte_parity)` without delimiters, while source line 6 wraps that command in backticks. Since the assignment requires exact text, reproduce L6 verbatim, including markup.

## Verified

- `plans/phase5-exit-criteria.md` is 6,116 bytes / 29 lines with SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and clean.
- Criterion 2 is L6. Its exact source line is 122 UTF-8 bytes / 122 characters excluding LF (123 including LF), so the reported byte length is correct even though the displayed quote omits two backticks.
- `memdio search` succeeded. No tests or benchmarks were run.

Only this review file was written.
