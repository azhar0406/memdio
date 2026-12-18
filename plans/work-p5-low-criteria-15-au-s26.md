# P5-LOW-CRITERIA-15-AU-S26 — Criterion 15 exact text

**Task**: Print criterion 15 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-15-au-s26.md`.

## Identity

- File: `/home/node/work/memdio/plans/phase5-exit-criteria.md`
- Path (tracked): `plans/phase5-exit-criteria.md`
- Total lines: 29
- Total bytes: 6,116
- sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- mtime: `2026-12-16 12:49:57.732389290 +0000`
- Last commit: `c1ec536` ("docs(phase5): exit criteria, plans, reviews, reports and session status")
- Working tree: tracked clean (`git status --porcelain --untracked-files=no` returned empty for this file)

## Line verified

Criterion 15 is **line 19** of `plans/phase5-exit-criteria.md` (verified via `grep -n "15\. \*\*"`, which returned `19:`).

**Exact text (241 content bytes, 242 bytes incl. trailing newline, UTF-8 with 6 non-ASCII bytes, no trailing whitespace):**

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

## Encoding check

- bytes incl newline: 242 (`wc -c`)
- content bytes (strip one trailing `\n`): 241
- non-ASCII bytes: 6 — `“` (U+201C, 3 bytes, 1×) and `”` (U+201D, 3 bytes, 1×) = 6 total
- `od -c` confirms a clean line ending (`\n`, no trailing whitespace ` $`)
- decoded UTF-8 content (verified by `strace`-free Python decode):

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

## Note

Existence/metadata verification only — this is not a certification of the criterion's outcome. The criterion's proof is not executed in this task.

## Method

Read-only: `sed -n '19p'`, `od -c`, `wc -c`/`wc -m`, Python byte-length/ASCII scan and UTF-8 decode, `grep -n`, `git status --porcelain --untracked-files=no`, `sha256sum`, `stat`, `git log --oneline -1`. No files were edited.
