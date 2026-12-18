# Review — P5 C11 evidence command lines AW (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c11-evidence-command-lines-aw-s26.md` (1,621 B / 39 lines; SHA-256
`b37617d167e2e5d8d94523f68374892da836af5c833d16103b1091be4857686e`) against the raw evidence bytes.
The whole-file quotation and identity are exact; one whitespace note is wrong.

## Required change

**Correct report `:29` from “L8-9 begin with 4 spaces” to “L9 begins with 4 spaces.”** L8 is exactly
`Output:` with zero leading spaces. L9 alone has four leading spaces. The same line's statements about L2,
blank L6, L9's em dash, and LF endings are correct.

## Independently verified

`phase5-results/c11-no-conditional-ecc-grep.txt` is **399 B / 9 LF-terminated lines**, with zero CR bytes
and SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`. The fenced quotation
reproduces all nine lines exactly, including L2's inverted grep, blank L6, exit 0, unindented `Output:`,
and L9's four-space indentation and em dash. The result summary and stated branch/HEAD are accurate.

No proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. `memdio search` succeeded.
