# P5-C7-OPTIN-COMMAND-W-S26 — criterion-7 text (L11) quoted verbatim + mapped to evidence

**Task:** Quote criterion 7's text verbatim from line 11 of `plans/phase5-exit-criteria.md` and map
it to its evidence.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the criterion-7 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Source identity (re-measured live)

| Field | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Lines (`wc -l`) | **29** |
| Bytes (`wc -c`) | **6,116** |
| SHA-256 (16-digit prefix) | `3f72eb3b780c0008` |
| Git | tracked, clean |

## 2. Criterion-7 text, verbatim (line 11, byte-exact)

> `7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**`

- **Requirement:** the **opt-out/fallback leg preserves parity** — i.e. with Rust disabled
  (`MEMDIO_USE_RUST=0`) but the parity gate still active (`MEMDIO_PARITY_REQUIRE=1`), the codec
  parity matrix and the determinism tests must still pass.
- **Proof command (117 chars):** `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- **Expected:** `exits 0`.
- **Scope:** `**Local-only.**`

## 3. Mapping to evidence

| Aspect | Criterion 7 (L11) | Evidence (`c7-optout-leg-s24.txt`) |
|---|---|---|
| Gate env | `MEMDIO_PARITY_REQUIRE=1` | `MEMDIO_PARITY_REQUIRE=1` ✅ |
| Opt-out env | `MEMDIO_USE_RUST=0` | `MEMDIO_USE_RUST=0` ✅ |
| Test files | `tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` | same two files, in order ✅ |
| Runner prefix | (not stated) | `.venv/bin/python -m` (the concrete runner) |
| Expected | `exits 0` | L16 `Exit Code: 0` ✅ |

- The evidence header's **L1 command** is
  `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` (137 chars).
- **The criterion's proof command and the evidence command are identical** once the evidence's
  concrete runner prefix `.venv/bin/python -m ` is stripped — confirmed live
  (`re.sub(r'\.venv/bin/python -m ', '', evidence_cmd) == criterion_cmd` → **True**). The only
  difference is the explicit venv interpreter prefix, which is the expected way a "Local-only" proof
  is made runnable.
- **Result in evidence:** L14 `16 passed in 14.72s`, L16 `Exit Code: 0` — the 16 = the 12
  `test_codec_parity_matrix.py` functions + the 4 `test_codec_determinism.py` functions
  (verified earlier in this session), so `exits 0` with a full 16/16 pass is exactly the criterion's
  required outcome.

## 4. Conclusion

Criterion 7 (`plans/phase5-exit-criteria.md` L11) is quoted verbatim above: *"Opt-out/fallback leg
preserves parity. Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q
tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**"* It maps
cleanly to the evidence file `phase5-results/c7-optout-leg-s24.txt`, whose header command (L1) is the
same proof command plus the concrete `.venv/bin/python -m` runner, and whose result is `16 passed`
(L14) with `Exit Code: 0` (L16). The criterion text, the recorded command, and the recorded outcome
are mutually consistent. **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the criterion-7 command was not re-run.*