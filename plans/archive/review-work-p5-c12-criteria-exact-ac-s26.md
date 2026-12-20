# Review — P5 C12 exact criterion AC (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the shell-token count in §5.** The proof command is 140 bytes as reported, but `shlex.split()` yields **23 tokens**, not 24. The report's table counts `cargo deny check)` as three tokens (`cargo`, `deny`, `check)`), yielding 24 only by splitting the closing parenthesis off the shell token. The closing `)` is attached to `check)` and is not a separate shell token. Adjust the total and token table to use a consistent shell-tokenization convention.

## Verified

- `plans/phase5-exit-criteria.md` identity matches: 6,116 bytes / 29 lines, SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and clean.
- L16 is quoted exactly, 213 ASCII bytes/chars at offsets 2,545–2,758. The six segments sum to 213; the command body is 140 bytes. The cited mappings and referenced file identities were present.
- `memdio search` succeeded. No tests, builds, or benchmarks were run.

Only this review file was written.
