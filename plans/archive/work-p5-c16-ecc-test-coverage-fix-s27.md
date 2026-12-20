# P5 C16 ECC decode test coverage audit, fixed (s27)

**Fixes:** `plans/review-work-p5-c16-ecc-test-coverage-s27.md` (CHANGES_REQUESTED)
against `plans/work-p5-c16-ecc-test-coverage-s27.md`.
**Mode:** read-only. Only this file was written; no test/source edit, no git
mutation, no benchmark. Capture 2026-12-18, HEAD `e1b9066`.

## 0. Correction

The audit set now includes **`tests/test_rust_extension.py`** (179 L), the only
file that calls `memdio_rs.ecc_decode` directly. It was omitted from the s27
report's five-file list. Everything else re-verified live and unchanged.

## 1. Audited set and what is already asserted

Six files: `tests/test_codec_parity_matrix.py` (526 L),
`tests/test_native_python_byte_parity.py` (436 L), `tests/test_ecc.py` (25 L),
`tests/test_codec_determinism.py` (222 L),
`tests/test_reedsolo_dependency.py` (414 L), `tests/test_rust_extension.py`
(179 L).

**`tests/test_rust_extension.py` `TestECC` (`:63-114`)**  — the only direct
`memdio_rs.ecc_decode` caller:
- `:77` round-trip on 300 B (`ecc_decode(encoded)[:len(data)] == data`) plus the
  encode-length formula;
- `:80` `ecc_decode(ecc_encode(b"")) == b""`;
- `:87` exact one-chunk boundary: 223 B → 255 B block, `ecc_decode == data`;
- `:95` short final chunk not padded (300 B → 364 B), prefix round-trip;
- `:106-114` encode-length formula and prefix round-trip for
  n = 0/1/32/100/223/224/300/446/500/1000.
It is **clean/round-trip only**: no corrupted input, no `pytest.raises`, no
partial-block error branch. On clean input it does touch decode boundaries: at
n=32 the encode gives a 64-byte block (32 data + 32 parity) and at n=33 a
65-byte block, so the `<=32`-remainder and 33-byte-partial shapes are decoded
cleanly (measured with `.venv/bin/python`: 32→64, 33→65, 254→318, 255→319).

Other files (re-verified):
- `test_codec_parity_matrix.py`: both-backend `ecc_encode` `:259-260`;
  **native-only** clean `ecc_decode` `:268`; `test_p_c06_c4_corruption`
  `:349-368` (8 `C4_CORRUPT_*` vectors, 1/8/16/17 errors; reedsolo + native for
  ≤16; broad `pytest.raises(Exception)` native at 17; fallback never called).
- `test_ecc.py`: reedsolo `ReedSolomonECC` only.
- `test_native_python_byte_parity.py`: `ecc_encode` agreement `:288-297`,
  `:312-316` (364-byte length); `ecc_decode` only in the surface list `:135-136`.
- `test_codec_determinism.py`: encode-only `:110-126`, `:210-222`.
- `test_reedsolo_dependency.py`: missing-reedsolo `ImportError`, corrupt-blob
  `DecodeError`, legacy zlib-only blob rejected.

## 2. PARITY.md behaviors NOT tested

- **S7 on the fallback**: no test corrupts a block and calls
  `memdio_rs.ecc_decode`; the 1/8/16-error vectors are reedsolo + native only.
  `test_rust_extension.py` adds only clean round-trips.
- **Fallback vs native parity on corrupted input** (N2): none.
- **Unrepairable full block**: native only via broad `Exception`; fallback
  `ValueError` untested.
- **Trailing partial block (33..254)**: neither branch (corrected prefix;
  unrepairable → `block[:-32]`) is asserted on corrupted input; only clean
  inputs are round-tripped.
- **Trailing remainder ≤32 dropped**: only clean input (n=32) goes through;
  no test asserts the drop itself (e.g. that 32 trailing bytes vanish).
- **Decode boundary lengths**: clean n = 32/33/223/224/255/446 are exercised in
  `test_rust_extension.py`; 254 and corrupted boundaries are not.

## 3. Conflict with aligning fallback `ecc_decode` to native semantics

No existing test pins fallback-only behavior, so none conflicts. The two backend
pins are `test_codec_parity_matrix.py:268` (native) and `:349-368` (reedsolo +
native); `test_rust_extension.py` asserts the fallback only on clean inputs,
which the aligned implementation still satisfies (verified above for the clean
round-trip set). Backend-equality tests keep passing if the fallback becomes
native-identical.

## 4. Planned contract tests (note)

`plans/work-p5-c16-postfix-recipe-s27.md` §4–§6 plans a new contract test
(`test_ecc_decode_contract.py`) that will cover exactly the gaps above: fallback
corruption (correctable vector byte-identical across the three implementations,
`ERRORS=17` both backends raising), the partial-block branches (§6 R1: full
unrepairable → `ValueError`; `[33,254]` unrepairable → stripped data returned),
and the `<=32`-byte drop boundary (§6 R2: remainder 32 dropped, 33 processed, on
both sides). Once it lands, §2's first five gaps are covered; until then they
remain open.

## 5. Verdict

Audited set complete (six files); the PARITY S4/S7/N2 gap analysis stands
unchanged; no test conflicts with aligning the fallback to native semantics.
