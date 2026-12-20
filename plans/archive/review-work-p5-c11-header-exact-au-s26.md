# Review — P5 C11 header exact AU (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c11-header-exact-au-s26.md` (3,042 B / 65 lines; SHA-256
`dfae805b0e38bf86def8464431a2c73105ae86a7548515929a5a47b06ddec7e3`) against the raw evidence bytes and
Git state. The requested quotation and identity are exact; two supporting statements need correction.

## Required changes

1. **Correct the L9 description at report `:50`.** L9 does **not** end with an em dash. It contains one em
   dash between `no output` and `empty match set`, and its final character is `)`. Replace “ends with an
   em dash” with “contains an em dash”; the quoted line itself is already correct.

2. **Rewrite the read-only confirmation at `:52–57`.** Raw `git status --porcelain` includes untracked
   files, including this report, so it does not show “only” the two tracked baseline modifications.
   “No file was created” also contradicts “The only new artifact is this report.” Scope the status claim
   to tracked files and state that no pre-existing file was modified; only the report was created.

## Independently verified

`phase5-results/c11-no-conditional-ecc-grep.txt` is **399 B / 9 LF-terminated lines**, tracked and clean,
with SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` and HEAD blob
`004f8a83f6d800016d71de4d8e8e76616075dcbd`. The fenced block reproduces all nine lines exactly, including
L2's four-space indentation and quotes, blank L6, the exit-0 marker, and L9's four-space indentation and
em dash. The other content notes and the whole-file conclusion are accurate. The stated branch and HEAD
also match.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
