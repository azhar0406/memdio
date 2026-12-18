# Review — P5 C9 claims check fix (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c9-claims-check-fix-s26.md` (13,084 B; SHA-256
`7ea309424e4866339bcc0365b50ffb1544204b5762b168f2b9602b14a095485e`) against the original report, its
CHANGES_REQUESTED review, live files, historical blobs, and INDEX. The original remains unchanged at the
review-cited SHA-256 `67cd90e0279fa8b5b45fe07e5bbd154b398b75756530733d737dccdf79731773`.

## Required corrections verified

1. **The six-file expansion and DSP scope are now correct.** The glob yields exactly
   `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, and
   `test_parity_native_locator.py`. The matrix file is repeated explicitly once; determinism and
   `memdio-rs/tests/byte_parity.rs` are the two new paths, giving **4 + 2 = 6 unique files**. Determinism
   does not match the parity glob. `test_rust_dsp_cross_language.py` is separate and out of scope; its sole
   `1e-10` occurrence is the L237 divide guard.

2. **The stability claim is properly limited to zero matches.** Live scans and the negated C9 grep produce
   no hits (full command exit 0, empty output). `git show dfdef82^:<file>` and `git show 64fae9b:<file>`
   yield zero criterion-pattern hits in every one of the six files. Only the matrix file's mtime precedes
   the evidence run; the other five post-date it. The corrected text explicitly rejects any inference of
   unchanged bytes from mtimes or pattern absence.

## Other claims independently verified

The evidence is **720 B / 13 LF-terminated lines**, SHA-256
`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, blob
`b191395581c1384684454a8bb4db1d6709346e85`, mode `0644`, tracked-clean, with the reported mtime, header,
exit marker, and empty-match line. Evidence L2 and the criterion-9 command are both 169 ASCII characters
and byte-identical. `decisions.md:161–162` supports the scope statement.

Exactly four non-`.git`, non-`.venv` copies exist; all are tracked, 720 B / 13 lines, and have the same
hash. `INDEX.md:5`, `:19`, and `:40` contain the quoted stale C9 claims. The substantive edits are confined
to the requested corrections and their explanation; the other checked facts remain supported.

Verification used static reads, read-only grep/source scans, and `git show`; no test body, build, benchmark,
network call, source edit, evidence edit, or Git mutation was performed. Only this review file was written.
`memdio search` succeeded.
