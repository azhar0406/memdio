# P5-LOW-CRITERIA-5-CS-S26 — Criterion 5 Exact Text Verification

**Task:** Print criterion 5 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-5-cs-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 bytes, HEAD `e1b9066`) contains exactly one line beginning with `5. **` at line **9**:

```
9:5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

This is the identity line for criterion 5. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 3 = line 7, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 7 = line 11, criterion 8 = line 12, criterion 9 = line 13, criterion 10 = line 14, criterion 11 = line 15, criterion 12 = line 16, criterion 13 = line 17, criterion 14 = line 18, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 9)

The line content, with line number 9 and the exact text on the line:

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 9 text, excluding trailing newline): **181 bytes**
- **Included with trailing newline** (`sed -n '9p'` + `wc -c`): **182 bytes**
- (Character count: 181 chars; pure ASCII so char count equals byte count. The `od -c` tail shows the line ends `l y . * * \n` — no CRLF, no trailing whitespace.)

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '9p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 0 lines (grep exit 1)
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '9p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF).

- `sed -n '9p' plans/phase5-exit-criteria.md | sha256sum` → `1b1d4c5051bd6cdcb81f4166a562a5023fd0d170e620721dfd3ecc325620c4c3`
- `git ls-files plans/phase5-exit-criteria.md` → tracked
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty (clean)

## Status

- Criterion 5 verified as **line 9**, pure ASCII (181 B content / 182 B incl. newline).
- No source files were modified.
