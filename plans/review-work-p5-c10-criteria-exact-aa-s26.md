# Review — P5 C10 criteria exact AA (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c10-criteria-exact-aa-s26.md` (1,206 B / 21 lines; SHA-256
`2873e8f5e51d6a157eec03faa461ee90640cb4a7d565e59f4dab47e8b8c978ff`) against raw criterion L14 and
the live evidence command.

## Required change

**Replace the inline “exact text” at report `:9` with the literal raw L14, preferably in a fenced code
block.** The current quotation removes the criterion's Markdown backticks around `_PyMC` and around the
entire proof command, so it is not exact. The required text is:

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

Using a fence avoids having to escape those literal backticks. The line number **14** is correct.

## Independently verified

The command comparison at `:14–18` is correct: after removing the evidence line's four-space display
indent, `phase5-results/c10-no-pymc-grep.txt` L2 is byte-for-byte the same command enclosed by backticks
in criterion L14. Only the purported verbatim criterion quotation loses formatting characters; the
command-match conclusion itself is sound.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
