# REVIEW — H3a tests/test_native_python_byte_parity.py (author 5126d626)

Date: 2026-12-12. Read-only review vs H3 (harness-chunks) + rulings A/B.

## Verdict: APPROVED (2 non-blocking notes)

## Verified correct
- **Three-way per-surface parity**: `memdio_rs` (fallback) == `BinaryEncoder`/`ReedSolomonECC`/
  `MultiChannelEncoder` (production) == `memdio_rs_native` (native), asserted with `==`
  only, per surface S1–S6 over C0–C6 (ruling B). Uses `from tests._parity_native import
  require_native` (shared locator, not the old cross-language fixture).
- **R1 live-authority guard** (`test_r1_authority_register_rows_are_live`): resolves each
  `(surface, file, token)` to a live line every run — file exists, token on a real line,
  no duplicate rows, exact `{S1..S6}` coverage. `_PyMC` guard is a separate test and the
  marker is assembled from fragments (grep for the literal returns nothing).
- **R2** `test_ecc_reedsolo_equals_handrolled` present and passing (reedsolo == hand-rolled,
  `len(300B)==364` both).
- **Fail-closed goldens**: `_require_golden` requires every framed blob to be pinned when
  `codec_vectors.json` exists; absent → expected bytes computed from the two Python
  implementations, native never used as its own expectation.
- **Zero tolerance**: `grep -nE 'pytest\.approx|max_diff *<|1e-[0-9]|isclose|allclose'` →
  no matches.

## Run result (current, real output)
```
$ MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
FAILED test_zlib_stream_c0_c5
FAILED test_zlib_stream_c6_1mib
FAILED test_mem3_frame_three_way_text
FAILED test_mc3m_framing_and_slots
FAILED test_normalized_signal_three_way
5 failed, 6 passed in 0.54s
```
Four of the five are the already-ruled reds (S2/S5 = OQ-3 zlib → H7; S6 = OQ-2 sin ULP → H8).

## Non-blocking note 1 — proving run is now 6 passed / 5 failed, not 7 / 4
The report's "7 passed, 4 failed" was recorded when `tests/parity_vectors/codec_vectors.json`
was absent. That file has since landed as **H1a-MIN (C0+C1 only)**, so the fail-closed
`_require_golden` now correctly rejects text frames not yet pinned (`"AB"`, `"ABC"`, …),
adding one red to `test_mem3_frame_three_way_text`:
`frame 'AB': framed bytes are not pinned in …/codec_vectors.json`.
This is the intended fail-closed behaviour (missing = failure, never skip), not a test
defect and not OQ-3/OQ-2. It clears when H1a generates the full C0–C6 golden set covering
`TEXT_VECTORS` — coordinate that H1's vector classes include the 2–3-byte texts ("AB"/"ABC").

## Non-blocking note 2 — R2 test is duplicated
`test_ecc_reedsolo_equals_handrolled` is defined in both
`tests/test_native_python_byte_parity.py` (L261) and `tests/test_codec_determinism.py`
(L109). Redundant but harmless (both pass); H3 owns both files, so no cross-chunk
file-disjointness break. Consider keeping R2 in one file only.

No blocking items.
