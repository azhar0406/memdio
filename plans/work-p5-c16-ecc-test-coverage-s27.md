# P5 C16 ECC decode test coverage audit (read-only) — s27

Files audited (unchanged, read-only):
`tests/test_codec_parity_matrix.py` (526 L),
`tests/test_native_python_byte_parity.py` (436 L), `tests/test_ecc.py` (25 L),
`tests/test_codec_determinism.py` (222 L),
`tests/test_reedsolo_dependency.py` (414 L).
PARITY.md criteria: S4 (RS framing, no final-chunk padding), S7 (correction
output for ≤16 symbol errors), N2 (reject semantics).

## 1. What is already asserted

**`tests/test_ecc.py`** (25 L, 3 tests): `ReedSolomonECC` round-trip; a
corruption test on a 30-byte payload (flips bytes every 3rd position, asserts
`ecc.decode(...) == data`); large-data round-trip. It exercises the *reedsolo*
wrapper only (no `memdio_rs` fallback, no native).

**`tests/test_codec_parity_matrix.py`** (ECC region L243–381):
- `_assert_golden_byte_row` (L243–269) asserts `ecc_encode` golden bytes for
  **both** backends (`memdio_rs.ecc_encode` L259, `rust.ecc_encode` L260) and
  native-only decode of the clean golden RS bytes
  (`rust.ecc_decode(expected_rs) == compressed`, L268). No fallback decode.
- `test_p_c06_c4_corruption` (L349–368) uses 8 golden vectors
  (`C4_CORRUPT_400_{1,8,16,17}`, `C4_CORRUPT_800_{1,8,16,17}`): for `ERRORS<=16`
  it asserts the reedsolo reference (`_rs_decode` = `ReedSolomonECC().decode`)
  and **native** `rust.ecc_decode` both return `CORRECTED_EXPECTED`; for 17 it
  asserts reedsolo raises `ReedSolomonError` and native raises `Exception`.
  **The fallback `memdio_rs.ecc_decode` is never called here.**
- `test_p_c06_c4_malformed_rejected` (L371–381): malformed blobs are rejected
  by `BinaryEncoder().decode` (`ValueError`/`DecodeError`) and native `decode`
  returns `None`.

**`tests/test_native_python_byte_parity.py`**: `ecc_encode` agreement across
fallback/native/reedsolo on valid inputs (L288–297, L312–316), including a
length check `len(...) == 364` for a 300-byte payload. `ecc_decode` is listed in
the exported-surface check (L135–136); no corrupted-input decode parity.

**`tests/test_codec_determinism.py`**: determinism of the codec chain
(`_fresh_process_digest`) and `ecc_encode` agreement for inputs incl. `b""`,
223/224/300/1000 bytes (L110–126, L210–222). Encode only.

**`tests/test_reedsolo_dependency.py`**: wire-format dependency regressions:
- missing `reedsolo` → `_prepare_data` raises `ImportError` (L146–149);
- missing `reedsolo` → `_extract_data` raises `ImportError`, not a silent
  zlib-only decode (L169–177);
- corrupt-but-encoded blob → `DecodeError` (L186–199);
- historical zlib-only legacy blob is rejected loudly (`DecodeError`), not
  silently misread (L261–294).

So asserted today: S4 encode parity on clean multi-block inputs (both
backends), native-only clean decode, S7 correction on the **native** backend for
1/8/16 errors (and 17 rejected), N2-style loud rejection for missing ECC and
non-RS/legacy payloads. Not asserted: **fallback `ecc_decode` under
corruption**.

## 2. PARITY.md behaviors NOT tested

- **S7 on the fallback**: no test corrupts a block and checks
  `memdio_rs.ecc_decode`. The 1/8/16-error vectors are native-only.
- **Fallback vs native parity on corrupted input** (N2): no test feeds
  `RS_CORRUPTED` to both backends and compares (accept/reject at same stage,
  same bytes when both accept).
- **Unrepairable full block (>16 errors)**: native is only checked with a broad
  `pytest.raises(Exception)` (L367), not a specific `ValueError`; the fallback's
  `ValueError` is untested.
- **Trailing partial block (33..254 bytes)**: neither branch of
  `memdio_rs/__init__.py` L345–354 (corrected prefix kept; unrepairable →
  `block[:-32]` kept verbatim) is asserted for either backend.
- **Trailing remainder ≤32 bytes dropped** (Rust `while rest.len() > nsym`
  mirror): untested.
- **Boundary lengths** 0, 32, 33, 254, 255: only the 364-byte encode length is
  checked; decode boundaries are not.

## 3. Conflict with aligning fallback `ecc_decode` to native semantics

No existing test asserts fallback-only decode behavior, so none conflicts
directly. Relevant lines:

- `tests/test_codec_parity_matrix.py:268`
  `assert rust.ecc_decode(expected_rs) == compressed` — native-only; it pins the
  **native** backend and is agnostic to the fallback.
- `tests/test_codec_parity_matrix.py:358–368` (`test_p_c06_c4_corruption`) pins
  reedsolo and native; the fallback is not involved, so it neither tests nor
  constrains fallback semantics.

These test the native (and reedsolo reference) path, not the fallback. The
fallback-vs-native equality tests (`test_native_python_byte_parity.py`,
`test_codec_parity_matrix.py` encode rows) assert *equality between backends* on
clean data, so aligning the fallback to native behavior keeps them passing.

Caveat: because no test pins fallback decode under corruption, the alignment is
currently unconstrained in both directions. Recommended additions alongside the
change: run the 8 `C4_CORRUPT_*` vectors through `memdio_rs.ecc_decode` and
assert the same accept/reject + bytes as native; assert `ValueError` for a
>16-error full block in the fallback; cover the trailing partial-block branches
and the ≤32-byte drop; add boundary lengths 0/32/33/254/255.

Read-only: no test files edited; no git mutation.
