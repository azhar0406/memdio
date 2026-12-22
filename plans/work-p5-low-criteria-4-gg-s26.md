# P5-LOW-CRITERIA-4-GG-S26 — Exact Text of Criterion 4

## Task
Print criterion 4 exact text from `plans/phase5-exit-criteria.md` with line number.
Read-only task; only this report file was written.

## Source
- File: `plans/phase5-exit-criteria.md`
- `wc -l` = 29; raw `splitlines()` = 30 entries (includes empty trailing element after final newline)
- Branch `phase5-parity`, HEAD `e1b9066` (per session state)

## Locating criterion 4
Criterion 4 is anchored by the marker `^4\.` at line 8 (grep -n output: `8:4. **Codec matrix, ...`).
Line 8 is the only line beginning with `4.`.

## Criterion 4 (exact text)
Line 8 (1-based), exactly 185 bytes excluding trailing newline / 186 bytes including it, pure ASCII (all bytes < 128):

```text
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

- Byte count: 185 B excluded (`b'4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**'`)
- Sha256: `2d8764148611331a33c7fb72a4c151f91f3ef48c83f8905fda4941a01fbbcc2a` (excluded) / `7cac0668684fee7d0a90920047a9cbffdf72e5ff52cc01c589e48f9075aa10bc` (included)
- Non-ASCII bytes: none

## Neighboring lines
- Line 7 (line before criterion 4): criterion 3 — `3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**` (171 B excluded)
- Line 9 (line after criterion 4): criterion 5 — `5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**` (181 B excluded)

## Method
1. `grep -n "^4\." plans/phase5-exit-criteria.md` → `8:4. **Codec matrix, ...`
2. Python `splitlines()` index 7 (0-based) = line 8; byte count and ASCII check applied
3. Neighbors read via `sed -n '6,10p'` to confirm L7/L9 are criteria 3 and 5
4. Sha256 computed over the exact byte slice (excluded and included)

## Notes
- This is an existence/metadata/line-content check, not criterion certification.
- No source edits, no git mutations, no benchmarks performed.
