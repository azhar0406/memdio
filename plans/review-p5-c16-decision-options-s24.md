# Review - P5 C16 decision-options draft (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p5-c16-decision-options-s24.md` (134 L) against `plans/work-p5-c16-deviation-disposition-fix-s24.md` and criterion 16 (`plans/phase5-exit-criteria.md:20`). Read-only.

## Verified live

- **Neutrality:** the file states it does not choose, and no option is labelled recommended/preferred. O1-equivalent (Option A code fix) and O2-equivalent (Option B user ruling) are demarcated as requested, with a third do-nothing gate (Option C).
- **Problem statement matches the code:** `ecc_decode` at `memdio_rs/__init__.py:163-178` loops `block[:RS_DATA_SIZE]` (223) regardless of block fullness, and appends `data[i:]` for the tail - exactly the described partial-codeword defect; `RS_DATA_SIZE=223`, `RS_NSYM=32` (L56-57). The §1.3 matrix reproduces from the disposition fix (0/1/32/33/222/223/224/254/255/446/447/500 rows; fallback correct only at multiples of 223, native correct at every length).
- **Criterion 16 is correctly the governing contract:** "No divergent shipped path or unapproved exception remains" - the options are exactly fix (A) or approved exception (B), plus defer (C), which matches.
- **D3 boundary:** the Rust caller `decode_bytes_with_header` (`lib.rs:541-560`) does match the description (CRC guard before `ReedSolomonECC::decode`, `unwrap_or_else` fallback); the Python caller `decode` (`:353`) checks CRC first. The open question (CRC scope on the full-frame path) is correctly identified and left open with the required next checks.
- **D5 boundary:** `encode_to_signal_py`/`decode_from_signal_py` are PyO3-registered at `lib.rs:717-718`; `memdio/core/multichannel.py:161/180/188` has `_bytes_to_slots`/`_slots_to_bytes`/`encode` - the described asymmetry holds. The harness-vs-shipped scope question is correctly left to a user/supervisor declaration, not resolved here.
- **Preconditions (§5):** D3 (same-input example + CRC scope + N1/N2 class), D3-ECC (O1 green matrix or O2 ruling), D4, D5 (export scope declared + evidence matched) map to the four open items, with N1 (`PARITY.md:42`) / N2 (`:43`) cited correctly.
- **Evidence limits stated:** the .so is 07:47:33Z, C12-rebuilt and not tie-recorded to source; no source-matched rebuild exists - consistent with the disposition fix's HEAD/capture provenance.

## Notes

- Read-only, one write. No required changes.
