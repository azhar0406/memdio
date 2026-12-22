# P5-LOW-CRITERIA-8-CH-S26 — Criterion 8 Exact Text Verification

**Task:** Print criterion 8 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-8-ch-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `8. **` at line **12**:

```
12: 8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

This is the identity line for criterion 8. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 11 = line 15, criterion 16 = line 20, criterion 8 = line 12). Line 13 is a separate scope-note line (non-ASCII, not part of criterion 8).

## Exact Text (line 12)

The line content, with line number 12 and the exact text on the line:

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 12 text, excluding trailing newline): **292 bytes** (`wc -L` = 292)
- **Included with trailing newline** (`sed -n '12p'` + `wc -c`): **293 bytes**

## ASCII / Non-ASCII

The line is **pure ASCII** — zero non-ASCII bytes. Verified by:

- `sed -n '12p' plans/phase5-exit-criteria.md | grep -c $'\x80'` → `0` (no bytes ≥ 0x80)
- `od -c` output showed only printable ASCII characters plus the trailing `\n`
- `LC_ALL=C grep -P '[^\x00-\x7F]'` matched nothing (grep exit 1 / no output)

## Exact Match Check

`sed -n '12p'` output matches the grep identity line exactly (character-for-character, identical bytes). No trailing whitespace, no CRLF (file is plain LF).

## Status

- Criterion 8 verified as **line 12**, pure ASCII, 292 B content / 293 B incl. newline.
- No source files were modified.
