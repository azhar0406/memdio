# P5-LOW-CRITERIA-5-CJ-S26 — Criterion 5 Exact Text Verification

**Task:** Print criterion 5 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-5-cj-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `5. **` at line **9**:

```
9:5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

This is the identity line for criterion 5. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 5 = line 9, criterion 6 = line 10, criterion 12 = line 16, criterion 13 = line 17, criterion 16 = line 20).

## Exact Text (line 9)

The line content, with line number 9 and the exact text on the line:

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 9 text, excluding trailing newline): **181 bytes**
- **Included with trailing newline** (`sed -n '9p'` + `wc -c`): **182 bytes**
- (Character count: 181 chars; pure ASCII so char count equals byte count.)

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '9p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 0 lines
- `od -c` shows only printable ASCII plus the trailing `\n`
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '9p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF; the `\n` shown in `od -c` is the line terminator).

## Status

- Criterion 5 verified as **line 9**, pure ASCII (181 B content / 182 B incl. newline).
- No source files were modified.
