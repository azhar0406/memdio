# P5-C2-L71-110-EG-S26 — Lines 71–110 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** Quote lines 71–110 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean (HEAD blob
`bf78e7d4…`). Lines 71–110 (40 lines) are the **passing-test results** of the criterion-2 byte-parity
test run — each line is a `pytest` result record of the form
`test <name> ... ok`, terminated by `ok` and separated from the test name by **three ASCII periods**
(`...`), not an ellipsis glyph or an em dash. All 40 lines end in `ok`, i.e. all 40 tests in this
window passed. The test names cover the `s1_header_*` family (header structure, header byte-cases
`B00`/`BFF`/`B223`/`B222`/`B224`/`B255`/`B446`/`B669`/`A`/`RAND64`/`TWO_BLOCKS`/`ZERO_RUN`/`ALLBYTE_X8`/
`ALTERNATING`/`COMBINING`/`FF_RUN`, plus Unicode/emoji/CJK/memoire/RTL/`U1F3B6`/empty-byte cases), the
`s4_malformed_*` family (bad version, CRC flip, length overrun, bad magic, truncated header), the
`s5_mc3m_*` framing/slots family, `s4_rs_encoding_*`, `s2_zlib_streams_*`, and the opening of the `s8_framed_*`
family (`C0_EMPTY`, `B00`). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and
`cat -A`) and carries no trailing whitespace.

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
|---:|---|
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

## Notes on the window

- Every line follows the identical shape `test <name> ... ok`: the keyword `test`, a space, the test
  name, a space, three ASCII periods (`...`), a space, and the status `ok`.
- All 40 lines end in `ok` — every test in this window passed (there is no `FAILED`, `ERROR`, or
  `SKIPPED` line in the window).
- Test-name families present: `s1_header_*` (structure, byte-cases, block-cases, and Unicode/emoji/CJK/
  memoire/RTL/`U1F3B6`/empty cases), `s4_malformed_*` (bad version, CRC flip, length overrun, bad magic,
  truncated header, RS-encoding), `s5_mc3m_*` (framing/slots), `s2_zlib_streams_*`, and the opening of
  `s8_framed_*`.
- Each line ends with a single `$` (LF) and carries no trailing whitespace (confirmed via `cat -A`).

## Non-ASCII check

`sed -n '71,110p' c2-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is
pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences). The `...` separator is three ASCII periods (`0x2E`), not an ellipsis or em dash.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 71–110 of `c2-byte-parity-final-s24.txt` (7,551 B / 148 L, tracked and clean, blob `bf78e7d4…`)
are quoted verbatim above. This 40-line window is the passing-test-results body of the criterion-2
byte-parity run: every line is `test <name> ... ok` (three ASCII-period separator, status `ok`), and all
40 tests passed. The test names span the `s1_header_*`, `s4_malformed_*`, `s5_mc3m_*`, `s2_zlib_streams_*`,
and (opening) `s8_framed_*` families. The window is pure ASCII with no trailing whitespace.
