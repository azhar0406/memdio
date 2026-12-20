# Review — P5 C16 evidence lines F (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-evidence-lines-f-s26.md` (7,344 B / 104 newline-terminated lines;
SHA-256 `2d1c65794249a9a21550557028ccb4f0c8102d7652af9f8a19fe8d585707d6fe`) against the raw
artifact bytes, Git, snapshots, criterion, companion/repair documents, prior count report, and INDEX.
The assigned identity measurements are correct, but three ancillary statements need correction.

## Required changes

1. **Correct the last-11-bytes statement at report `:32–33`.** The actual final 11 bytes, in hex,
   are `31 2d 37 33 35 60 20 28 60 23 5b` (the end of the source-path text followed by the opening
   attribute fragment). The byte sequence printed in the report is not the actual 11-byte tail. The
   separate last-five-byte suffix stated at `:74` is correct, as are the unterminated-L244 and
   no-trailing-newline conclusions.

2. **Correct the “word-for-word” criterion comparison at report `:65`.** Artifact `:4–7` strips the
   Markdown emphasis from `plans/phase5-exit-criteria.md:20`: the criterion has bold markers around
   the opening requirement and `Local-only.`, while the artifact quote has neither. It also reflows
   the text over four lines. Say that the textual wording matches modulo line wrapping and omitted
   Markdown emphasis; do not call it verbatim/word-for-word “including `**Local-only.**`”.

3. **Remove the stray token-like fragment from the truncation sentence at report `:69`.** It is not
   part of the artifact tail and makes the sentence nonsensical. Replace it with a neutral phrase
   such as “its final text”; do not propagate the fragment into other records.

## Independently verified

- `phase5-results/c16-divergence-review.md` is **15,496 B**, **243 LF-terminated lines plus one
  unterminated logical L244 (244 logical lines)**, with no CR or trailing newline, 232 non-ASCII
  bytes, the reported SHA-256/MD5, mode/mtime/birth time, blob, tracked-clean state, and `dfdef82`
  commit identity. All three snapshot copies are byte-identical.
- The structure map, D4 rescission, D5 truncation, c1ec536 ancestry/two intervening commits,
  companion's exact pins and authorization gate, repair-plan references, prior 243-line report, and
  INDEX `:26,:50,:55,:79` characterizations reproduce.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
