# P5-LOW-CRITERIA-6-BC-S26 — Criterion 6 exact text

**Task**: Print criterion 6 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-6-bc-s26.md`.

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

Criterion 6 is **line 10** of `plans/phase5-exit-criteria.md` (verified via `grep -n "6\. \*\*"`, which returned `10:`; the pattern also matches the tail of line 20's `16. **`, so the direct line check confirms line 10 is the correct line for criterion 6).

**Exact text (135 content bytes, 136 bytes incl. trailing newline, pure ASCII):**

```
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

## Encoding check

- bytes incl newline: 136 (`wc -c`)
- content bytes (strip one trailing `\n`): 135
- non-ASCII bytes: 0 (pure ASCII)
- `cat -A` confirms a clean line ending (`$`, no trailing whitespace)
- decoded UTF-8 content (verified by Python decode):

```
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

## Note

Existence/metadata verification only — this is not a certification of the criterion's outcome. The criterion's proof is not executed in this task.

## Method

Read-only: `grep -n`, `sed -n '10p'`, `wc -c`, Python byte-length/ASCII scan and UTF-8 decode, `cat -A`, `git status --porcelain --untracked-files=no`, `sha256sum`, `stat`, `git log --oneline -1`. No files were edited.
