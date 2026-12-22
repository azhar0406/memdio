# Review — P5 C6 criteria exact AB (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c6-criteria-exact-ab-s26.md` (9,277 B / 142 lines; SHA-256
`0f1483cf2c9fe16c1ff52a48368a1b77c41efb98b63e57a161306cfe17a6d140`) against the live criteria,
byte offsets, Git metadata, and supporting citations. The request's C10-AC target is absent; its summary,
detail path, and developer ledger all identify this C6-AB report. This review supersedes the prior
approval, which missed two factual errors.

## Required changes

1. **Correct “First / last character” at report `:42` from `6` / `.` to `6` / `*`.** L10 ends with the
   closing bold markers of `**Local-only.**`; its final character is an asterisk. The period is the
   third-to-last character. The separate ending description at `:18` is already correct.

2. **Correct the command contrast at `:57–58`.** Criteria **3, 4, and 5**, like criterion 6, each use
   `MEMDIO_PARITY_REQUIRE=1 pytest -q` with one test file and no `MEMDIO_USE_RUST=0`. Only criterion 7
   among 3–7 adds `MEMDIO_USE_RUST=0` and two test files. Replace “unlike criteria 3–5 and 7” with
   “unlike criterion 7” (or explicitly note that criteria 3–6 share the single-file form).

## Independently verified

Criterion 6 is exactly the quoted L10. It is **135 ASCII bytes/characters excluding LF**, at zero-based
byte span **987–1122**, followed by LF. The file is **6,116 B / 29 lines**, SHA-256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, MD5
`50bd72dd2587f9d44bd993b86aa124d0`, blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`, tracked and
clean at `c1ec536`; mtime, birth, and mode match. Backtick/asterisk/punctuation/word counts, the
31+7+72+9+16 segmentation, command length 70, and criteria 1–16 occupying L5–L20 all verify. The
neighbor, mapping, predecessor, and checked quotation-fidelity citations support their claims.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was replaced. `memdio search` succeeded.
