# Review — P5 C6 L14–24 BH (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c6-l14-24-bh-s26.md` (11,145 B; SHA-256
`9b99a2aba72278b95066d66965663723999ca2e58db9e57f9dcff50d0765e063`) against the raw evidence, byte
offsets, snapshot manifests/tree copy, and cited records. The quotation and measurements are exact; four
statements need correction or scoping.

## Required changes

1. **Scope the path-uniqueness claim at `:12–16`.** There is no root-level file, but the basename is not
   unique in the repository tree: besides the live evidence, the byte-identical copy at
   `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` also
   matches. Say “the single live evidence path outside snapshot archives”; the report itself later confirms
   this tree copy.

2. **Correct “No file was created, moved or renamed” at `:15–16`.** This assignment created
   `plans/work-p5-c6-l14-24-bh-s26.md`, as its own Files table and `:156` state. Use “No *other* workspace
   file was created, moved, or renamed,” or explicitly limit the statement to path resolution.

3. **Repair the byte-difference wording at `:85–88`.** L15/L21 are both 76 B and their `=` counts differ by
   four (58 versus 54), but replacing one rule with the other changes **22 byte positions**, not four bytes.
   State that the equals-sign count differs by four while total width is unchanged; do not call that a
   four-byte substitution difference.

4. **Correct the L10–L13 description at `:118–120`.** These lines are respectively **Python, Pytest, Host
   OS, and Host/uname**. The snapshot hash is L9, and the blank separator is **L14**, not part of L10–L13.
   Remove the claim that L10–L13 contain snapshot/baseline lines and the blank separator.

## Independently verified

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **1,895 B / 24 LF-terminated ASCII lines**, zero CR,
SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, MD5
`140b6bb03f8a8aab708af917bb0e6b9a`, blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked and clean.
The reported commit, birth/mtime, and mode also match.

The fenced block is exactly **L14–L24**, including empty L14/L22. Every tabulated line length and offset is
correct; the window is **948 B at offsets 946–1,893**, and L24's LF is final byte offset 1,894. The 29/27
rule counts, 369-byte warning line, L18's two spaces, L19's 12 dots/61 spaces, and L24's seven-space padding
and colon index 25 all verify.

The final manifest has 1,542 entries and the stated record; its tree copy is byte-identical. The stable
manifest has 691 entries and no such record. The cited result lines, complementary quotation windows, and
INDEX observation agree with live files.

No pytest/proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git
mutation was performed. Only this review file was replaced. The initial `memdio search` encountered a
database lock; verification proceeded from live evidence.
