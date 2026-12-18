# Review — work-p5-c16-ecc-test-coverage-fix-s27 (s29)

**Date:** 2026-12-18 · **Reviewer:** session 29 · **HEAD:** `e1b9066` · **Verdict: APPROVED**

Fixes: `plans/review-work-p5-c16-ecc-test-coverage-s27.md` (CHANGES_REQUESTED) against
`plans/work-p5-c16-ecc-test-coverage-s27.md`.

## Required change verified

1. **Audit set now includes `tests/test_rust_extension.py`.** The fix's audited set is six
   files and the report adds `tests/test_rust_extension.py` (179 L). Live checks:
   - `TestECC` class at `tests/test_rust_extension.py:62` with direct
     `memdio_rs.ecc_decode` calls at `:77`, `:80`, `:87`, `:95`, `:114` ✅
   - encode-length loop over n = 0/1/32/100/223/224/300/446/500/1000 at `:106-114` ✅
   - the file asserts the fallback only on clean/round-trip inputs, so the §2 conclusion
     (no test pins fallback decode under corruption) is unchanged ✅

## Live reproduction of audited set, line counts and claims

| File | Claimed L | Live `wc -l` |
|---|---|---|
| `tests/test_codec_parity_matrix.py` | 526 | 526 ✅ |
| `tests/test_native_python_byte_parity.py` | 436 | 436 ✅ |
| `tests/test_ecc.py` | 25 | 25 ✅ |
| `tests/test_codec_determinism.py` | 222 | 222 ✅ |
| `tests/test_reedsolo_dependency.py` | 414 | 414 ✅ |
| `tests/test_rust_extension.py` | 179 | 179 ✅ |

- `_assert_golden_byte_row`: both-backend `ecc_encode` at `test_codec_parity_matrix.py:259-260`,
  native-only `ecc_decode` at `:268` ✅
- `test_p_c06_c4_corruption` at `:349`; native `ecc_decode` calls at `:361`, `:368` ✅
- `test_native_python_byte_parity.py`: `ecc_encode` agreement at `:288-297` / `:312-316`;
  `ecc_decode` only in the surface list at `:136` ✅
- `test_ecc.py` has no fallback/native ECC use; `test_reedsolo_dependency.py` covers
  ImportError / corrupt-blob / legacy-blob rejection ✅

## Non-blocking notes

- The determinism summary describes `test_codec_determinism.py:110-126` inputs as
  "b"", 223, 224, 300, 1000"; live it also includes `b"\xa5"` and `rng.randbytes(64)`
  (`:110-117`). The claim's substance (encode-only) is correct: that file never calls
  `ecc_decode`.
- The prior review cited `TestECC` at `:63-114`; the class statement is at `:62`.

## Required changes

None.
