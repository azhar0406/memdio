# P5-LOW-CRITERIA-6-BG-S26 — Criterion 6 Exact Text Verification

**Task:** Print criterion 6 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-6-bg-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `6. **` at line **10**:

```
10: 6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

This is the identity line for criterion 6. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 11 = line 15, criterion 16 = line 20, criterion 6 = line 10).

## Exact Text (line 10)

The line content, with line number 10 and the exact text on the line:

```
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 10 text, excluding trailing newline): **135 bytes** (`wc -L` = 135)
- **Included with trailing newline** (`sed -n '10p'` + `wc -c`): **136 bytes**

## ASCII / Non-ASCII

The line is **pure ASCII** — zero non-ASCII bytes. Verified by:

- `sed -n '10p' plans/phase5-exit-criteria.md | grep -c $'\x80'` → `0` (no bytes ≥ 0x80)
- `od -c` output showed only printable ASCII characters plus the trailing `\n`
- `LC_ALL=C grep -P '[^\x00-\x7F]'` matched nothing (grep exit 1 / no output)

## Exact Match Check

`sed -n '10p'` output matches the grep identity line exactly (character-for-character, identical bytes). No trailing whitespace, no CRLF (file is plain LF).

## Status

- Criterion 6 verified as **line 10**, pure ASCII, 135 B content / 136 B incl. newline.
- No source files were modified.
