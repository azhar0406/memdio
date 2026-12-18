# Review — P5 LOW criterion 4 AX (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-low-criteria-4-ax-s26.md` (2,559 B / 78 lines; SHA-256
`2aa1d65d577839ed155d3812b921c749a911a00ff63bab0f282a23badabe6cc4`) against the live criterion source.
The requested criterion text is exact; the additional context range is mislabeled.

## Required change

**Correct the context range at report `:24` and the extraction command at `:49–52` from L4–L9 to L5–L10.**
The six displayed lines are criteria 1–6, which live at source **L5–L10**. Actual L4 is blank and L9 is
criterion 5, so `sed -n '4,9p'` would produce a blank line followed by criteria 1–5—not the displayed block.
Use heading `Full Context (Lines 5-10)` and `sed -n '5,10p'`, or instead replace the block with the real
L4–L9 content.

## Independently verified

Criterion 4 is exactly **L8** of `plans/phase5-exit-criteria.md`. The main fenced quotation and the
conclusion's Criterion Text both reproduce it byte-for-byte:

```
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

The displayed six-line context block itself is byte-exact for source L5–L10. The read-only mode and stated
line-extraction commands for criterion 4 are otherwise consistent; no criterion proof is claimed or rerun.

No proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. `memdio search` succeeded.
