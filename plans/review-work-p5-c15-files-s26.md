# REVIEW — work-p5-c15-files-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Verified correct

- **PARITY.md §4 Claimed Test Targets** (L147-153) lists exactly the 5 files the plan quotes: test_native_python_byte_parity.py, test_codec_determinism.py, test_codec_parity_matrix.py, test_loader_pipeline_parity.py, test_parity_native_locator.py. All 5 exist on disk.
- **On-disk set:** `tests/test_*parity*.py` = the same 4 test files (plus, on the wider `*parity*.py` glob, `_parity_native.py`). The plan's "5 listed / 6 exist / 1 missing (_parity_native.py)" framing for the wider glob is correct.
- **Criterion-15 reading:** the exit-criteria text (L85) does say "filenames listed in PARITY.md equal the existing `tests/test_*parity*.py` files", and `_parity_native.py` does not match that glob (starts with `_`). The conclusion that set equality holds for the `test_*parity*.py` subset is correct, and the "no approximate parity wording" side was verified in a separate report.
- **`_parity_native.py` is a support module**, referenced in PARITY.md at line 124 ("enforced by `tests/_parity_native.py`").

## Required changes

1. **The "Files Verified" size table (L168-176) is wrong.** Live sizes vs the plan:
   | File | Plan | Live |
   |---|---|---|
   | PARITY.md | 8.9 KB | 14,688 B |
   | tests/test_native_python_byte_parity.py | 7.5 KB | 17,529 B |
   | tests/test_codec_determinism.py | 7.5 KB | 7,668 B (only match) |
   | tests/test_codec_parity_matrix.py | 4.7 KB | 22,337 B |
   | tests/test_loader_pipeline_parity.py | 2.8 KB | 18,049 B |
   | tests/test_parity_native_locator.py | 1.2 KB | 5,247 B |
   | tests/_parity_native.py | 3.5 KB | 12,626 B |
   Six of seven sizes are incorrect. Regenerate the table from live `stat`, or drop the size column if it is not part of the claim.

2. **Wrong line citation for `_parity_native.py` (Impact Assessment, L114).** The plan says it is "listed separately in PARITY.md lines 124 and 143". Line 124 does mention it; line 143 does not (line 153 is `test_parity_native_locator.py`, a different file). Cite line 124 only, or correct the second reference.

## Note (not a defect)

- The plan's headline "5 out of 5 claimed files exist" and "1 additional file not listed" are correct; only the supporting size table and one line citation need correction.
