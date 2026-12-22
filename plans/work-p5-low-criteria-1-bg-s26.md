# P5-LOW-CRITERIA-1-BG-S26 — Criterion 1 Exact Text Verification

**Task:** Print criterion 1 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-1-bg-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `1. **` at line **5**:

```
5: 1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

This is the identity line for criterion 1. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 11 = line 15, criterion 16 = line 20).

## Exact Text (line 5)

The line content, with line number 5 and the exact text on the line:

```
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 5 text, excluding trailing newline): **120 bytes** (`wc -L` = 120)
- **Included with trailing newline** (`sed -n '5p'` + `wc -c`): **121 bytes**

## ASCII / Non-ASCII

The line is **pure ASCII** — zero non-ASCII bytes. Verified by:

- `sed -n '5p' plans/phase5-exit-criteria.md | grep -c $'\x80'` → `0` (no bytes ≥ 0x80)
- `od -c` output showed only printable ASCII characters plus the trailing `\n`
- `LC_ALL=C grep -P '[^\x00-\x7F]'` matched nothing (grep exit 1 / no output)

## Exact Match Check

`sed -n '5p'` output matches the grep identity line exactly (character-for-character, identical bytes). No trailing whitespace, no CRLF (file is plain LF).

## Status

- Criterion 1 verified as **line 5**, pure ASCII, 120 B content / 121 B incl. newline.
- No source files were modified.
