# Review — P5 C3 evidence command lines AV (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c3-evidence-command-lines-av-s26.md` (8,043 B / 150 lines; SHA-256
`75f35b03aff269817fd5e772f4f8131e180ca7c09c3dd0800e6cbc6c10f7092d`) against the raw evidence, all 20
offset measurements, both snapshot manifests/trees, Git metadata, and the cited consistency records. The
requested quotation and technical measurements are exact; one universal consistency claim is false.

## Required change

**Qualify or correct “No document states a different size or hash for this path” at report `:126`.**
`plans/work-p5-c3-files-s26.md:112`, `:130`, and `:236` each state **5,551 bytes** for
`c3-native-python-byte-parity-final-s24.txt`, whereas the live file is **5,516 bytes**. The four records
listed in this report's consistency table do agree with the live identity, so replace the universal claim
with that scoped statement and, preferably, disclose the three erroneous 5,551-byte entries explicitly.
The conflict concerns an old report, not the quoted evidence or this report's measured identity.

## Independently verified

`phase5-results/c3-native-python-byte-parity-final-s24.txt` is **5,516 B / 73 LF-terminated lines**, with
zero CR bytes, SHA-256 `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`, MD5
`1af5cd8a9b120ced37d4ce5dde9810a1`, HEAD blob `c26f0384ac698f46b40b2020ae26d190a78fc58f`, and the
reported tracked/clean state, commit, birth/mtime, and mode. Its sole non-ASCII code point is L1's em dash.

The fenced block reproduces **L1–L20 exactly**. Every character count, byte count, inclusive offset, and
trailing-space entry in the table matches. The window occupies content bytes 0–1,349 (1,350 B), with L20's
LF at byte 1,350; the uname double space and complete digests are preserved. L61, L72, and L73 contain the
quoted exit/verdict context, and L68 records `11 passed in 1.29s`.

The final and stable manifests have respectively 1,542 and 691 entries and no entry for this file; no
snapshot-tree copy exists. The two sibling sizes are 2,919 B and 4,562 B. The snapshot-copies, recheck,
evidence-map, and final-report-draft citations support the claims made about them. Capture-time HEAD and
live HEAD are correctly distinguished.

No proof command, test body, build, benchmark, network call, source edit, evidence edit, or Git mutation
was performed. Only this review file was written. `memdio search` succeeded.
