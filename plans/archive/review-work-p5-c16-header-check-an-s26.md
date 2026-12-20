# Review — P5 C16 header check AN (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-header-check-an-s26.md` (3,944 B; SHA-256
`75ffdca42845d74a03c2fb2d178413d8fff8f77eebea986b8f2d9563d57ecded`) against the raw evidence bytes,
Git metadata, and the cited earlier C16 review. The source identity and header content are correct; two
presentation/measurement issues need repair.

## Required changes

1. **Correct or explicitly rebase the character positions at report `:41–44`.** The printed values are
   zero-based offsets but are presented as character positions without that convention. Using normal
   one-based positions, the em dash is at **L1 char 34** (not 33), the middle dots are at **L3 chars 18
   and 51** (not 17 and 50), and the em dash is at **L4 char 52** (not 51). Alternatively, retain the
   numbers but label them explicitly as zero-based offsets.

2. **Make the L3/L4 quotations Markdown-safe at `:29–35` (and the repeated L3 quotation at `:48–49`).**
   Their literal content contains backticks around the repo path, branch, HEAD, and criterion path. Using
   single backticks as the outer inline-code delimiters prematurely closes/reopens those spans, so the
   purported verbatim quotation is malformed Markdown. Prefer one fenced block containing all five raw
   lines (including blank L2), or use longer inline-code delimiters that cannot collide with the content.

## Independently verified

`phase5-results/c16-divergence-review.md` is tracked and clean, **15,496 B / 243 LF bytes / 244 physical
lines**, with an unterminated final L244. Its SHA-256 is
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`. The raw strings shown for L1–L5
otherwise match the source exactly: title, blank line, metadata line, criterion start, and continuation.
The stated character/byte totals are also exact: L1 65/67, L2 0/0, L3 91/93, L4 82/84, and L5 85/85.

The cited `review-phase5-c16-truncation-companion-draft-s24.md` independently records the same size, full
SHA-256, 243 newlines, byte-identity to HEAD, and unterminated final line. The report correctly explains
why `wc -l` is 243 while the physical line count is 244.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
