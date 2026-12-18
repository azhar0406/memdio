# P5-C4-CRITERIA-EXACT-AB-S26 — criterion-4 exact text (with line number)

**Task:** Quote criterion 4's exact text from `phase5-exit-criteria.md` with its line number.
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
| Criterion-4 line | **L8** |
| Criterion-4 line length | **185 characters** (single line, newline-terminated, starts `4.`) |

## 2. Criterion 4, exact text (line 8, byte-exact)

> `4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**`

- **Line:** L8 (185 characters, single line, newline-terminated, begins `4.`).
- **Requirement:** the **codec matrix** — *including exact signal normalization and MC3M framing* —
  passes.
- **Proof command (67 chars):** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`
- **Expected:** `exits 0`.
- **Scope:** `**Local-only.**`

## 3. Notes (no re-run)

- Criterion 4 is the **C4 codec-matrix** local criterion. Its two local legs (recorded in this
  session's C4 evidence headers, task P5-C4-EVIDENCE-HEADERS-Y-S26) are the `USE_RUST=0` and
  `USE_RUST=1` runs of `tests/test_codec_parity_matrix.py` under `MEMDIO_PARITY_REQUIRE=1`; each
  evidence command is the criterion command plus the concrete `.venv/bin/python -m` runner and the
  `MEMDIO_USE_RUST={0,1}` selector, and each recorded `Exit code: 0`.
- The criterion text itself does **not** mention `MEMDIO_USE_RUST` — that selector is the way the two
  local legs realize "parity with and without Rust" around a single `exits 0` proof.
- Per the read-only constraint, the command was **not** re-executed; this report quotes the criterion
  text only.

## 4. Conclusion

Criterion 4 is quoted verbatim above from `plans/phase5-exit-criteria.md` **L8** (185 chars):
*"Codec matrix, including exact signal normalization and MC3M framing, passes. Proof:
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**"* — a
67-character local-only proof over the codec-matrix test file, expected to `exits 0`. **0
discrepancies; the command was not run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*