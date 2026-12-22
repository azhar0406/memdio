# P5-LOW-CRITERIA-13-IL-S26 — criterion 13 exact text

Task (read-only): print criterion 13 exact text from `plans/phase5-exit-criteria.md` with line number; report file only.

## Source file

- `plans/phase5-exit-criteria.md` (tracked, 29 lines).
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); branch `phase5-parity`.

## Criterion 13

- Line number: **17** (grep `^13\.` -> `17:13. **CI parity matrix is green for every claimed target.** ...`).

- Exact line content (byte-for-byte, no trailing newline appended):

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

- Length: **340 bytes** excluding trailing newline; **341 bytes** including trailing newline.
- Non-ASCII bytes: 3 — offset 119 (`c3 97` -> U+00d7 `×`), offset 133 (`e2 80 93` -> U+2013 `–`), offset 141 (`c3 97` -> U+00d7 `×`). Everything else is pure ASCII (bytes <= 0x7F).
- sha256: **excluding trailing newline** `f533d0786f680ed21982fcbdf489de00aac7f5cd68e459708fed7e68e6ab2982`; **including trailing newline** `431b8e8ef77d527ff3346f831132a93b185c989a7976db0ac023fcda8d58255c`.
- Neighbors: line 16 (criterion 12) = `12. **Rust verification loop passes.** Proof: ...`; line 18 (criterion 14) = `14. **Phase 4 schema remains compatible.** Proof: ...`.

## Method note

Line-number matching done by `grep -n "^[0-9]*\."` on `plans/phase5-exit-criteria.md` (criterion 13 at line 17), then byte-level verification via Python (split on `\n`, inspect `lines[16]`). Non-ASCII bytes enumerated byte-by-byte with UTF-8 decoding to pin byte offsets.

This is a verification/print task, not a certification.
