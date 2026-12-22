# P5-C5-CRITERIA-EXACT-AC-S26 — criterion-5 exact text + byte length

**Task:** Quote criterion 5's exact text from `phase5-exit-criteria.md` with its line number and
record its byte length.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity (re-measured live)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| File lines (`wc -l`) | **29** |
| File bytes (`wc -c`) | **6,116** |
| File SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-5 line | **L9** |

## 2. Criterion 5, exact text (line 9, byte-exact)

> `5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**`

- **Line:** L9 (single line, newline-terminated, begins `5.`).
- **Byte length:** **181** — 181 characters, pure ASCII, so character count = UTF-8 byte count (181 =
  181). No non-ASCII/multibyte characters on this line.

## 3. Structure (no re-run)

- **Requirement:** **Determinism passes.**
- **Proof command (65 chars):** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`
- **Expected:** `exits 0`, **including fresh-process hashes and seed/order goldens** (the qualifier
  mandates fresh-process stability and pinned seed/order goldens, not merely exit-0).
- **Scope:** `**Local-only.**`

This is the same criterion quoted in `plans/work-p5-c5-criteria-exact-ab-s26.md` (AB variant, same
181-char L9); this AC variant additionally records the explicit byte length.

## 4. Conclusion

Criterion 5 is quoted verbatim above from `plans/phase5-exit-criteria.md` **L9** — **181 bytes**
(pure ASCII, 181 chars = 181 UTF-8 bytes): *"Determinism passes. Proof: `MEMDIO_PARITY_REQUIRE=1
pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order
goldens. **Local-only.**"* **0 discrepancies; the command was not run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*