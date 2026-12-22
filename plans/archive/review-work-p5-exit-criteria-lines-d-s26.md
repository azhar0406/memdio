# Review — P5 exit criteria lines D (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-exit-criteria-lines-d-s26.md` (4,076 B; SHA-256
`6973d145514f19bd2fef284cce8e113388a9d0171109d72db5f5b3b63d110caf`) against raw bytes, decoded
text, Git metadata, and the live criterion map.

## Required changes

1. **Correct the Non-ASCII description at report `:20`.** The count of 25 non-ASCII bytes is right,
   but they are not limited to quotes/apostrophes and the criteria text is not wholly ASCII. The
   nine non-ASCII characters occur on criterion lines 13 (em dash), 17 (`×` and en dash), 18 (em
   dashes), 19 (curly quotes), and deferred line 24 (curly apostrophe). Describe that actual set,
   or limit any ASCII statement specifically to command syntax after checking it.

2. **Correct the “characters” label at report `:52–53`.** The listed values are the current `awk`'s
   **byte lengths**: L13 = 582, L17 = 340, L18 = 1,346. Actual Unicode character counts are
   **L13 = 580, L17 = 336, L18 = 1,342**. Either relabel the reported values as byte lengths (the
   “every other line ≤ 293” byte statement is correct) or use the character counts (every other
   line ≤ 292 characters).

## Independently verified

- The file is 29 LF-only, newline-terminated lines / 6,116 B, with the reported SHA-256 and MD5,
  tracked and clean at last commit `c1ec536` (`2026-12-13T01:03:25+05:30`), with matching mtime,
  birth time, and mode.
- The 29-line map, criteria 1–16 on lines 5–20, six deferred bullets on lines 24–29, and all named
  criterion-to-line citations are correct.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations
were performed. Only this review file was written. `memdio search` initially found a locked database
and succeeded on retry.
