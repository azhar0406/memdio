# P5-LOW-CRITERIA-15-SA-S26 — Criterion 15 Exact Text Verification

**Task:** Print criterion 15 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-15-sa-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines, 6,116 bytes)
- File sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git status --porcelain --untracked-files=no`: 3 tracked modifications (`decisions.md`, `memdio-issues.md`, `status.md`); the report source file `plans/phase5-exit-criteria.md` is tracked and clean
- The file is pure ASCII overall EXCEPT where it contains curly double quotes; criterion 15 uses U+201C and U+201D

## Line Identification

The source file contains exactly one line beginning with `15. **` at line **19**:

```
19:15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

This is the identity line for criterion 15. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 3 = line 7, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 7 = line 11, criterion 8 = line 12, criterion 9 = line 13, criterion 10 = line 14, criterion 11 = line 15, criterion 12 = line 16, criterion 13 = line 17, criterion 14 = line 18, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 19)

The line content, with line number 19 and the exact bytes on the line:

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

(plain LF line ending; no CRLF, no trailing whitespace)

## Byte Counts

- **Content bytes** (line 19 text, excluding trailing newline): **241 bytes**
- **Included with trailing newline** (`sed -n '19p'` | `wc -c`): **242 bytes**
- Character count: 237 chars (5 of them are the two 3-byte curly quotes, hence 237 chars = 241 bytes)
- LF: 1; CR: 0; trailing spaces: 0

## Non-ASCII Bytes

Two lines were flagged by `LC_ALL=C grep -P '[^\x00-\x7F]'` (line 19 and line 18). The line contains two 3-byte non-ASCII sequences:

- offset **192**: bytes `0xE2 0x80 0x9C` = UTF-8 **U+201C** (left double quotation mark “)
- offset **213**: bytes `0xE2 0x80 0x9D` = UTF-8 **U+201D** (right double quotation mark ”)

## Exact Match Check

- `sed -n '19p' plans/phase5-exit-criteria.md | sha256sum` → `550b89f78c799d0b2295c51f1cf15e0a6902c5a6d3fe901385869c560e3446fd`
- Content-only sha256 (excluding trailing LF) → `2af3d113a9e39cf7842493de547512059b0bf2f68df2e0bae626ccf736cb32f3`
- `git ls-files --error-unmatch plans/phase5-exit-criteria.md` → tracked (`plans/phase5-exit-criteria.md`)
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty (clean)
- File sha256 (full file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Line content grep-verified against the live file: byte-identical
- `cat -A` confirms a plain LF `$` ending with no trailing spaces

## Status

- Criterion 15 verified as **line 19**, 241 B content / 242 B incl. LF, two 3-byte non-ASCII curly quotes (offsets 192 and 213).
- No source files were modified.
