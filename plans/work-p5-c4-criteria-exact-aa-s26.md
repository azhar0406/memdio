# P5-C4-CRITERIA-EXACT-AA-S26 — criterion-4 exact text + comparison to evidence commands

**Task:** Quote criterion 4's exact text from `phase5-exit-criteria.md` (with its line number) and
compare it to the evidence commands.
**Mode:** READ-ONLY. Only this report is written. No source, plan, decision or evidence file was
edited; no Git mutation; no network; no benchmark. The file was read statically; the command was
**not** re-executed.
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

## 2. Criterion 4, exact text (line 8, byte-exact)

> `4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**`

- **Requirement:** the codec matrix — *including exact signal normalization and MC3M framing* —
  passes.
- **Proof command (67 chars):** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`
- **Expected:** `exits 0`.
- **Scope:** `**Local-only.**`

## 3. Comparison to the evidence commands

The two C4 evidence files each record their command at L8:

| Evidence file | Recorded command (L8) |
|---|---|
| `…USE_RUST0.txt` | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| `…USE_RUST1.txt` | `MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |

| Aspect | Criterion 4 (L8) | Evidence (both legs) |
|---|---|---|
| Parity gate env | `MEMDIO_PARITY_REQUIRE=1` | `MEMDIO_PARITY_REQUIRE=1` ✅ (both) |
| Test file | `tests/test_codec_parity_matrix.py` | same, in order ✅ (both) |
| Runner prefix | (not stated) | `.venv/bin/python -m` (concrete runner) |
| Backend env | (not stated) | `MEMDIO_USE_RUST={0,1}` (the two legs) |
| Expected | `exits 0` | L23 `Exit code: 0` ✅ (both) |

- **Logical equality (confirmed live):** stripping the concrete runner prefix (`.venv/bin/python -m
  `) and the backend env (`MEMDIO_USE_RUST={0,1} `) from each evidence command yields exactly the
  criterion-4 proof command `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` —
  **True for both legs** (`strip(ev0)==c4` and `strip(ev1)==c4`).
- The evidence command therefore *realizes* the criterion command: it adds the concrete interpreter
  prefix and the `USE_RUST` backend selector (the two legs of the C4 matrix), but the logical command
  is identical.
- **Result in evidence:** L20–L21 `12 passed in 14.66s` / `9.34s`, L23 `Exit code: 0` — the
  criterion's required `exits 0` over the codec-matrix test file.

## 4. Conclusion

Criterion 4 (`plans/phase5-exit-criteria.md` L8) is quoted verbatim above. Its proof command
(`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`, 67 chars, expected `exits 0`)
maps **exactly** to both C4 evidence commands once the concrete runner prefix (`.venv/bin/python -m
`) and the `MEMDIO_USE_RUST={0,1}` backend selector are stripped — the two legs are the criterion run
with Rust disabled and with Rust enabled. Both evidence files record `Exit code: 0`. **0
discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the command was not re-run.*