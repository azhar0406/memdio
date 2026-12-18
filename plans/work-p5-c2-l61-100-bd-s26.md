# P5-C2-L61-100-BD-S26 — L61-100 of `c2-byte-parity-final-s24.txt`

**Task:** quote lines 61-100 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size / lines | 7,551 B / 148 lines |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |

## L61-100 (verbatim)

```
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

L67 is empty; L62-66 are cargo build lines indented 3-5 spaces; L68 `running 72 tests`; L69-100 are test lines, all `ok`. All lines end with a single LF.

## Result

L61-100 quoted above: the start of the merged cargo output (pyo3-ffi/pyo3/memdio-rs compile, Finished in 1.55s, running `byte_parity`), `running 72 tests`, and the first 32 test lines (header goldens, CRC, structure, malformed-input detection) all `ok`. Whole file: 7,551 B, 148 lines, SHA-256 `b3edf050…47d757`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l61-100-bd-s26.md` | created (this report) |
