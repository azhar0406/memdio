# P5-C16-CRITERIA-EXACT-AD-S26 — Criterion 16 exact text from `phase5-exit-criteria.md` (line number + byte length)

**Task:** Quote criterion 16's exact text from `phase5-exit-criteria.md`, with its line number and byte
length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 16 is on **line 20** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 16 is a single line:
`16. **No divergent shipped path or unapproved exception remains.**` It is a **pure-ASCII** line (no
non-ASCII characters). Byte length: **237 bytes** content (238 bytes including the trailing newline). There
is no trailing whitespace. The exact text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 16 line | **20** |

## Criterion 16 (verbatim, line 20)

```
16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**
```

Byte length for line 20:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 237 |
| Bytes, UTF-8 (excluding newline) | **237** |
| Bytes (including trailing `\n`) | 238 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends with `.**` — closing bold markers of `**Local-only.**` — then LF) |

## Structure of criterion 16

- **Claim:** `No divergent shipped path or unapproved exception remains`.
- **Proof:** record manual code-path review and confirm every intentional deviation has an approved entry
  in `decisions.md` and is recorded in Phase 5 evidence — i.e., the exit-criteria process must be auditable
  and every deviation must be both approved (in `decisions.md`) and evidenced.
- **Scope note:** `Local-only.`

## Read-only confirmation

`git status --porcelain --untracked-files=no` shows the two pre-existing tracked modifications ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it); no tracked file was modified by
this task. No Git-mutating command was run and no benchmark was executed. No source, test, evidence,
review, plan, index, decision or fixture file was modified by this task; the only artifact created by
this task is this report.

## Conclusion

Criterion 16 of `phase5-exit-criteria.md` is the single line **20**, quoted verbatim above. Its **byte
length is 237 bytes** (238 bytes including the trailing newline); it is pure ASCII (237 characters, no
non-ASCII characters, no trailing whitespace). It asserts that no divergent shipped path or unapproved
exception remains — a manual code-path review confirms every intentional deviation has an approved
`decisions.md` entry and is recorded in Phase 5 evidence — and is marked `Local-only.`
