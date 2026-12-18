# Review — P5 C3 evidence copies U (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c3-evidence-copies-u-s26.md` (9,882 B; SHA-256
`ef33fc228ce310894fe156ecbd9cba96de8ebe6bfd054a9566d10048a1f5aebe`) against the recursive live
inventory, bytes/hashes, metadata, manifests, contents, and cited records. The copy census is correct;
one source-line citation needs correction.

## Required change

**Correct variant A's “exact command at `:8–9`” citation at report `:48`.** In
`phase5-results/c3-native-python-byte-parity.txt`, L7 is the “Exact command” heading and L8 is the
pytest command. L9 instead begins “Prerequisite …”, whose separate Maturin command is L10. Use `:8`
for the pytest command alone, `:7–8` for its heading plus command, or `:7–10` if deliberately citing
both command blocks; `:8–9` misidentifies the prerequisite line as part of the exact command.

## Independently verified

- Exactly seven matching paths exist repository-wide outside `.git`: variant A has its primary plus
  three copies, B has its primary plus one final-s24 copy, and C has only its primary. Sizes, line
  counts, full SHA-256/MD5 values, per-variant totals, 29,602-byte grand total, modes, and clean
  tracked state all match. Every snapshot copy is byte-identical to its own primary.
- All primary/copy birth and mtime values match to the reported millisecond precision. The timing
  explanations for A's three copies, B's one copy, and C's absence from both freezes are sound.
- The final manifest's three C3 entries and earlier manifest's one entry match paths, snapshot paths,
  origins, sizes, and hashes; variant C is absent from both. The stated content distinctions,
  corroborating citations, top-level three-primary count, and INDEX L13 description also verify.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
