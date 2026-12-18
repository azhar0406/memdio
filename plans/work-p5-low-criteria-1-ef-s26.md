# P5 Low Criteria — Criterion 1 (EF, s26)

**Task:** Print criterion 1 exact text from `plans/phase5-exit-criteria.md` with line number; write this report only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:55Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Source file

`plans/phase5-exit-criteria.md` — 29 lines, 6,116 bytes.

## Criterion 1 — line number and exact text

**Line 5:**

```
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

**Byte accounting (line 5, excluding trailing newline):** 120 bytes; **121 bytes** including the trailing `\n`.

**Encoding:** pure ASCII (no non-ASCII bytes; zero non-ASCII offsets).

**SHA-256 of the line-5 byte string (excluding trailing newline):** `2f2550e17eef78270284a39df4205ec61a857976ca1f3d1c69019dd31fd357c4`

**Neighbor lines:**
- Line 4: blank (empty)
- Line 6: `2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**` (criterion 2)

**Note:** This is an existence/metadata check, not criterion certification. The file bytes and the line-number mapping were verified live on 2026-12-17; no cargo/python proof was run.
