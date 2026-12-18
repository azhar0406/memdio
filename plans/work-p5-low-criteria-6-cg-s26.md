# P5-LOW-CRITERIA-6-CG-S26 — Criterion 6 Exact Text Verification

**Task:** Print criterion 6 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-6-cg-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `6. **` at line **10**:

```
10:6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

This is the identity line for criterion 6. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 6 = line 10, criterion 11 = line 15, criterion 13 = line 17, criterion 16 = line 20).

## Exact Text (line 10)

The line content, with line number 10 and the exact text on the line:

```
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 10 text, excluding trailing newline): **135 bytes**
- **Included with trailing newline** (`sed -n '10p'` + `wc -c`): **136 bytes**
- (Character count: 135 chars; pure ASCII so char count equals byte count.)

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '10p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 0 lines
- `od -c` shows only printable ASCII plus the trailing `\n`
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '10p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF; the `\n` shown in `od -c` is the line terminator).

## Status

- Criterion 6 verified as **line 10**, pure ASCII (135 B content / 136 B incl. newline).
- No source files were modified.
