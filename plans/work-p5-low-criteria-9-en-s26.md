# P5 Low Criteria — Criterion 9 (EN, s26)

**Task:** Print criterion 9 exact text from `plans/phase5-exit-criteria.md` with line number; write this report only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T16:05Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source file

`plans/phase5-exit-criteria.md` — 29 lines, 6,116 bytes.

## Criterion 9 — line number and exact text

**Line 13:**

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

**Byte accounting (line 13, excluding trailing newline):** 582 bytes; **583 bytes** including the trailing `\n`.

**Encoding:** mostly ASCII with one non-ASCII run — bytes at offsets 420–422 (0xe2 0x80 0x94), the UTF-8 encoding of U+2014 (em dash `—`), in the phrase `**out of scope** — its`. No other non-ASCII bytes.

**SHA-256 of the line-13 byte string (excluding trailing newline):** `b519b2f33a63623efc1e780cf3ee0ec8e6e621cb245ce6d0ebc39d1eedf07a6b`

**Neighbor lines:**
- Line 12: `8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**` (criterion 8)
- Line 14: `10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**` (criterion 10)

**Note:** This is an existence/metadata check, not criterion certification. The file bytes and the line-number mapping were verified live on 2026-12-17; no grep/proof was run.
