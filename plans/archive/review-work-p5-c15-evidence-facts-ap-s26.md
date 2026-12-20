# Review — P5 C15 evidence facts AP (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c15-evidence-facts-ap-s26.md` (5,317 B; SHA-256
`5aa5297380aec0e09e442587acbbe90c4d3935f593f545f892d899e8f6e01168`) against the raw evidence, Git
metadata, both manifests, the snapshot-copy reports, INDEX, and the cited consistency documents. The core
identity and recorded PASS verdict are exact; three supporting statements need correction/qualification.

## Required changes

1. **Correct the snapshot count at report `:28–30`.** The cited snapshot-diff records **four total
   on-disk copies: one live canonical file plus three snapshot copies**, all byte-identical. It does not
   find four copies in the snapshot trees. Use “four total copies (live plus three snapshot copies)” or
   “three byte-identical snapshot copies.”

2. **Qualify “No conflicting facts found” at `:64`.** The cited `work-p5-c15-snapshot-diff-z-s26.md:52–58`
   expressly reports a corrupted SHA-256 at `work-p5-c15-snapshot-copies-t-s26.md:14`; that line's
   mixed-case/truncated digest conflicts with the live value, while its `:15` repeats the correct value.
   Narrow the claim to the evidence file and the reports listed in this section, and optionally disclose
   the already-identified bad citation. “No discrepancy in the evidence file itself” remains correct.

3. **Complete the manifest citation at `:63–64`.** The statement that both manifests record 2,342 B and
   the same hash is independently true, but `work-p5-c15-manifest-entries-u-s26.md:27–28` documents only
   the two **final-s24** entries. Add the earlier-s24 manifest or `work-p5-c15-snapshot-diff-z-s26.md:40–42`
   as the citation for the s24 half of the claim.

## Independently verified

`phase5-results/c15-parity-doc-set-equality.txt` is the sole top-level `c15*` artifact, tracked and clean,
**2,342 B / 41 LF-terminated lines**, with zero CR/tabs and four three-byte non-ASCII characters. SHA-256
is `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, MD5 is
`62e03dbd7eb4a2488f489b300f186d7e`, Git blob is `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, last commit
is `dfdef82`, and the stated mtime/mode match.

All quoted command/result locations are accurate: empty missing/extra sets at L31–L32, `SET EQUALITY:
PASS` at L33, exit 0 at L34, empty forbidden-wording output at L37, expected grep no-match exit 1 at L38,
and the wrapped PASS verdict at L40–L41. L17/L19 are correctly distinguished as conditional source text.
The final manifest has two matching entries and the s24 manifest one, all with the same size/hash/origin.
`INDEX.md:25` is indeed stale about tracked state and header fields. The other cited identity/verdict
reports support the stated agreement.

No recorded proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. `memdio search` succeeded.
