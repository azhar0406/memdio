# P5-LOW-CRITERIA-9-IG-S26 — criterion 9 exact text

Task (read-only): print criterion 9 exact text from `plans/phase5-exit-criteria.md` with line number; report file only.

## Source file

- `plans/phase5-exit-criteria.md` (tracked, 29 lines).
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); branch `phase5-parity`.

## Criterion 9

- Line number: **13** (grep `^9\.` -> `13:9. **Parity acceptance has no numeric tolerance.** ...`).

- Exact line content (byte-for-byte, no trailing newline appended):

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

- Length: **582 bytes** excluding trailing newline; **583 bytes** including trailing newline.
- Non-ASCII bytes: **1** — offset 420 (`e2 80 94` -> U+2014 `—`). Everything else is pure ASCII (bytes <= 0x7F).
- sha256: **excluding trailing newline** `b519b2f33a63623efc1e780cf3ee0ec8e6e621cb245ce6d0ebc39d1eedf07a6b`; **including trailing newline** `ecc497d7e68e8241521600df71afc8ce35c54b4ce95972867585dc3797d4f938`.
- Neighbors: line 12 (criterion 8) = `8. **Native-required gate fails when native extension is absent.** Proof: ...`; line 14 (criterion 10) = `10. **No `_PyMC` framing authority remains.** Proof: ...`.

## Method note

Line-number matching done by `grep -n "^[0-9]*\."` on `plans/phase5-exit-criteria.md` (criterion 9 at line 13), then byte-level verification via Python (split on `\n`, inspect `lines[12]`). Non-ASCII bytes enumerated byte-by-byte with UTF-8 decoding to pin the byte offset.

This is a verification/print task, not a certification.
