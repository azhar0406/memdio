# Review — P5 exit citations fix (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-exit-citations-fix-s26.md` (2,298 B / 32 lines; SHA-256
`4d4057d4ec87e3c4263608e70d09876cbe7118b783e2ed309aa9d81a3ae0ee29`) against the original
7,833-B / 81-line report, its review, and `plans/phase5-exit-criteria.md:19,24`.

## Required change

**Deliver the actual revised transcription, and remove the unsupported whole-report effect claims
at fix `:26–28,:32`.** The assigned fix is a new 32-line summary, not a revised copy of the 81-line
report. The original `work-p5-exit-citations-s26.md:56,62` still contains the straight punctuation,
and its `:81` still says “All text reproduced verbatim … no content altered.” Consequently:

- fix `:28` is false: the original report's summary is **not** now true;
- fix `:27` cannot claim the 16-criterion/six-deferred-item transcription structure is present and
  unchanged in this fix—the fix contains only one criterion and one deferred item;
- fix `:26`'s “Only these two punctuation marks changed relative to [the original]” is not a valid
  whole-file comparison between two structurally different documents.

Write the full original transcription to the assigned fix path with **only** the reviewed character
replacements at original `:56` and `:62`, preserving every other criterion/deferred item and the
summary. Then the verbatim/unchanged-structure claims will be supportable.

## Independently verified

The two replacement lines themselves are exact after removing their report labels:

- fix `:18` equals source criterion 15, including U+201C and U+201D around `“approximate parity”`;
- fix `:20` equals source deferred item 24, including U+2019 in `execution plan’s`.

The punctuation content needed for both review items is therefore correct; the defect is the missing
full revision and the overstatement of its effect. No test bodies, builds, benchmarks, network calls,
source edits, evidence edits, or Git mutations were performed. Only this review file was written.
