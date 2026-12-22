# Phase 5 C15 Evidence Regeneration Summary (S27)

This document summarizes the a-priori regeneration of the C15 set-equality and forbidden-wording checks.

## 1. Execution Results

The commands were executed against the live `PARITY.md` and `tests/` directory.

**Command 1 (Set-Equality Check):**
- **Action:** Compare list of `tests/test_*.py` in `PARITY.md` against files matching `tests/test_*parity*.py` on disk.
- **Result:**
    - `listed (all tests/test_*.py in PARITY.md):` ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
    - `listed ∩ parity-glob:` ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
    - `actual (tests/test_*parity*.py on disk):` ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
    - `missing (actual - listed):` []
    - `extra (listed_parity - actual):` []
    - **Verdict:** `SET EQUALITY: PASS`
- **Exit Code:** 0

**Command 2 (Forbidden Wording Check):**
- **Action:** `grep -niE 'approximate[[:space:]]+parity' PARITY.md`
- **Result:** (No output)
- **Exit Code:** 1 (Correct result for a negative-match gate).

---

## 2. Provenance and Baseline

- **PARITY.md SHA-256:** `92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4`
- **Test File Set (Actual):**
    - `tests/test_codec_parity_matrix.py`
    - `tests/test_loader_pipeline_parity.py`
    - `tests/test_native_python_byte_parity.py`
    - `tests/test_parity_native_locator.py`

## 3. Conclusion

The current state of `PARITY.md` and the `tests/` directory perfectly matches the expected set-equality and forbidden-wording requirements. No divergence from the frozen baseline has been introduced by recent planning or a-priori checks.
