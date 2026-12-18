# P5-LOW-CRITERIA-15-CL-S26 — Criterion 15 Exact Text Verification

**Task:** Print criterion 15 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-15-cl-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `15. **` at line **19**:

```
19:15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

This is the identity line for criterion 15. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 19)

The line content, with line number 19 and the exact text on the line:

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 19 text, excluding trailing newline): **241 bytes**
- **Included with trailing newline** (`sed -n '19p'` + `wc -c`): **242 bytes**
- **Character count**: 237 chars (241 bytes > 237 chars; the difference is 3 bytes × 2 curly quotes = 6 bytes of multi-byte UTF-8, so 241 - 237 = 4? Let me be precise: each curly quote is 3 bytes in UTF-8 but counts as 1 char, so 2 quotes contribute 3-1=2 bytes each = 4 extra bytes: 237 + 4 = 241. Correct.)

## Non-ASCII Bytes

The line contains two non-ASCII characters, both curly quotes, UTF-8 3-byte sequences:

- Offset 192: bytes `0xe2 0x80 0x9c` (U+201C LEFT DOUBLE QUOTATION MARK, “)
- Offset 213: bytes `0xe2 0x80 0x9d` (U+201D RIGHT DOUBLE QUOTATION MARK, ”)

Checks: `sed -n '19p' | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 1 line; Python byte scan found exactly these two 3-byte sequences and no other bytes ≥ 0x80.

## Exact Match Check

`sed -n '19p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF; the `\n` in `od -c`-style output is the line terminator).

## Status

- Criterion 15 verified as **line 19**, 241 B content / 242 B incl. newline (237 chars); 2 non-ASCII curly-quote characters (6 bytes: U+201C at offset 192, U+201D at offset 213).
- No source files were modified.
