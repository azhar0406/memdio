# P5-LOW-CRITERIA-3-DC-S26 — exact criterion 3 text from phase5-exit-criteria.md (live)

**Task:** Print criterion 3 exact text from `plans/phase5-exit-criteria.md` with line number;
report line-content bytes including and excluding trailing newline; report any non-ASCII bytes
with offsets and UTF-8 sequences.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git
mutation; no benchmark. Reads used `sed`/`wc`/`grep`/`od`/`python3` on the source only.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 3 is at line 7 of `plans/phase5-exit-criteria.md` (29 lines / 6,116 B total, sha256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`). It is **pure ASCII**: zero
non-ASCII bytes. Line-content bytes excluding the trailing newline = **171**; including the
trailing newline = **172**.

## Exact text (line 7)

```text
3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
```

**Line-number confirmation:** `grep -n "^3\." plans/phase5-exit-criteria.md` matches line 7 only;
the same line carries the criterion 3 numeric marker. Line 7 is preceded by line 6
(`2. **Rust byte parity passes…**`) and followed by line 8
(`4. **Codec matrix…**`).

## Byte accounting (line 7)

| Property | Value |
|---|---|
| Line content bytes (excl trailing LF) | 171 |
| Line content bytes (incl trailing LF) | 172 |
| Newline | LF (`\n`, 1 byte) at offset 171 |
| Non-ASCII bytes | none (all 171 bytes are 0x00–0x7F) |
| Non-ASCII offsets / UTF-8 sequences | none |

Raw byte dump (`od -c`) shows only `0x20`–`0x7E` printable ASCII bytes and a single trailing
`\n`. The line number (`3.`), bold markers (`**`), inline code (backticks), the file name
`tests/test_native_python_byte_parity.py`, and the `**Local-only.**` footer are all present as
shown; no smart quotes, em dashes, or Unicode decorations.

## Read-only confirmation

`git status --porcelain --untracked-files=no` shows only the pre-existing tracked modifications
` M status.md` and ` M memdio-issues.md` (shared-worktree baseline, present before this task). No
source or evidence file was modified; no Git-mutating command was run; no benchmark was executed.
The only new artifact is this report.

## Conclusion

Criterion 3 exact text is printed above (line 7). It is 171 bytes of pure ASCII content (172 B
including the trailing newline), with no non-ASCII bytes — so there are no offsets to report.
