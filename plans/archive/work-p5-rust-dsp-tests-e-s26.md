# P5-RUST-DSP-TESTS-E-S26 — Test functions in `tests/test_rust_dsp_cross_language.py` (live count)

**Task:** Count the test functions in `tests/test_rust_dsp_cross_language.py` live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_rust_dsp_cross_language.py` contains **14 test functions**. All are **top-level /
standalone functions** — 0 methods. Four of them are parametrized, so a read-only `pytest
--collect-only` expands them into **42 test items**.

| Quantity | Meaning |
|---|---|
| **14** | `def test_*` functions (all at module level, none are methods) |
| **4** | parametrized functions (each expands to multiple items) |
| **42** | pytest test items collected (14 functions, after parametrize) |

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_rust_dsp_cross_language.py` |
| Lines / bytes | 627 / 26,423 |
| SHA-256 | `7796d05b33d394f5de54ac4fa033244fb2d578aaeb6df212579c9c581ad96965` |
| Git blob | `1c2b28bc192496ed4f39963be79757c7a1717e39` |
| Tracked / clean | yes / 0 changes |

## The 14 test functions

**Parametrized (4 functions → 32 items):**

| Line | Function | Params | Items |
|---|---|---|---:|
| 302 | `test_python_encode_rust_decode` | `SAMPLE_TEXTS` (7) | 7 |
| 315 | `test_rust_encode_python_decode` | `SAMPLE_TEXTS` (7) | 7 |
| 439 | `test_full_mc3m_python_encode_rust_decode` | parametrized | 9 |
| 461 | `test_full_mc3m_rust_encode_python_decode` | parametrized | 9 |

**Non-parametrized (10 functions → 10 items):**

| Line | Function |
|---|---|
| 327 | `test_rust_and_python_dsp_recover_byte_exact` |
| 359 | `test_Unicode_and_longer_payloads_interoperate` |
| 373 | `test_FFT_boundary_values_roundtrip` |
| 469 | `test_full_mc3m_recovers_production_frame_byte_exact` |
| 511 | `test_full_mc3m_long_multiblock_roundtrip` |
| 521 | `test_full_mc3m_native_binding_verified` |
| 575 | `test_locator_selects_new_native_when_present` |
| 583 | `test_locator_skips_old_only_no_false_pass` |
| 593 | `test_locator_new_beats_old` |
| 602 | `test_rust_fixture_skips_when_no_new_extension` |

## Cross-check

- `grep -cE '^\s*def test_'` → **14** (all at column 0 → all standalone; 0 methods).
- `.venv/bin/python -m pytest -q --collect-only` → **42** collected (no bodies run) = 32 parametrized +
  10 non-parametrized.
- The two helper classes `class _PyMC` (L147) and `class _PyMCEnc` (L410) define **no** `test_*`
  members; pytest collected no class-qualified test items.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_rust_dsp_cross_language.py` has **14 test functions**, all standalone (top-level), none
methods. Four are parametrized, so `pytest --collect-only` reports **42** test items. Both helper
classes (`_PyMC`, `_PyMCEnc`) contain no test functions.
