# P5-C15-CRITERIA-EXACT-AC-S26 — Criterion 15 exact text from `phase5-exit-criteria.md` (line number + byte length)

**Task:** Quote criterion 15's exact text from `phase5-exit-criteria.md`, with its line number and byte
length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 15 is on **line 19** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 15 is a single line:
`15. **Shipped parity documentation matches the test suite.**` It is a **mostly-ASCII** line — it
contains **no em dashes** (U+2014) but **two curly double-quote characters** (U+201C `"` and U+201D `"`)
wrapping `approximate parity`. Byte length: **241 bytes** content (242 bytes including the trailing
newline). There is no trailing whitespace. The exact text is quoted verbatim below.

> Note on counts: `wc -c` reports **bytes** (241 content bytes + 1 newline = 242). `tr -d '\n' | wc -c`
> also counts bytes (241), **not** characters. The true **character** count, from the decoded UTF-8 string,
> is **237**. The 4-byte excess over the character count is exactly the two curly quotes, each 3 bytes for
> 1 character (+2 bytes each → +4).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 15 line | **19** |

## Criterion 15 (verbatim, line 19)

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no "approximate parity" wording. **Local-only.**
```

The `"` around `approximate parity` are **curly/smart double quotes** (U+201C and U+201D), not straight
ASCII double quotes.

Byte length for line 19:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 237 |
| Bytes, UTF-8 (excluding newline) | **241** |
| Bytes (including trailing `\n`) | 242 |
| Em dashes (U+2014, `—`) | 0 |
| Curly double quotes (U+201C / U+201D) | 2 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 15

- **Claim:** `Shipped parity documentation matches the test suite`.
- **Proof:** a set-equality check confirms filenames listed in `PARITY.md` equal the existing
  `tests/test_*parity*.py` files; confirm no `approximate parity` wording (the phrase is wrapped in curly
  double quotes in the source).
- **Scope note:** `Local-only.`

This is consistent with the criterion-15 evidence in `c15-parity-doc-set-equality.txt` (task
P5-C15-VERDICT-VERIFY-Y-S26), where the forbidden-wording grep
`grep -niE 'approximate[[:space:]]+parity' PARITY.md` was expected to find no matches — the same
`approximate parity` phrase appears here in the exit-criteria proof clause.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 15 of `phase5-exit-criteria.md` is the single line **19**, quoted verbatim above. Its **byte
length is 241 bytes** (242 bytes including the trailing newline; 237 characters). It contains no em dashes
but two curly double-quotes (U+201C/U+201D) around `approximate parity`, with no trailing whitespace. It
asserts that shipped parity documentation matches the test suite — a set-equality check confirms
`PARITY.md` filenames equal the existing `tests/test_*parity*.py` files, with no `approximate parity`
wording — and is marked `Local-only.`
