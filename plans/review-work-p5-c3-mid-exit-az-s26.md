# Review — P5 C3 mid exit AZ (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c3-mid-exit-az-s26.md` (9,457 B; SHA-256
`d7b960844b06105f9e2066412d67cd2d59368ef881ad474267e6cb614d185aba`) against the raw evidence, all 19
quoted lines and offset rows, Git metadata, capture ordering, and cited records. The requested quotation and
technical measurements are exact; two statements and two pinpoint citations need correction.

## Required changes

1. **Qualify “No document states a different size or hash for this path” at report `:133`.** The earlier
   `plans/work-p5-c3-files-s26.md` (created 13:18:40Z, before this report's 17:22:32Z) records **5,551 B**
   for this same path at `:57`, `:112`, `:130`, and `:236`; the live file is **5,516 B**. Its hash agrees,
   but its size does not. Scope the sentence to the records cited in this report and disclose the old
   erroneous size rows if making a repository-wide consistency statement.

2. **Scope “No file was created, moved or renamed” at `:17`.** The report's own Files table at `:156` says
   this report was created. State that no source/evidence path was created, moved, or renamed while
   resolving the assignment; only the report was created.

3. **Repair two incomplete pinpoint citations.** At `:15–16`,
   `work-p5-c3-evidence-command-lines-av-s26.md:109–111` contains the L61/L72/L73 quotations, not the path;
   cite its `:15` (or another path-bearing line) for canonical-path resolution. At `:129`,
   `work-p5-c3-evidence-copies-u-s26.md:74,109` supports the tail and capture context, but “0 snapshot
   copies” is supported by its `:75` (`Copies | none`) and the post-freeze explanation at `:77–81`. Add
   those lines. The underlying path, zero-copy, and timestamp claims are true.

## Independently verified

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **5,516 B / 73 LF-terminated lines**, with
zero CR, SHA-256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, MD5
`1af5cd8a9b120ced37d4ce5dde9810a1`, and one em dash on L1 outside the ASCII window. Its blob, tracked/clean
state, single commit, timestamps, and mode match. The canonical basename is unique and there is no snapshot
copy or manifest entry.

The fenced block reproduces **L55–L73 exactly**, including blank L65/L69, two-space indents on L66/L72/L73,
11 progress dots, the 80-`=` rule, and final `C3-VERDICT=PASS`. Every character/byte count, inclusive offset,
and leading/trailing-space value matches. Content bytes 4,230–5,514 total **1,285 B**; L73's LF is byte
5,515, making the full window **1,286 B**. The semantic reading and C2 comparison (72 passed versus C3's
11) are accurate. The six cited consistency records otherwise support their claims.

The “no prior record quotes L55–L73 as a block” clause is capture-valid: no pre-existing report contained
the complete block at 17:22:32Z. All 23 currently matching complete blocks were created afterward and do
not invalidate the original statement.

No proof command, pytest body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. `memdio search` succeeded.
