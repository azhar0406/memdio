# P5-C2-L71-110-KV-S26 — L71-110 of `c2-byte-parity-final-s24.txt`

**Task:** quote lines 71-110 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size / lines | 7,551 B / 148 lines |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |

## L71-110 (verbatim)

```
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
test s1_header_C3_RAND4096 ... ok
test s4_malformed_truncated_header_detected ... ok
test s5_mc3m_framed_c0_matches_golden ... ok
test s5_mc3m_slots_match_goldens ... ok
test s5_slots_empty_matches_golden ... ok
test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok
test s5_mc3m_framed_match_goldens ... ok
test s2_zlib_streams_match_goldens ... ok
test s8_framed_C0_EMPTY ... ok
test s8_framed_C1_B00 ... ok
```

No line in L71-110 is empty. All lines end with a single LF.

## Result

L71-110 quoted above: the middle of RUN 1's merged cargo test output for the 72 `byte_parity` tests, each `... ok` (header structure, s1 header C0-C5 cases, s4 malformed detection, s5 MC3M framing, s8 framed cases). Whole file: 7,551 B, 148 lines, SHA-256 `b3edf050…47d757`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l71-110-kv-s26.md` | created (this report) |
