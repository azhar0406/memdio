# Review — P5 C9 criteria exact AB (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c9-criteria-exact-ab-s26.md` (4,402 B / 76 lines; SHA-256
`cbe0cc40d23e709b750f17aa9d955254d5e9e05784b84aa7c7d3f52c3e8725ad`) against the live criterion
file, all criterion-line lengths, Git metadata, and every cited report. The requested quotation is exact;
two supporting claims need correction.

## Required changes

1. **Correct C14's character count at report `:32` from 1,346 to 1,342.** C14/L18 is **1,342
   characters / 1,346 UTF-8 bytes excluding LF**. C9/L13 is indeed the next-longest criterion, at 580
   characters / 582 bytes, so retain that ordering while fixing the unit/value.

2. **Distinguish full quotations from excerpts at `:53–58`.** The C1 (`:38`), C9-AA (`:24`), and
   exit-citations (`:44`) references contain the full L13 text. In contrast,
   `work-p5-c9-conditional-s26.md:31` abbreviates the scope note, and
   `work-p5-c9-c10-c11-final-recheck-s24.md:27` quotes only the claim/proof and omits the scope note.
   Describe those two as consistent abridged excerpts, not entries in a list of “every existing full
   quote.” The C8-AA `:51` citation does correctly record 582 bytes.

## Independently verified

`plans/phase5-exit-criteria.md` is tracked and clean at `c1ec536`, **6,116 B / 29 lines**, SHA-256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, blob
`b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`. Criteria 1–16 occupy L5–L20, and criterion 9 is L13.
After removing the display prefix, the report's quotation is byte-exact. L13 has **580 characters / 582
UTF-8 bytes excluding LF**, with exactly one em dash explaining the two-byte difference. The regex,
file set, scope-note text, and interpretation are preserved accurately.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
