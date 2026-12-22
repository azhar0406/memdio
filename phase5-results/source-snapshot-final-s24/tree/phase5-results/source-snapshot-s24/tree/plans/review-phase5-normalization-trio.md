# REVIEW — Item 4: H5b normalization trio (vs H5 items 3–5, ruling B)

Date: 2026-12-12. Read-only.

## Verdict: APPROVED

### 1. memdio_rs/__init__.py `_encode_bytes` peak guard (H5 item 3) — OK
L226–228:
```python
peak = float(np.max(np.abs(signal))) if signal.size else 0.0
if peak > 0:
    signal = signal / peak
```
Peak-normalizes with the `peak > 0` guard; empty/zero-peak input stays zero. Matches
the production `BinaryEncoder.encode` (encoder.py L181–183) and lib.rs.

### 2. memdio/core/encoder.py unconditional ECC (H5 item 4) — OK
- `grep -n 'except ImportError' memdio/core/encoder.py` → exit 1 (no matches). Gate passes.
- `_prepare_data` (L117–119) and `_extract_data` (L156–159) import
  `memdio.core.ecc.ReedSolomonECC` unconditionally (no try/except import fallback).
- The only remaining `except` is `except ReedSolomonError` → `DecodeError`
  (legitimate corrupt-blob handling), not a wire-format fork.

### 3. memdio-rs/src/lib.rs encode_bytes normalization + docstring (H5 item 5) — OK
- `encode_bytes` (L334–364) now peak-normalizes with `if peak > 0.0 { *s /= peak; }`
  (git diff L95–102), matching Python.
- Docstring corrected (git diff L30–32): the false `/// Returns the normalized float64
  signal` on `encode_to_signal` is now
  `/// Returns the peak-normalized float64 signal …; normalization is applied by
  dsp_encode_bytes` — and `dsp.rs::dsp_encode_bytes` (L242, L267–278) does normalize by
  peak, so the corrected wording is truthful.
- `encode_bytes` docstring (L334–338) also now states "peak-normalized … guard: no
  division when peak is 0", matching the body.

### Byte-identical note (not a defect)
All three backends now apply the same peak normalization (same guard). The residual
signal difference seen in R3 (`test_mem3_signal_normalization_pinned`) is the numpy-vs-Rust
`sin` last-ULP drift (OQ-2), owned by H8, not by this trio — normalization is no longer
the cause. Consistent with ruling B (per-surface exact assertions; no tolerance added).

No blocking items.
