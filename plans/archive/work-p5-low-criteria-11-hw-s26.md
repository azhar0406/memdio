# P5-LOW-CRITERIA-11-HW-S26 — criterion 11 exact text

Task (read-only): print criterion 11 exact text from `plans/phase5-exit-criteria.md` with line number; report file only.

## Source file

- `plans/phase5-exit-criteria.md` (tracked, 29 lines).
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); branch `phase5-parity`.

## Criterion 11

- Line number: **15** (grep `^11\.` -> `15:11. **No conditional ECC wire-format path remains.** ...`).

- Exact line content (byte-for-byte, no trailing newline appended):

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

- Length: **165 bytes** excluding trailing newline; **166 bytes** including trailing newline.
- Non-ASCII bytes: **none** (pure ASCII; no bytes > 0x7F).
- sha256: **excluding trailing newline** `1450e8315735017131b0e1ed9d25e55ff5787e84c8dd7d8b4fb471196a55f3fc`; **including trailing newline** `75b71d5818786c0e3c6b8a89f09d6401035f58aa5846c10f9ef579986253b056`.
- Neighbors: line 14 (criterion 10) = `10. **No `_PyMC` framing authority remains.** Proof: ...`; line 16 (criterion 12) = `12. **Rust verification loop passes.** Proof: ...`.

## Method note

Line-number matching done by `grep -n "^[0-9]*\."` on `plans/phase5-exit-criteria.md` (criterion 11 at line 15), then byte-level verification via Python (split on `\n`, inspect `lines[14]`).

This is a verification/print task, not a certification.
