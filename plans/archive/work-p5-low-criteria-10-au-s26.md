# P5-LOW-CRITERIA-10-AU-S26 — Criterion 10 exact text

**Task**: Print criterion 10 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-10-au-s26.md`.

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

Criterion 10 is **line 14** of `plans/phase5-exit-criteria.md` (verified via `grep -n "10\. \*\*"`, which returned `14:`).

**Exact text (181 content bytes, 182 bytes incl. trailing newline, pure ASCII, no trailing whitespace):**

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

## Encoding check

- bytes incl newline: 182 (`wc -c`)
- content bytes (strip one trailing `\n`): 181
- non-ASCII bytes: 0
- `cat -A` confirms a clean line ending (`$`, no trailing whitespace)
- decoded UTF-8 content (verified by Python decode):

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

## Note

Existence/metadata verification only — this is not a certification of the criterion's outcome. The criterion's proof is not executed in this task.

## Method

Read-only: `grep -n`, `sed -n '14p'`, `wc -c`, Python byte-length/ASCII scan and UTF-8 decode, `cat -A`, `git status --porcelain --untracked-files=no`, `sha256sum`, `stat`, `git log --oneline -1`. No files were edited.
