# P5-C5-CRITERIA-EXACT-AB-S26 — criterion-5 exact text (with line number)

**Task:** Quote criterion 5's exact text from `phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity (re-measured live)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Lines (`wc -l`) | **29** |
| Bytes (`wc -c`) | **6,116** |
| SHA-256 (16-prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |
| Criterion-5 line | **L9** |
| Criterion-5 line length | **181 characters** (single line, newline-terminated, starts `5.`) |

## 2. Criterion 5, exact text (line 9, byte-exact)

> `5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**`

- **Line:** L9 (181 characters, single line, newline-terminated, begins `5.`).
- **Requirement:** **Determinism passes.**
- **Proof command (65 chars):** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`
- **Expected:** `exits 0`, **including fresh-process hashes and seed/order goldens**.
- **Scope:** `**Local-only.**`

## 3. Notes (no re-run)

- Criterion 5 is the **determinism** local criterion over `tests/test_codec_determinism.py`, run with
  the parity gate `MEMDIO_PARITY_REQUIRE=1`.
- The extra qualifier — *"including fresh-process hashes and seed/order goldens"* — makes explicit that
  the proof is not merely an exit-0 over the module: the test file must exercise (a) **fresh-process
  hashes** (a hash that is stable across separately launched processes, i.e. no process-local state
  leaking into the encoding) and (b) **seed/order goldens** (the deterministic outputs for fixed
  seeds and fixed input orderings are pinned and matched).
- This is the same file paired with `tests/test_codec_parity_matrix.py` in the criterion-7 opt-out
  leg (`c7-optout-leg-s24.txt`, `16 passed` = 12 matrix + 4 determinism functions).
- Per the read-only constraint, the command was **not** re-executed; this report quotes the criterion
  text only.

## 4. Conclusion

Criterion 5 is quoted verbatim above from `plans/phase5-exit-criteria.md` **L9** (181 chars):
*"Determinism passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`
exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**"* — a 65-character
local-only proof over the determinism test file, expected to `exits 0` with fresh-process and
seed/order golden coverage. **0 discrepancies; the command was not run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*