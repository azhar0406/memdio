# Review — P5 C13 criteria exact AE (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c13-criteria-exact-ae-s26.md` (904 B / 16 lines; SHA-256
`971058bd574e098461922c4560a07534062fafa9664892079935f20f4082555b`) against raw criterion L17.

## Required change

**Restore the literal backticks in the quotation at report `:9`.** Raw L17 contains
`` `.github/workflows/parity.yml` ``, `` `MEMDIO_USE_RUST=0,1` ``, and
`` `gh run list --workflow=parity.yml --limit 1` ``. The report removes all three formatting pairs, so
its purported exact text is not exact. Use a fenced block containing the literal line:

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

The line number **17**, every other character, and the **340-byte** content length are correct. For
clarity, the line has 336 Unicode characters; two multiplication signs and one en dash add four bytes,
giving 340 bytes excluding LF and 341 including it.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` encountered a database lock; verification
proceeded from live evidence.
