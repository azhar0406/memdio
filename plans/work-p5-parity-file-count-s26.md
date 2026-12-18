# P5-PARITY-FILE-COUNT-S26 — tests/test_*parity*.py inventory and count

## Task
List `tests/test_*parity*.py` files and count them. Read-only; no source/plan/decision/evidence file edits.

## Glob
`tests/test_*parity*.py` (files whose name contains "parity" after the `test_` prefix, ending in `.py`).

## Count: 4
| # | File | Size | Lines | mtime |
|---|------|------|-------|--------|
| 1 | `tests/test_codec_parity_matrix.py` | 22,337 B | 526 | 2026-12-16 12:49 |
| 2 | `tests/test_loader_pipeline_parity.py` | 18,049 B | 485 | 2026-12-17 03:27 |
| 3 | `tests/test_native_python_byte_parity.py` | 17,529 B | 436 | 2026-12-16 18:55 |
| 4 | `tests/test_parity_native_locator.py` | 5,247 B | 147 | 2026-12-17 03:27 |

All 4 are tracked (`git ls-files` lists them), clean (`git status --short` empty), and share HEAD `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`.

## Related context (NOT part of the glob, listed for clarity)
- `tests/test_codec_determinism.py` (7,668 B, 2026-12-16 18:55) does **not** match `test_*parity*.py` (no "parity" in its name) — it is separately listed in the criterion-9 proof file set in `plans/phase5-exit-criteria.md` L13.
- `tests/test_rust_dsp_cross_language.py` (26,423 B, 2026-12-16 12:49) does **not** match the glob either; it is explicitly out of scope for criterion 9 (`tests/test_rust_dsp_cross_language.py` is out of scope per the supervisor decision in `decisions.md` 2026-12-13).

## Verification
- `ls tests/test_*parity*.py | wc -l` → `4`
- `ls tests/ | grep -i parity` → `_parity_native.py`, `parity_vectors` (directory), and the 4 test files above.

## Caveats
- This is a static inventory, not a test run. No benchmarks were run.
