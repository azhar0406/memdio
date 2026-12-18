# P5-README-SIZE-FIX-S26 — Root README.md size/line count (revised)

**Task**: Record root `README.md` exact size and line count, correcting the stale 14,336-byte claims from the original report. Revised per review `plans/review-work-p5-readme-size-s26.md` (CHANGES_REQUESTED).

## Identity

- File: `/home/node/work/memdio/README.md`
- Path (tracked): `README.md`
- Ownership/mode: `root root`, `-rw-r--r--` (0644)
- Size: **13,663 bytes** (`ls -l` / `stat`)
- Line count: **353 newline-terminated lines** (`wc -l`)
- sha256: `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`
- mtime: `2026-12-16 12:27:45.368210207 +0000`
- Last commit: `27976d7` ("feat(phase4): complete the remote repeat cells and the four-cell parity record")
- Working tree: tracked clean (`git status --porcelain --untracked-files=no -- README.md` returned empty)

## Live-verified quantities

- 13,663 bytes total (13,663 B = 13.34 KiB / 13663/1024 = 13.34 KiB)
- 353 lines
- 79 blank lines
- 274 nonblank lines
- Average bytes per line (incl newline): 38.71 (13,663 / 353)

(The earlier report's 14,336-byte figure is stale/incorrect; this revised file uses the live 13,663-byte size. Byte size and line count are stated separately, unrounded.)

## Method

Read-only verification: `ls -l`, `wc -l`, `sha256sum`, `stat`, `git log --oneline -1`, `git status --porcelain --untracked-files=no`, plus a Python splitlines scan for blank/nonblank/avg-byte-per-line counts. No files were edited.

## Note

Existence/metadata verification only — not a certification of the README's content quality. No content-quality judgments are included in this report.
