# Review — P5 C16 L1–L40 facts BA (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

1. Correct the statement that L1–L40 contains “5 types” of non-ASCII characters. Live lines 1–40 contain **four distinct Unicode characters**: em dash U+2014, middle dot U+00B7, en dash U+2013, and section sign U+00A7. The report lists only those four, and its per-line UTF-8 byte-expansion table otherwise calculates correctly. Update the count to four.

## Verified

- `phase5-results/c16-divergence-review.md` is 15,496 bytes, 243 LF bytes / 244 text lines, not newline-terminated, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, Git blob `5c941869a5bed11544ccabb68090d2b9f5bef388`, tracked and clean. Its final byte is `[`.
- The reported L1–L40 text, file identity, and per-line Unicode expansion figures match the live source. The source has 12 lines containing those four distinct non-ASCII characters.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.
