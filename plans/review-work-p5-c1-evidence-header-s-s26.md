# Review — P5 C1 evidence header S (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c1-evidence-header-s-s26.md` (1,339 B / 32 lines; SHA-256
`95b182672c3d7d225e00b18a3459aed90c6a910391c595364d8d8af7bc3e6259`) against the live evidence
file.

## Required change

**Restore the omitted first footer line in report `:20–29`.** The quoted footer currently contains
only seven lines, exactly matching evidence L74–80. The actual last eight lines are L73–80 and begin
with:

```text
stdout+stderr (verbatim, merged; complete):
```

Insert that line before `--check OK: no drift`. The resulting eight-line block will then be verbatim
as claimed; the existing seven lines, including the blank line and `C1-VERDICT=PASS`, are already
exact.

## Independently verified

- The first-ten-line header block is an exact match for evidence L1–10, including the em dash, full
  HEAD and manifest hashes, indentation, and the two spaces in `Sep  4`.
- `phase5-results/c1-goldens-check-final-s24.txt` is tracked and clean, **5,093 B / 80 lines**, SHA-256
  `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`.
- The recorded `C1-VERDICT=PASS` is genuinely evidence L80; the defect is the incomplete footer range,
  not the quoted verdict text.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
