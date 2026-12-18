# P5-C2-L71-110-SA-S26 — Lines 71–110 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 71–110 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean (HEAD blob
`bf78e7d4…`). Lines 71–110 (40 lines) are a **contiguous block of `cargo test` result lines** deep in
the pass-output body of this criterion-2 byte-parity evidence record (session 24, final freeze `s24`).
Every one of the 40 lines follows the identical `<test-name> ... ok` shape and is **pure ASCII** with no
trailing whitespace. The window spans a run of `s1_header_*` header-structure vectors (lines 71–96,
including `header_structure_is_correct`, the `C1_B00`/`C1_BFF`/`C0_EMPTY`/`C2_B*`/`C3_RAND64`/`C4_*`
and `C5_*` vectors, and `s1_header_empty_bytes_match_golden`), then the `s4_malformed_*` detection tests
(lines 97–100 and 102), the `s5_mc3m`/`s5_slots` framing-and-slot golden-match tests (lines 103–105,
107), the `s4_rs_encoding` (line 106), `s2_zlib_streams` (line 108), and the opening of the `s8_framed_*`
block (lines 109–110, `s8_framed_C0_EMPTY`, `s8_framed_C1_B00`). The window is **pure ASCII** (verified
with `grep -P '[^\x00-\x7F]'` and `cat -A`) and carries no trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size (bytes) | 7,551 |
| Lines (`wc -l`) | 148 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c2-byte-parity-final-s24.txt` | 148 |
| Bytes | `wc -c c2-byte-parity-final-s24.txt` | 7,551 |
| SHA-256 | `sha256sum c2-byte-parity-final-s24.txt` | `b3edf050…d757` |

## Lines 71–110 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 71 | `test header_structure_is_correct ... ok` |
| 72 | `test s1_header_C1_B00 ... ok` |
| 73 | `test s1_header_C1_BFF ... ok` |
| 74 | `test s1_header_C0_EMPTY ... ok` |
| 75 | `test s1_header_C2_B223 ... ok` |
| 76 | `test s1_header_C2_B222 ... ok` |
| 77 | `test s1_header_C2_B224 ... ok` |
| 78 | `test s1_header_C2_B255 ... ok` |
| 79 | `test s1_header_C2_B446 ... ok` |
| 80 | `test s1_header_C2_B669 ... ok` |
| 81 | `test s1_header_C1_A ... ok` |
| 82 | `test s1_header_C3_RAND64 ... ok` |
| 83 | `test s1_header_C4_TWO_BLOCKS ... ok` |
| 84 | `test s1_header_C4_ZERO_RUN ... ok` |
| 85 | `test s1_header_C4_ALLBYTE_X8 ... ok` |
| 86 | `test s1_header_C4_ALTERNATING ... ok` |
| 87 | `test s1_header_C5_COMBINING ... ok` |
| 88 | `test s1_header_C4_FF_RUN ... ok` |
| 89 | `test s1_header_C5_EMBEDDED_NUL ... ok` |
| 90 | `test s1_header_C5_EMOJI ... ok` |
| 91 | `test s1_header_C5_CJK ... ok` |
| 92 | `test s1_header_C5_MEMOIRE ... ok` |
| 93 | `test s1_header_C5_RTL ... ok` |
| 94 | `test s1_header_C5_U1F3B6 ... ok` |
| 95 | `test s1_header_empty_bytes_match_golden ... ok` |
| 96 | `test s1_header_C4_FOUR_BLOCKS ... ok` |
| 97 | `test s4_malformed_bad_version_detected ... ok` |
| 98 | `test s4_malformed_crc_flip_detected ... ok` |
| 99 | `test s4_malformed_length_overrun_detected ... ok` |
| 100 | `test s4_malformed_bad_magic_detected ... ok` |
| 101 | `test s1_header_C3_RAND4096 ... ok` |
| 102 | `test s4_malformed_truncated_header_detected ... ok` |
| 103 | `test s5_mc3m_framed_c0_matches_golden ... ok` |
| 104 | `test s5_mc3m_slots_match_goldens ... ok` |
| 105 | `test s5_slots_empty_matches_golden ... ok` |
| 106 | `test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok` |
| 107 | `test s5_mc3m_framed_match_goldens ... ok` |
| 108 | `test s2_zlib_streams_match_goldens ... ok` |
| 109 | `test s8_framed_C0_EMPTY ... ok` |
| 110 | `test s8_framed_C1_B00 ... ok` |

Raw verbatim (no prefix):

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
