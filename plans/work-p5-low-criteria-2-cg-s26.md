# P5-LOW-CRITERIA-2-CG-S26 — Criterion 2 Exact Text Verification

**Task:** Print criterion 2 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-2-cg-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `2. **` at line **6**:

```
6:2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
```

This is the identity line for criterion 2. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 11 = line 15, criterion 13 = line 17, criterion 16 = line 20).

## Exact Text (line 6)

The line content, with line number 6 and the exact text on the line:

```
2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
```

## Byte Counts

- **Content bytes** (line 6 text, excluding trailing newline): **122 bytes**
- **Included with trailing newline** (`sed -n '6p'` + `wc -c`): **123 bytes**
- (Character count: 122 chars; pure ASCII so char count equals byte count.)

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '6p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched 0 lines
- `od -c` shows only printable ASCII plus the trailing `\n`
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '6p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF; the `\n` shown in `od -c` is the line terminator).

## Status

- Criterion 2 verified as **line 6**, pure ASCII (122 B content / 123 B incl. newline).
- No source files were modified.
