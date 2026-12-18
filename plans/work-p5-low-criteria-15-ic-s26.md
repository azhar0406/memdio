# P5-LOW-CRITERIA-15-IC-S26 — criterion 15 exact text

Task (read-only): print criterion 15 exact text from `plans/phase5-exit-criteria.md` with line number; report file only.

## Source file

- `plans/phase5-exit-criteria.md` (tracked, 29 lines).
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); branch `phase5-parity`.

## Criterion 15

- Line number: **19** (grep `^15\.` -> `19:15. **Shipped parity documentation matches the test suite.** ...`).

- Exact line content (byte-for-byte, no trailing newline appended):

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

- Length: **241 bytes** excluding trailing newline; **242 bytes** including trailing newline.
- Non-ASCII bytes: **2** — offset 192 (`e2 80 9c` -> U+201c `“`) and offset 213 (`e2 80 9d` -> U+201d `”`). Everything else is pure ASCII (bytes <= 0x7F).
- sha256: **excluding trailing newline** `2af3d113a9e39cf7842493de547512059b0bf2f68df2e0bae626ccf736cb32f3`; **including trailing newline** `550b89f78c799d0b2295c51f1cf15e0a6902c5a6d3fe901385869c560e3446fd`.
- Neighbors: line 18 (criterion 14) = `14. **Phase 4 schema remains compatible.** Proof: there is **no `aggregate` CLI subcommand** ... **Local-only; uses fixture/artifact, no benchmark host.**`; line 20 (criterion 16) = `16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review ...`.

## Method note

Line-number matching done by `grep -n "^[0-9]*\."` on `plans/phase5-exit-criteria.md` (criterion 15 at line 19), then byte-level verification via Python (split on `\n`, inspect `lines[18]`). Non-ASCII bytes enumerated byte-by-byte with UTF-8 decoding to pin byte offsets.

This is a verification/print task, not a certification.
