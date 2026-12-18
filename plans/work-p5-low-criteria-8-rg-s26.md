# P5-LOW-CRITERIA-8-RG-S26 — Criterion 8 Exact Text Verification

**Task:** Print criterion 8 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-8-rg-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `8. **` at line **12**:

```
12:8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

This is the identity line for criterion 8. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 3 = line 7, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 7 = line 11, criterion 8 = line 12, criterion 9 = line 13, criterion 10 = line 14, criterion 11 = line 15, criterion 12 = line 16, criterion 13 = line 17, criterion 14 = line 18, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 12)

The line content, with line number 12 and the exact text on the line:

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 12 text, excluding trailing newline): **292 bytes**
- **Included with trailing newline** (`sed -n '12p'` | `wc -c`): **293 bytes**
- (Character count: 292 chars; pure ASCII so char count equals byte count.)

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '12p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 0 lines
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '12p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF).

- `sed -n '12p' plans/phase5-exit-criteria.md | sha256sum` → `4170a377e937e9729b704be18f96997bc3de17c4bcfbb3b7c7d6f2dbf6c686bf`
- `git ls-files plans/phase5-exit-criteria.md` → tracked
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty (clean)
- File sha256 (full file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`

## Status

- Criterion 8 verified as **line 12**, pure ASCII (292 B content / 293 B incl. newline).
- No source files were modified.
