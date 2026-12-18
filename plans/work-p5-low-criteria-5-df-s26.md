# P5-LOW-CRITERIA-5-DF-S26 — exact criterion 5 text from phase5-exit-criteria.md (live)

**Task:** Print criterion 5 exact text from `plans/phase5-exit-criteria.md` with line number;
report line-content bytes including and excluding trailing newline; report any non-ASCII bytes
with offsets and UTF-8 sequences.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git
mutation; no benchmark. Reads used `sed`/`wc`/`grep`/`od`/`python3` on the source only.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 5 is at line 9 of `plans/phase5-exit-criteria.md` (29 lines / 6,116 B total, sha256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`). It is **pure ASCII**: zero
non-ASCII bytes. Line-content bytes excluding the trailing newline = **181**; including the
trailing newline = **182**.

## Exact text (line 9)

```text
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

**Line-number confirmation:** `grep -n "^5\." plans/phase5-exit-criteria.md` matches line 9 only;
the same line carries the criterion 5 numeric marker. Line 9 is preceded by line 8
(`4. **Codec matrix…**`) and followed by line 10 (`6. **Loader contract…**`).

## Byte accounting (line 9)

| Property | Value |
|---|---|
| Line content bytes (excl trailing LF) | 181 |
| Line content bytes (incl trailing LF) | 182 |
| Newline | LF (`\n`, 1 byte) at offset 181 |
| Non-ASCII bytes | none (all 181 bytes are 0x00–0x7F) |
| Non-ASCII offsets / UTF-8 sequences | none |

Raw byte dump (`od -c`) shows only `0x20`–`0x7E` printable ASCII bytes and a single trailing
`\n`. The line number (`5.`), bold markers (`**`), inline code (backticks), the environment
variable `MEMDIO_PARITY_REQUIRE=1`, the file name `tests/test_codec_determinism.py`, the
comma/colon punctuation, and the `**Local-only.**` footer are all present as shown; no smart
quotes, em dashes, or Unicode decorations.

## Read-only confirmation

`git status --porcelain --untracked-files=no` shows only the pre-existing tracked modifications
` M status.md` and ` M memdio-issues.md` (shared-worktree baseline, present before this task). No
source or evidence file was modified; no Git-mutating command was run; no benchmark was executed.
The only new artifact is this report.

## Conclusion

Criterion 5 exact text is printed above (line 9). It is 181 bytes of pure ASCII content (182 B
including the trailing newline), with no non-ASCII bytes — so there are no offsets to report.
