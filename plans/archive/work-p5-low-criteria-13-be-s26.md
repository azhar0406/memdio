# P5-LOW-CRITERIA-13-BE-S26 — Criterion 13 exact text

**Task**: Print criterion 13 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-13-be-s26.md`.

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

Criterion 13 is **line 17** of `plans/phase5-exit-criteria.md` (verified via `grep -n "13\. \*\*"`, which returned `17:` — a single match).

**Exact text (340 content bytes, 341 bytes incl. trailing newline, 7 non-ASCII bytes):**

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

## Encoding check

- bytes incl newline: 341 (`wc -c`)
- content bytes (strip one trailing `\n`): 340
- non-ASCII bytes: 7, in three UTF-8 sequences:
  - byte offsets 119–120 (`0xc3 0x97`): U+00D7 multiplication sign “×”
  - byte offsets 133–135 (`0xe2 0x80 0x93`): U+2013 en dash “–”
  - byte offsets 141–142 (`0xc3 0x97`): U+00D7 multiplication sign “×”
- `cat -A` confirms a clean line ending (`$`, no trailing whitespace); the “×” signs appear as `M-CM-^W` and the en dash as `M-bM-^@M-^S`
- decoded UTF-8 content (verified by Python decode):

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

## Note

Existence/metadata verification only — this is not a certification of the criterion's outcome. The criterion's proof is not executed in this task.

## Method

Read-only: `grep -n`, `sed -n '17p'`, `wc -c`, Python byte-length/ASCII scan and UTF-8 decode, `cat -A`, `git status --porcelain --untracked-files=no`, `sha256sum`, `stat`, `git log --oneline -1`. No files were edited.
