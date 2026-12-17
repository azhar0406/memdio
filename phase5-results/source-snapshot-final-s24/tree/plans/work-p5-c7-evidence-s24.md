# Evidence for Phase 5 Criterion 7 (Opt-out Leg)

**Date:** 2026-12-17
**Command:** `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
**Source State:** HEAD `64fae9b`, Snapshot Manifest `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`

## Results
The opt-out leg execution verifies that the pure-Python implementation maintains parity and determinism without the Rust extension.

- **Tests Executed:** `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`
- **Pass Count:** 16 passed
- **Failures/Skips:** None
- **Exit Code:** 0

Full transcript available at `phase5-results/c7-optout-leg-s24.txt`.
