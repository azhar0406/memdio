# P5-LOW-CRITERIA-8-CY-S26 — exact criterion 8 text from phase5-exit-criteria.md (live)

**Task:** Print criterion 8 exact text from `plans/phase5-exit-criteria.md` with line number;
report line-content bytes including and excluding trailing newline; report any non-ASCII bytes
with offsets and UTF-8 sequences.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git
mutation; no benchmark. Reads used `sed`/`wc`/`grep`/`od`/`python3` on the source only.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 8 is at line 12 of `plans/phase5-exit-criteria.md` (29 lines / 6,116 B total, sha256
`3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`). It is **pure ASCII**: zero
non-ASCII bytes. Line-content bytes excluding the trailing newline = **292**; including the
trailing newline = **293**.

## Exact text (line 12)

```text
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

**Line-number confirmation:** `grep -n "8\." plans/phase5-exit-criteria.md` matches line 12 only;
the same line matches criterion 8's numeric marker (`8.`) in the source (line 12). Line 12 is the
line preceded by line 11 (`7. **Opt-out/fallback leg…`) and followed by line 13 (`9. **Parity
acceptance…**`).

## Byte accounting (line 12)

| Property | Value |
|---|---|
| Line content bytes (excl trailing LF) | 292 |
| Line content bytes (incl trailing LF) | 293 |
| Newline | LF (`\n`, 1 byte) at offset 292 |
| Non-ASCII bytes | none (all 292 bytes are 0x00–0x7F) |
| Non-ASCII offsets / UTF-8 sequences | none |

Raw byte dump (`od -c`) shows only `0x20`–`0x7E` printable ASCII bytes and a single trailing
`\n`. `.py` file name and all punctuation are present as shown; no smart quotes, em dashes, or
Unicode decorations.

## Read-only confirmation

`git status --porcelain --untracked-files=no` shows only the pre-existing tracked modifications
` M status.md` and ` M memdio-issues.md` (shared-worktree baseline, present before this task). No
source or evidence file was modified; no Git-mutating command was run; no benchmark was executed.
The only new artifact is this report.

## Conclusion

Criterion 8 exact text is printed above (line 12). It is 292 bytes of pure ASCII content (293 B
including the trailing newline), with no non-ASCII bytes — so there are no offsets to report.
