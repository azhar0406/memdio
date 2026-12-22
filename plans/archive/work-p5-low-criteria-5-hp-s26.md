# P5-LOW-CRITERIA-5-HP-S26 — criterion 5 exact text

Task (read-only): print criterion 5 exact text from `plans/phase5-exit-criteria.md` with line number; report file only.

## Source file

- `plans/phase5-exit-criteria.md` (tracked, 29 lines).
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); branch `phase5-parity`.

## Criterion 5

- Line number: **9** (grep `^5\.` -> `9:5. **Determinism passes.** ...`).

- Exact line content (byte-for-byte, no trailing newline appended):

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

- Length: **181 bytes** excluding trailing newline; **182 bytes** including trailing newline.
- Non-ASCII bytes: **none** (pure ASCII; no bytes > 0x7F).
- sha256: **excluding trailing newline** `94fb760d1b2a5ab3e8b6234b910dd03b304000fbc595ffc1d5d5b386cc52d6cc`; **including trailing newline** `1b1d4c5051bd6cdcb81f4166a562a5023fd0d170e620721dfd3ecc325620c4c3`.
- Neighbors: line 8 (criterion 4) = `4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: ...`; line 10 (criterion 6) = `6. **Loader contract passes.** Proof: ...`.

## Method note

Line-number matching done by `grep -n "^[0-9]*\."` on `plans/phase5-exit-criteria.md` (criterion 5 at line 9), then byte-level verification via Python (split on `\n`, inspect `lines[8]`).

This is a verification/print task, not a certification.
