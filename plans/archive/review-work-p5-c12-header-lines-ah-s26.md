# Review — P5 C12 header lines AH (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-header-lines-ah-s26.md` (2,659 B / 60 lines; SHA-256
`773a7ea09e901ea3c091a4cd449113f21e0dd09a3a58781d8d09369db139232f`) against the raw evidence header,
file identity, and Git metadata. The underlying five lines and counts are correct; three presentation
claims need correction.

## Required changes

1. **State at `:27–35` that the `1:` through `5:` prefixes are display labels, not file content.** After
   removing those prefixes, the quotation is byte-exact; as printed without such a note, the purported
   verbatim block includes characters absent from the evidence.

2. **Correct the indentation claim at `:38`.** Neither line 3 nor line 4 has leading spaces before `#`.
   Line 3 has **eight spaces after `#`**; line 4 has **one space after `#`**, not four. Line 1 likewise
   has one post-`#` space and contains exactly one em dash; line 5 is exactly `#`.

3. **Rewrite the status/read-only paragraph at `:50–53`.** Raw `git status --porcelain` also lists
   untracked files, including this report, so it does not show “only” the two tracked modifications.
   “No file was created” also contradicts “The only new artifact is this report.” Scope the status claim
   to tracked files and state that no pre-existing file was modified; only the report was created.

## Independently verified

`phase5-results/c12-rust-verification-loop.txt` is tracked and clean, **6,875 B / 107 LF-terminated
lines**, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, Git blob
`4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`. Once display prefixes are removed, every character of the
reported first five lines matches the raw file, including the full captured HEAD and working directory.

No Rust commands, test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git
mutations were performed. Only this review file was written. `memdio search` succeeded.
