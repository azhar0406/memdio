# P5-LOW-CRITERIA-11-RS-S26 — Criterion 11 Exact Text Verification

**Task:** Print criterion 11 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-11-rs-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines, 6,116 bytes)
- File sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git status --porcelain --untracked-files=no`: 3 tracked modifications (`decisions.md`, `memdio-issues.md`, `status.md`); the report source file is tracked and clean
- The file is pure ASCII overall

## Line Identification

The source file contains exactly one line beginning with `11. **` at line **15**:

```
15:11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

This is the identity line for criterion 11. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 3 = line 7, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 7 = line 11, criterion 8 = line 12, criterion 9 = line 13, criterion 10 = line 14, criterion 11 = line 15, criterion 12 = line 16, criterion 13 = line 17, criterion 14 = line 18, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 15)

The line content, with line number 15 and the exact text on the line:

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

(plain LF line ending; no CRLF, no trailing whitespace)

## Byte Counts

- **Content bytes** (line 15 text, excluding trailing newline): **165 bytes**
- **Included with trailing newline** (`sed -n '15p'` | `wc -c`): **166 bytes**
- Character count: 165 chars; pure ASCII so char count equals byte count.

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '15p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` → matched 0 lines (exit 1)
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '15p'` output matches the grep identity line exactly (character-for-character, identical bytes).

- `sed -n '15p' plans/phase5-exit-criteria.md | sha256sum` → `75b71d5818786c0e3c6b8a89f09d6401035f58aa5846c10f9ef579986253b056`
- `git ls-files plans/phase5-exit-criteria.md` → tracked (`plans/phase5-exit-criteria.md`)
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty (clean)
- File sha256 (full file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Line content grep-verified against the live file: byte-identical

## Status

- Criterion 11 verified as **line 15**, pure ASCII (165 B content / 166 B incl. LF).
- No source files were modified.
