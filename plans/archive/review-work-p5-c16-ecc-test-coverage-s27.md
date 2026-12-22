# Review — P5 C16 ECC decode test coverage audit (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-c16-ecc-test-coverage-s27.md` (read-only audit of ECC decode test
coverage across the fallback, native and reedsolo paths). The PARITY S4/S7/N2 gap analysis
(no fallback `ecc_decode` under corruption, untested partial-block branches, untested
≤32-byte drop, untested decode boundaries) reproduces. One surveyed file is omitted.

## Required changes

1. **Add `tests/test_rust_extension.py` to the audited set.** The report lists five files
   (L3–7) but omits `tests/test_rust_extension.py`, which is the *only* file that calls
   `memdio_rs.ecc_decode` directly: `TestECC` at `:63-114` covers clean round-trips
   (`:77`, `:80`, `:87`, `:95`) and the encode-length formula for n = 0/1/32/100/223/224/300/446/500/1000
   (`:106-114`). It is still clean/round-trip only (no corrupted input), so it does not
   change the §2 conclusion, but the "Files audited" list and the §1 "what is already
   asserted" section must include it, and §2's "not asserted" claims should be read
   against it (e.g. decode boundary lengths are partly exercised on clean input here).

## Verified

- File line counts match all five listed files (526/436/25/222/414).
- `_assert_golden_byte_row`: both-backend `ecc_encode` at `test_codec_parity_matrix.py:259-260`,
  native-only `ecc_decode` at `:268`. No fallback decode.
- `test_p_c06_c4_corruption` (`:349-368`): 8 `C4_CORRUPT_*` vectors (1/8/16/17 errors),
  reedsolo + native correction for ≤16, broad `pytest.raises(Exception)` at 17; fallback
  not called. Confirmed against `tests/parity_vectors/codec_vectors.json`.
- `test_ecc.py` exercises only `ReedSolomonECC` (reedsolo), no fallback/native.
- `test_native_python_byte_parity.py` L288-297/312-316 assert `ecc_encode` agreement and the
  364-byte length; `ecc_decode` only appears in the surface list (`:135-136`).
- `test_codec_determinism.py` L110-126/210-222 are encode-only (b"", 223, 224, 300, 1000).
- `test_reedsolo_dependency.py` covers ImportError (missing reedsolo), corrupt-blob and
  legacy-blob loud rejection.
- §3 conclusion (no test pins fallback decode under corruption, so alignment conflicts
  with nothing) is correct: the live clean round-trip set still passes with the aligned
  fallback (checked n = 0/1/32/100/223/224/300/446/500/1000).
