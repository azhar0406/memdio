# P5-LOW-CRITERIA-11-BG-S26 — Criterion 11 Exact Text Verification

**Task:** Print criterion 11 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-11-bg-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `11. **` at line **15**:

```
15: 11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

This is the identity line for criterion 11. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 11 = line 15, criterion 16 = line 20).

## Exact Text (line 15)

The line content, with line number 15 and the exact text on the line:

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 15 text, excluding trailing newline): **165 bytes** (`wc -L` = 165)
- **Included with trailing newline** (`sed -n '15p'` + `wc -c`): **166 bytes**

## ASCII / Non-ASCII

The line is **pure ASCII** — zero non-ASCII bytes. Verified by:

- `sed -n '15p' plans/phase5-exit-criteria.md | grep -c $'\x80'` → `0` (no bytes ≥ 0x80)
- `od -c` output showed only printable ASCII characters plus the trailing `\n`
- `LC_ALL=C grep -P '[^\x00-\x7F]'` matched nothing (grep exit 1 / no output)

## Exact Match Check

`sed -n '15p'` output matches the grep identity line exactly (character-for-character, identical bytes). No trailing whitespace, no CRLF (file is plain LF).

## Status

- Criterion 11 verified as **line 15**, pure ASCII, 165 B content / 166 B incl. newline.
- No source files were modified.
