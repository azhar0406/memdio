# WORK — L71–110 verbatim of c2-byte-parity-final-s24.txt (s26-DB)

**Task:** quote lines 71–110 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the pytest test names quoted below are evidence text, not checks executed here).

**Capture:** 2026-12-17T20:42:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-cm/-cw/-cz`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L71–110 is a 40-line middle slice inside the `running 72 tests` pytest result block |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, all on L1 — this slice is pure ASCII |
| Copies | 1 copy (the live file; no snapshot-tree copy) |

## L71–110 — verbatim (line number + `|` prefix added only for display)

```
71|test header_structure_is_correct ... ok
72|test s1_header_C1_B00 ... ok
73|test s1_header_C1_BFF ... ok
74|test s1_header_C0_EMPTY ... ok
75|test s1_header_C2_B223 ... ok
76|test s1_header_C2_B222 ... ok
77|test s1_header_C2_B224 ... ok
78|test s1_header_C2_B255 ... ok
79|test s1_header_C2_B446 ... ok
80|test s1_header_C2_B669 ... ok
81|test s1_header_C1_A ... ok
82|test s1_header_C3_RAND64 ... ok
83|test s1_header_C4_TWO_BLOCKS ... ok
84|test s1_header_C4_ZERO_RUN ... ok
85|test s1_header_C4_ALLBYTE_X8 ... ok
86|test s1_header_C4_ALTERNATING ... ok
87|test s1_header_C5_COMBINING ... ok
88|test s1_header_C4_FF_RUN ... ok
89|test s1_header_C5_EMBEDDED_NUL ... ok
90|test s1_header_C5_EMOJI ... ok
91|test s1_header_C5_CJK ... ok
92|test s1_header_C5_MEMOIRE ... ok
93|test s1_header_C5_RTL ... ok
94|test s1_header_C5_U1F3B6 ... ok
95|test s1_header_empty_bytes_match_golden ... ok
96|test s1_header_C4_FOUR_BLOCKS ... ok
97|test s4_malformed_bad_version_detected ... ok
98|test s4_malformed_crc_flip_detected ... ok
99|test s4_malformed_length_overrun_detected ... ok
100|test s4_malformed_bad_magic_detected ... ok
101|test s1_header_C3_RAND4096 ... ok
102|test s4_malformed_truncated_header_detected ... ok
103|test s5_mc3m_framed_c0_matches_golden ... ok
104|test s5_mc3m_slots_match_goldens ... ok
105|test s5_slots_empty_matches_golden ... ok
106|test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok
107|test s5_mc3m_framed_match_goldens ... ok
108|test s2_zlib_streams_match_goldens ... ok
109|test s8_framed_C0_EMPTY ... ok
110|test s8_framed_C1_B00 ... ok
```

L71–110 content bytes (UTF-8, excluding LF) sum to **1,411 B**. All 40 lines are
`test <name> ... ok` pytest result lines at column 0 (no indentation, no empty lines, no non-ASCII
characters). The `|` prefixes are display-only additions.

The slice is the middle of the C2 Rust byte-parity pytest output: the `running 72 tests` banner is at
L68 (outside this slice), and the individual `test ... ok` lines run from L69 through L140. L71–110
cover 40 consecutive passing tests spanning the `s1_header_*` header-vector cases (C0/C1/C2/C3/C4/C5
variants incl. empty-byte, combining, embedded-NUL, emoji, CJK, MEMOIRE, RTL and U+1F3B6 cases), the
`s4_malformed_*` negative cases (bad version, CRC flip, length overrun, bad magic, truncated header),
the `s5_mc3m_*`/`s5_slots_*` framing cases, the `s4_rs_encoding_*`/`s2_zlib_streams_*` golden-match
cases and the start of the `s8_framed_*` cases. All 40 lines report `... ok` (no failures). L1–L70 and
L111–L148 (including the closing `C2-VERDICT=PASS` at L148) are outside this slice and are not quoted
here.

## Byte-exact verification

A programmatic diff of the 40 quoted lines against the source `splitlines()` confirms **L71–L110 are
byte-exact**, including every test name, the ` ... ok` suffixes, the `_` separators and the exact
byte counts of each line. Line count confirmed two ways: `wc -l` = 148 and `splitlines()` = 148
(newline-terminated). Slice content = 1,411 B. The single copy is, trivially, identical to
itself.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` / MD5 `0be6a5df7689bc07d6116e3540d03977` / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` /
  mtime 07:52:13Z) matches `review-work-p5-c123-recheck-s26.md:12`,
  `review-work-p5-c2-evidence-lines-f-s26.md:9`,
  `review-work-p5-c2-evidence-size-check-s26.md:8`,
  `review-work-p5-c2-final-evidence-check-s26.md:8`, `review-work-p5-c2-final-evidence-s26.md:11`,
  `review-work-p5-c2-hash-s26.md:17`, and the earlier exact-range reports
  `work-p5-c2-l71-110-cm/cw/cz-s26.md` plus the adjacent `l36-70` and `l111-148` reports.
- Quoted content matches prior line-level quotes of this test-output block in the exact-range
  companions. No conflicting quote found.
- Context note: C2 is the final Rust byte-parity evidence (`running 72 tests`, all passing,
  `C2-VERDICT=PASS` at L148); this slice is 40 consecutive passing test result lines. This report
  merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L71–110 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact (1,411 B middle slice of 40 `test ... ok` lines; whole file 7,551 B / 148 lines).
Source file: 148 lines / 7,551 B / SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` (MD5 `0be6a5df7689bc07d6116e3540d03977`) / blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked-clean at
`dfdef82`, mtime 2026-12-17T07:52:13Z. This was a read-only quote and identity check — no test, build,
benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l71-110-db-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
