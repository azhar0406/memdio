# Review — P5 C16 criteria exact AB (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-criteria-exact-ab-s26.md` (640 B / 12 lines; SHA-256
`a72ad4a0eb8889069e1773b9f36a7d039bfb9ba6a6d430e689ea184401095e28`) against raw criterion L20.

## Required change

**Restore the literal backticks around `decisions.md` in the quotation at report `:9`.** Raw criterion
L20 contains `` `decisions.md` ``; the report displays `decisions.md` without those formatting
characters, so the purported exact text is not exact. Prefer a fenced block containing the literal line:

```
16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

The line number **20** and every other character in the report's quotation are correct.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
