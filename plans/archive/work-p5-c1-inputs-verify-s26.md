# P5-C1-INPUTS-VERIFY-S26 Report

**Task:** Verify the 11 input hashes from `plans/work-p5-c1-inputs-fix-s25.md` live.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Input Hash Verification
The 11 input files were identified from the fix report and their current SHA-256 hashes were computed and compared.

| File Path | Claimed Hash | Live Hash | Result |
| :--- | :--- | :--- | :---: |
| `memdio-rs/tests/gen_parity_goldens.py` | `7234676b... f57a` | `7234676b... f57a` | ✅ |
| `memdio_rs/__init__.py` | `3ba5d3b0... 0fdd` | `3ba5d3b0... 0fdd` | ✅ |
| `memdio/core/encoder.py` | `d5532650... aa40` | `d5532650... aa40` | ✅ |
| `memdio/core/multichannel.py` | `53db6178... 1ce4` | `53db6178... 1ce4` | ✅ |
| `memdio/core/ecc.py` | `a13ee10e... ddf` | `a13ee10e... ddf` | ✅ |
| `memdio/__init__.py` | `3ebbb406... fd5c` | `3ebbb406... fd5c` | ✅ |
| `memdio/core/__init__.py` | `e3b0c442... b855` | `e3b0c442... b855` | ✅ |
| `.venv/.../reedsolo.py` | `8cafe0ce... 4e4` | `8cafe0ce... 4e4` | ✅ |
| `tests/parity_vectors/codec_vectors.json` | `16a46764... ef1` | `16a46764... ef1` | ✅ |
| `tests/parity_vectors/signals.bin` | `3c2ad100... d1b1` | `3c2ad100... d1b1` | ✅ |
| `memdio-rs/tests/parity_goldens.rs` | `ada1c0a5... f962` | `ada1c0a5... f962` | ✅ |

## Conclusion
All 11 input hashes from the `s25` fix report are **verified and match the live files exactly** at the current HEAD.
