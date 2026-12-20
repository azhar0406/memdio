# Review — P5 C1 criteria exact AD (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c1-criteria-exact-ad-s26.md` (679 B / 16 lines; SHA-256
`a5fa573013fd2d22cc7afe7c568d39c7a7ad9e426eaba5b33c4d1254c4e4f547`) against raw criterion L5.

## Required change

**Restore the literal backticks around the proof command at report `:9`.** Raw L5 contains
`` `python memdio-rs/tests/gen_parity_goldens.py --check` ``; the report removes those formatting
characters, so its purported exact quotation is not exact. Use a fenced block containing the literal line:

```
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

The line number **5**, all other wording, and the **120-byte** content length are correct. For clarity,
120 bytes excludes the LF; the line is 121 bytes including it.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
