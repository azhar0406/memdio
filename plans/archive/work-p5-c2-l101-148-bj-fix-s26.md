# WORK (FIX) — L101–148 verbatim of c2-byte-parity-final-s24.txt (s26-BJ-FIX)

**Task:** Re-issue `plans/work-p5-c2-l101-148-bj-s26.md` with the one change required by
`plans/review-work-p5-c2-l101-148-bj-s26.md`: correct the content summary of L101–L140. The quotation
itself was byte-exact and is unchanged.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-18T04:58Z UTC (re-measured) · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **7,551 B** |
| Lines | **148 lines** (`wc -l` = 148 = `splitlines()`; newline-terminated) — L101–148 is the 48-line tail ending at the file's last line |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git blob / commit / mtime / mode | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` / `dfdef82` / 2026-12-17T07:52:13Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the file, all in L1 (one U+2014 em dash) — L101–148 is pure ASCII |

## L101–148 — verbatim (line number + `|` prefix added only for display)

```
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
111|test s8_framed_C1_BFF ... ok
112|test s8_framed_C1_A ... ok
113|test s8_framed_C2_B223 ... ok
114|test s8_framed_C2_B222 ... ok
115|test s8_framed_C2_B224 ... ok
116|test s8_framed_C2_B255 ... ok
117|test s6_signal_c1_b00_matches_golden_full_comparison ... ok
118|test s8_framed_C2_B446 ... ok
119|test s1_header_C6_1MIB ... ok
120|test s8_framed_C2_B669 ... ok
121|test s8_framed_C3_RAND64 ... ok
122|test s8_framed_C4_ALLBYTE_X8 ... ok
123|test s8_framed_C4_FF_RUN ... ok
124|test s8_framed_C4_FOUR_BLOCKS ... ok
125|test s8_framed_C4_TWO_BLOCKS ... ok
126|test s8_framed_C5_CJK ... ok
127|test s8_framed_C4_ZERO_RUN ... ok
128|test s8_framed_C5_COMBINING ... ok
129|test s8_framed_C5_EMBEDDED_NUL ... ok
130|test s8_framed_C5_EMOJI ... ok
131|test s8_framed_C5_MEMOIRE ... ok
132|test s8_framed_C5_U1F3B6 ... ok
133|test s8_framed_C5_RTL ... ok
134|test s6_signal_c1_bff_matches_golden_full_comparison ... ok
135|test s8_framed_C4_ALTERNATING ... ok
136|test zlib_roundtrip_works_for_all_vectors ... ok
137|test s8_framed_C3_RAND4096 ... ok
138|test s8_framed_C6_1MIB ... ok
139|test s1_headers_match_goldens_for_all_vectors ... ok
140|test s8_framed_outputs_match_goldens ... ok
141|
142|test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
143|
144|
145|================================================================================
146|VERIFY SUMMARY:
147|  run 1: exit code 0; output_bytes=3010
148|  C2-VERDICT=PASS
```

L101–148 content bytes (UTF-8, excluding LF) sum to **1,687 B**. Indentation: L101–L145 are at
column 0; L147–L148 use a 2-space indent. L141/L143/L144 are empty; L145 is an 80-char `=` rule.

The slice is the tail of the C2 Rust byte-parity evidence: L101–L140 the individual `test … ok`
lines (40 passing tests in total: **39 tests with the `s1_`/`s2_`/`s4_`/`s5_`/`s6_`/`s8_` prefixes**
— headers, malformed-header detection, MC3M framing/slots, RS encoding, zlib streams, signal full
comparison, framed outputs for C0–C6 vectors — **plus the zlib round-trip test at L136**,
`test zlib_roundtrip_works_for_all_vectors ... ok`); L142 the cargo summary `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured;
0 filtered out; finished in 0.04s`; L145–L148 the `VERIFY SUMMARY:` block with L147 `  run 1: exit
code 0; output_bytes=3010` and L148 the final `  C2-VERDICT=PASS`.

## Byte-exact verification

A programmatic diff of the 48 quoted lines against the source `splitlines()` confirms **L101–L148 are
byte-exact**, including the empty lines, the 80-char `=` rule at L145, the 2-space indent at
L147–L148, the exact `72 passed; 0 failed; … finished in 0.04s` summary, and the `output_bytes=3010`
value. Line count confirmed two ways: `wc -l` = 148 and `splitlines()` = 148 (newline-terminated,
so both agree). L148 is the file's last line, so this slice is the complete tail.

## Consistency with existing reports

- Identity (7,551 B / 148 lines / SHA `b3edf050…d757` / blob `bf78e7d4` / `dfdef82` / mtime
  07:52:13Z) matches `review-work-p5-c123-recheck-s26.md:12`,
  `review-work-p5-c2-final-evidence-s26.md:11`, `work-p5-c123-recheck-s26.md:35`,
  `work-p5-c2-bytes-fix-s26.md:25`, `work-p5-c2-bytes-s26.md:14`,
  `work-p5-c2-c6-test-hashes-s26.md:13`, `work-p5-c2-evidence-facts-ap-s26.md:13,35,78`,
  `work-p5-c2-evidence-lines-f-s26.md:11`, and `work-p5-c2-evidence-size-check-s26.md:14,75`.
- Quoted content matches prior line-level quotes: `72 passed; 0 failed; 0 ignored; 0 measured;
  0 filtered out` (`review-p5-c1-c2-rerun-fix2-s24.md:15,42`, `work-p5-c1-c2-c3-final-package-s24.md:47`,
  `review-p5-c2-snapshot-evidence-s24.md:17`); L147 the sole VERIFY SUMMARY run with `exit code 0`
  and L148 `C2-VERDICT=PASS` (`review-work-p5-c2-final-evidence-s26.md:12`,
  `review-p5-c11-evidence-inventory-s24.md:21`, `review-work-p5-c2-unpinned-s26.md:14`).
  No conflicting quote found. Note `review-work-p5-c2-byte-parity-s25.md:9` cites a live rerun's
  `0.02s` vs the plan's `0.03s`; the captured s24 evidence at L142 records `0.04s` — timing is
  noise, and this report quotes the file verbatim.
- Context note: this is the FINAL FREEZE s24 C2 byte-parity evidence (native Rust, green). This
  report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L101–148 of `phase5-results/c2-byte-parity-final-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 148 lines / 7,551 B / SHA-256 `b3edf050…d757` (MD5 `0be6a5df…977`) / blob
`bf78e7d4…11c3`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:13Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l101-148-bj-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
