# P5-C5-CRITERIA-EXACT-AD-S26 — criterion-5 exact text (with line number, byte length)

**Task:** Quote criterion 5's exact text from `plans/phase5-exit-criteria.md:9`, with byte length.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| File lines / bytes | 29 L / 6,116 B |
| File SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-5 reference | **line 9** (`:9`) |

## 2. Criterion 5, exact text (line 9, byte-exact)

> `5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**`

- **Line:** 9 (single line, newline-terminated, begins `5.`).
- **Byte length (L9, excluding trailing newline):** **181 bytes** — pure ASCII, so the 181 characters
  are 181 UTF-8 bytes (identical).
- **Byte length (L9, including trailing newline `\n`):** **182 bytes** (181 + 1).

## 3. Structure (no re-run)

- **Requirement:** **Determinism passes.**
- **Proof command (65 chars):** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`
- **Expected:** `exits 0` — but the criterion also requires **"including fresh-process hashes and
  seed/order goldens."**, meaning the test file exercises (a) cross-process hash stability and (b)
  pinned deterministic outputs for fixed seeds/input orderings.
- **Scope:** `**Local-only.**`

## 4. Note on the requested citation

- The task cites `:9` and asks for byte length — this report lists both the no-trailing-newline form
  (181 bytes) and the newline-included form (182 bytes) to disambiguate.
- Same criteria as the earlier `work-p5-c5-criteria-exact-ab-s26.md` and
  `work-p5-c5-criteria-exact-ac-s26.md` (AB, AC variants — identical L9, 181-char / 181-byte line);
  this AD record is consistent with those.

## 5. Conclusion

Criterion 5 is quoted verbatim above from `plans/phase5-exit-criteria.md:9`. Line 9 is **181 bytes**
(pure ASCII, 181 chars) **excluding** its trailing newline, or **182 bytes including** the newline.
The line's proof is `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py exits 0`,
supplemented by the "including fresh-process hashes and seed/order goldens" scope note, and is
local-only. **0 discrepancies; the command was not re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*