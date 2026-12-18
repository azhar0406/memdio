# Review — P5 C9 L1–13 BM (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c9-l1-13-bm-s26.md` (6,620 B; SHA-256
`d5904ad166d63537fdfe057bf606d46113f1f7847910a8585e96d552eec0cc3b`) against the live evidence, the
criterion and supervisor scope, the six-file expansion, and the cited cross-check reports.

## Required change

**Remove the added `(1 em-dash `—`)` annotation from the L13 table cell at report `:41`.** Section 2 labels
that column `Content (byte-exact)`, but the cell contains both the source text and non-source commentary.
Leave only `` `    (no output — empty match set)` `` in the cell. The Unicode note is already provided at
`:21`, `:43–44`, and `:72`, so no information is lost. The same annotation defect was explicitly rejected in
`plans/review-work-p5-c9-l1-13-bd-s26.md:7`, which requires the cell to contain source text alone.

The inline-code span itself does match L13; the defect is the additional cell content. After decoding the
Markdown `\|` escapes on L2 and the explicitly marked empty-line cells, all other rows match their source
lines.

## Independently verified

`phase5-results/c9-no-tolerance-grep.txt` is **720 B / 13 LF-terminated lines**, SHA-256
`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`, tracked-clean, with mtime
`2026-12-16T18:45:20Z`. L1–L12 are ASCII; the sole non-ASCII character is L13's em dash. L6/L10 are empty,
L2/L13 have four-space indentation, and the header, scope, exit, and output text match.

Evidence L2 and criterion 9's command are both 169 ASCII characters and byte-identical. The glob yields
four parity files; the repeated matrix path plus the two new explicit paths produce six unique files. The
DSP file is outside that set and has its sole `1e-10` divide guard at L237. The 2026-12-13 supervisor
decision and all three cited identity cross-checks support the report's statements.

No grep/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was written. `memdio search` succeeded.
