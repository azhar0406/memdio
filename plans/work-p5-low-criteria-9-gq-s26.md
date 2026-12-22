# P5-LOW-CRITERIA-9-GQ-S26 — Exact Text of Criterion 9

## Task
Print criterion 9 exact text from `plans/phase5-exit-criteria.md` with line number.
Read-only task; only this report file was written.

## Source
- File: `plans/phase5-exit-criteria.md`
- `wc -l` = 29; raw `splitlines()` = 30 entries (includes empty trailing element after final newline)
- Branch `phase5-parity`, HEAD `e1b9066` (per session state)

## Locating criterion 9
Criterion 9 is anchored by the marker `^9\.` at line 13 (grep -n output: `13:9. **Parity acceptance has no numeric tolerance.** ...`).
Line 13 is the only line beginning with `9.`.

## Criterion 9 (exact text)
Line 13 (1-based), exactly 582 bytes excluding trailing newline / 583 bytes including it.
Non-ASCII: one em dash (—) at byte offsets 420–422 inclusive (UTF-8 sequence 0xE2 0x80 0x94), i.e. 3 consecutive bytes ≥ 128. All other bytes < 128.

```text
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

- Byte count: 582 B excluded
- Non-ASCII: offset 420 = 0xE2, offset 421 = 0x80, offset 422 = 0x94 (combined UTF-8 em dash U+2014). No other bytes ≥ 128.
- Sha256: `b519b2f33a63623efc1e780cf3ee0ec8e6e621cb245ce6d0ebc39d1eedf07a6b` (excluded) / `ecc497d7e68e8241521600df71afc8ce35c54b4ce95972867585dc3797d4f938` (included)

## Neighboring lines
- Line 12 (line before criterion 9): criterion 8 — `8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**` (292 B excluded, pure ASCII)
- Line 14 (line after criterion 9): criterion 10 — `10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**` (181 B excluded, pure ASCII)

## Method
1. `grep -n "^9\." plans/phase5-exit-criteria.md` → `13:9. **Parity acceptance has no numeric tolerance.** ...`
2. Python `splitlines()` index 12 (0-based) = line 13; byte count, ASCII check and non-ASCII byte offsets applied
3. Neighbors read to confirm L12/L14 are criteria 8 and 10
4. Sha256 computed over exact byte slice (excluded and included)

## Notes
- This is an existence/metadata/line-content check, not criterion certification.
- No source edits, no git mutations, no benchmarks performed.
