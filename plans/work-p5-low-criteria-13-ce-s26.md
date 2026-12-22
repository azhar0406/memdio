# P5-LOW-CRITERIA-13-CE-S26 — Criterion 13 Exact Text Verification

**Task:** Print criterion 13 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-13-ce-s26.md`.

## Line Identification

The source file `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines / 6,116 B, sha256 `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`, last commit `e1b9066` "wip(s24): final worker outputs and status before close") contains exactly one line beginning with `13. **` at line **17**:

```
17: 13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

This is the identity line for criterion 13. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 11 = line 15, criterion 13 = line 17).

## Exact Text (line 17)

The line content, with line number 17 and the exact text on the line:

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

## Byte Counts

- **Content bytes** (line 17 text, excluding trailing newline): **340 bytes**
- **Included with trailing newline** (`sed -n '17p'` + `wc -c`): **341 bytes**
- (Character count, for reference: 336 chars. `wc -L` reports 333; byte counts above are reported separately.)

## Non-ASCII Bytes

The line contains **3 non-ASCII characters** (4 non-ASCII bytes across 3 sequences). Reported explicitly with byte offsets (0-based, into the raw line bytes) and UTF-8 sequences:

| Char | Hex (U+) | Byte offset(s) in raw line | UTF-8 bytes |
|------|----------|---------------------------|-------------|
| × (U+00D7) | U+00D7 | 119-120 | 0xC3 0x97 |
| – (U+2013) | U+2013 | 133-135 | 0xE2 0x80 0x93 |
| × (U+00D7) | U+00D7 | 141-142 | 0xC3 0x97 |

(`od -c` output showed `303 227` for each ×, and `342 200 223` for the en dash; `cat -A` showed `M-CM-^W` for each × and `M-bM-^@M-^S` for the en dash.)

## ASCII / Non-ASCII

Verified by:

- `sed -n '17p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` matched the line (one match)
- `od -c` output showed printable ASCII plus the three multi-byte non-ASCII sequences and the trailing `\n`
- Python byte scan: bytes ≥ 0x80 appear only at offsets 119, 120, 133, 134, 135, 141, 142 (all within the three sequences above)

## Exact Match Check

`sed -n '17p'` output matches the grep identity line exactly (character-for-character, identical bytes — verified byte-for-byte via `sha256sum`). No trailing whitespace, no CRLF (file is plain LF; the `\n` shown in `od -c` is the line terminator).

## Status

- Criterion 13 verified as **line 17**, with 3 non-ASCII characters (2 × U+00D7, 1 en dash U+2013), 340 B content / 341 B incl. newline.
- No source files were modified.
