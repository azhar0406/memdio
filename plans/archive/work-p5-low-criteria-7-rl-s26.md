# P5-LOW-CRITERIA-7-RL-S26 — Criterion 7 Exact Text Verification

**Task:** Print criterion 7 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-7-rl-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `plans/phase5-exit-criteria.md` (tracked, plain LF, 29 lines, 6,116 bytes)
- File sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git status --porcelain --untracked-files=no`: 3 tracked modifications (`decisions.md`, `memdio-issues.md`, `status.md`); the report source file is tracked and clean
- The file is pure ASCII overall

## Line Identification

The source file contains exactly one line beginning with `7. **` at line **11**:

```
11:7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

This is the identity line for criterion 7. Criterion number ≠ line number in this file (criterion 1 = line 5, criterion 2 = line 6, criterion 3 = line 7, criterion 4 = line 8, criterion 5 = line 9, criterion 6 = line 10, criterion 7 = line 11, criterion 8 = line 12, criterion 9 = line 13, criterion 10 = line 14, criterion 11 = line 15, criterion 12 = line 16, criterion 13 = line 17, criterion 14 = line 18, criterion 15 = line 19, criterion 16 = line 20).

## Exact Text (line 11)

The line content, with line number 11 and the exact text on the line:

```
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

(plain LF line ending; no CRLF, no trailing whitespace)

## Byte Counts

- **Content bytes** (line 11 text, excluding trailing newline): **197 bytes**
- **Included with trailing newline** (`sed -n '11p'` | `wc -c`): **198 bytes**
- Character count: 197 chars; pure ASCII so char count equals byte count.

## Non-ASCII Bytes

None. The line is pure ASCII:

- `sed -n '11p' plans/phase5-exit-criteria.md | LC_ALL=C grep -P '[^\x00-\x7F]'` → matched 0 lines (exit 1)
- Python byte scan: no bytes ≥ 0x80

## Exact Match Check

`sed -n '11p'` output matches the grep identity line exactly (character-for-character, identical bytes).

- `sed -n '11p' plans/phase5-exit-criteria.md | sha256sum` → `9fe5b35db1aab3bcb97b915ea8af232b0ef6a32f9e9fa0aff4bb08376a0df807`
- `git ls-files plans/phase5-exit-criteria.md` → tracked
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty (clean)
- File sha256 (full file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`

## Status

- Criterion 7 verified as **line 11**, pure ASCII (197 B content / 198 B incl. LF).
- No source files were modified.
