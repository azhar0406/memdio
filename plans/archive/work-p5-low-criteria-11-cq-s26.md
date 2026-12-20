# P5-LOW-CRITERIA-11-CQ-S26 — Criterion 11 Exact Text Verification

**Task:** Print criterion 11 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-11-cq-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines, HEAD `e1b9066`) contains exactly one line beginning with `11. **` at line **15**:

```
15:11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

This is the identity line for criterion 11. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 3 = line 7, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 7 = line 11, criterion 8 = line 12, criterion 9 = line 13, criterion 10 = line 14, criterion 11 = line 15, criterion 12 = line 16, criterion 13 = line 17, criterion 14 = line 18, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 15)

The line content, with line number 15 and the exact text on the line:

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 15 text, excluding trailing newline): **165 bytes**
- **Included with trailing newline** (`sed -n '15p'` + `wc -c`): **166 bytes**
- (Character count: 165 chars; pure ASCII so char count equals byte count. The `od -c` tail shows the line ends `l y . * * \\n` — no CRLF, no trailing whitespace.)

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '15p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 0 lines (grep exit 1)
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '15p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF).

- `sed -n '15p' plans/phase5-exit-criteria.md | sha256sum` → `75b71d5818786c0e3c6b8a89f09d6401035f58aa5846c10f9ef579986253b056`
- `git ls-files plans/phase5-exit-criteria.md` → tracked
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty (clean)

## Status

- Criterion 11 verified as **line 15**, pure ASCII (165 B content / 166 B incl. newline).
- No source files were modified.
