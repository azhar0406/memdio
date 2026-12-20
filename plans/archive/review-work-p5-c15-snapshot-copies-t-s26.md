# Review — P5 C15 snapshot copies T (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c15-snapshot-copies-t-s26.md` (1,368 B / 18 lines; SHA-256
`674666c461735302c033a0a28ab039540ffb93eb4cdbc6399c2348ec84ad7b34`) through an independent
recursive exact-filename census and byte comparison.

## Required change

**Delete the entire table row at report `:14`.** It duplicates the same
`phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` path already
correctly listed at `:15`, while displaying the malformed, non-live value
`5d62a9689d4789f4419a10622edC6C6C6C6C6D`. Correcting only the hash would leave a duplicate fourth
row and contradict the three-copy conclusion. Removing `:14` fixes both problems; rows `:12`, `:13`,
and `:15` are the correct three-entry inventory.

## Independently verified

The worktree contains the primary plus exactly three snapshot copies at those remaining paths. Every
file is **2,342 B / 41 lines**, SHA-256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, and all three snapshots are
byte-identical. Thus the report's size, full hashes on the other rows, three-copy conclusion, and
identity conclusion are correct once the spurious row is removed.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
