# P5-LOW-CRITERIA-5-AU-S26 — Criterion 5 exact text

**Task**: Print criterion 5 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-5-au-s26.md`.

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

Criterion 5 is **line 9** of `plans/phase5-exit-criteria.md` (verified via `grep -n "5\. \*\*"`, which returned `9:`; line 19 also matched the pattern because it begins with `15. **`, but line 9 is the sole bare `5. ` criterion).

**Exact text (181 content bytes, 182 bytes incl. trailing newline, pure ASCII, no trailing whitespace):**

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

## Encoding check

- bytes incl newline: 182 (`wc -c`)
- content bytes (strip one trailing `\n`): 181
- non-ASCII bytes: 0
- `cat -A` confirms a clean line ending (`$`, no trailing whitespace)
- decoded UTF-8 content (verified by Python decode):

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

## Note

Existence/metadata verification only — this is not a certification of the criterion's outcome. The criterion's proof is not executed in this task.

## Method

Read-only: `grep -n`, `sed -n '9p'`, `wc -c`, Python byte-length/ASCII scan and UTF-8 decode, `cat -A`, `git status --porcelain --untracked-files=no`, `sha256sum`, `stat`, `git log --oneline -1`. No files were edited.
