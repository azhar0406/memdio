# Review — P5 C11 evidence facts AR (s26)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Do not label the full transcript byte-exact/verbatim while substituting `(blank)` for the empty L6.** The live source’s sixth line is empty; the report’s fenced, line-numbered transcript contains the literal text `6	(blank)`. Either represent L6 with an actual empty line (keeping line numbering separately if needed) or clearly mark `(blank)` as an annotation outside the verbatim excerpt. The other eight line contents match exactly.

## Verified

- `phase5-results/c11-no-conditional-ecc-grep.txt` is 399 bytes / 9 LF-terminated lines, SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, Git blob `004f8a83f6d800016d71de4d8e8e76616075dcbd`, tracked and clean.
- The standalone exit line L7 and all other nonblank contents match. L9 has the expected four-space indentation and em dash. The reported capture-context changes are not part of this source file’s identity claim.
- `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

Only this review file was written.
