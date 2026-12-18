# P5-C2-L61-100-BY-S26 Verification Report

**Task:** Quote lines 61-100 verbatim of `c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Verbatim Extraction
The lines 61-100 of `phase5-results/c2-byte-parity-final-s24.txt` are as follows:

```text
stdout+stderr (verbatim, merged; complete):
   Compiling pyo3-ffi v0.29.3
   Compiling pyo3 v0.29.3
   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s
     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)

running 72 tests
test s1_header_1b_matches_golden_c1_a ... ok
test crc32_computed_correctly_for_test_payloads ... ok
test header_structure_is_correct ... ok
test s1_header_C1_B00 ... ok
test s1_header_C1_BFF ... ok
test s1_header_C0_EMPTY ... ok
test s1_header_C2_B223 ... ok
test s1_header_C2_B222 ... ok
test s1_header_C2_B224 ... ok
test s1_header_C2_B255 ... ok
test s1_header_C2_B446 ... ok
test s1_header_C2_B669 ... ok
test s1_header_C1_A ... ok
test s1_header_C3_RAND64 ... ok
test s1_header_C4_TWO_BLOCKS ... ok
test s1_header_C4_ZERO_RUN ... ok
test s1_header_C4_ALLBYTE_X8 ... ok
test s1_header_C4_ALTERNATING ... ok
test s1_header_C5_COMBINING ... ok
test s1_header_C4_FF_RUN ... ok
test s1_header_C5_EMBEDDED_NUL ... ok
test s1_header_C5_EMOJI ... ok
test s1_header_C5_CJK ... ok
test s1_header_C5_MEMOIRE ... ok
test s1_header_C5_RTL ... ok
test s1_header_C5_U1F3B6 ... ok
test s1_header_empty_bytes_match_golden ... ok
test s1_header_C4_FOUR_BLOCKS ... ok
test s4_malformed_bad_version_detected ... ok
test s4_malformed_crc_flip_detected ... ok
test s4_malformed_length_overrun_detected ... ok
test s4_malformed_bad_magic_detected ... ok
```

## Conclusion
Lines 61-100 of `phase5-results/c2-byte-parity-final-s24.txt` have been recorded verbatim.
