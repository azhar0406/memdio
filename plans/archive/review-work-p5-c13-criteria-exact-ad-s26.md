# Review — P5 C13 exact criterion AD (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Fix the quote-fidelity claim for the AC report in §9.** The report says the wrapper-code-span quote in `plans/work-p5-c13-criteria-exact-ac-s26.md:9` has its inner backticks removed and is therefore de-backticked. The live AC report at L9 is a partial introductory excerpt of the claim clause (`13. **CI parity matrix is green for every claimed target.**`), not a wrapper around the full line. Correct this characterization and avoid claiming a full-criterion quote was de-backticked there.

## Verified

- `plans/phase5-exit-criteria.md` identity matches the report: 6,116 bytes / 29 lines, SHA-256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, Git blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and clean. L17 is quoted byte-exact at 336 characters / 340 UTF-8 bytes; the byte span, Unicode character positions, segment accounting, and trailing-whitespace facts match.
- The workflow matrix entries at L35–37 and the cited C13 plan/index mappings verify. Local absence checks found no `phase5-results/c13*` entries or `phase5-results/ci/` directory; this does not establish a successful CI run.
- `memdio search` succeeded. No CI query, tests, builds, or benchmarks were run.

Only this review file was written.
