# P5-LOW-CRITERIA-9-SF-S26 — phase5-exit-criteria.md Criterion 9 Exact Text

**Task:** Print criterion 9 exact text from `plans/phase5-exit-criteria.md` with line number; write `plans/work-p5-low-criteria-9-sf-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `plans/phase5-exit-criteria.md` — tracked (`git ls-files --error-unmatch` succeeded)
- File sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- 29 lines, 6116 bytes, plain LF (0 CR)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `c1ec536298e8f35943b5b3c518f8fd039499c593 docs(phase5): exit criteria, plans, reviews, reports and session status`
- `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md`: empty (clean)

## Line Identification

Criterion 9 in the file is on line 13 (criterion number != line number: criterion 9 = line 13). Line 13 is a single LF-terminated line with plain LF endings and no trailing spaces.

## Exact Text — criterion 9, line 13, byte-exact

- Line number: **13**
- Content bytes (excluding the trailing LF): **582 bytes**
- Line sha256 (of the 582 content bytes, excluding the LF): `b519b2f33a63623efc1e780cf3ee0ec8e6e621cb245ce6d0ebc39d1eedf07a6b`
- Line sha256 (including the trailing LF, 583 bytes): `ecc497d7e68e8241521600df71afc8ce35c54b4ce95972867585dc3797d4f938`
- Offsets in the full file: line 13 starts at byte offset 1614; content bytes at offsets 1614-2195; the trailing LF is at offset 2196.

The line content (as bytes) is pure ASCII except for one em-dash (U+2014) at local offsets 420-422:

- Byte 420: `0xE2`
- Byte 421: `0x80`
- Byte 422: `0x94`
- Byte 423 onward: pure ASCII

## Exact Text — printed verbatim

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

## Exact Match Check

- The block above is byte-identical to line 13 of `plans/phase5-exit-criteria.md` (verified by extracting and comparing 582 content bytes).
- The em-dash (U+2014) appears exactly once, at local offsets 420-422 (UTF-8 `E2 80 94`).
- No CR, no trailing spaces, no other non-ASCII bytes in the line.
- The line contains no curly quotes; the em-dash is the only non-ASCII byte.

## Status

- Criterion 9 text verified byte-exact against the live source (line 13).
- No source files were modified.
