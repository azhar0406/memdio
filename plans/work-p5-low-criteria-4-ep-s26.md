# P5 Low Criteria — Criterion 4 (EP, s26)

**Task:** Print criterion 4 exact text from `plans/phase5-exit-criteria.md` with line number; write this report only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T16:20Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source file

`plans/phase5-exit-criteria.md` — 29 lines, 6,116 bytes.

## Criterion 4 — line number and exact text

**Line 8:**

```
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

**Byte accounting (line 8, excluding trailing newline):** 185 bytes; **186 bytes** including the trailing `\n`.

**Encoding:** pure ASCII (no non-ASCII bytes; zero non-ASCII offsets).

**SHA-256 of the line-8 byte string (excluding trailing newline):** `2d8764148611331a33c7fb72a4c151f91f3ef48c83f8905fda4941a01fbbcc2a`

**Neighbor lines:**
- Line 7: `3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**` (criterion 3)
- Line 9: `5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**` (criterion 5)

**Note:** This is an existence/metadata check, not criterion certification. The file bytes and the line-number mapping were verified live on 2026-12-17; no pytest/proof was run.
