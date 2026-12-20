# P5-C2-L71-110-FH-S26 — L71–110 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 71–110 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window is a contiguous slice of the cargo test result list: results **#3–#42 of the
72** recorded passes, covering the `header_structure` test, all **26** `s1_header_*` cases, **six**
`s4_malformed_*`/`s4_rs_encoding_*` cases, **four** `s5_*` cases, `s2_zlib_streams_match_goldens`
and the first **two** `s8_framed_*` cases. The quote is a **1,450-byte** block at byte offsets
**4,780–6,229**, made of **1,411 content bytes = 1,411 characters** (the window is pure ASCII) plus
**39** newlines; L110's LF sits at byte **6,230** and L111 begins at **6,231**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `cargo test` run was **not** re-executed; its result lines are quoted as recorded and
cross-checked against the test source.
**Capture:** **2026-12-17T22:07Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B / 148
lines, born `07:52:13Z`, after the final snapshot capture `07:51:12Z`). Sibling records are distinct:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B / 148** | **the target**: refreshed RUN 1 record |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B / 102 | earlier s24 run of the same test |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B / 92 | earlier Ubuntu CI-style record |

The file is absent from **both** snapshot manifests, so no tree copy exists. No file was created,
moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** (`wc -c` = `stat` size) |
| Lines | **148** (`wc -l` = 148; 148 LF; L148 terminated; 0 CR) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Charset in window | **pure ASCII** (1,411 bytes = 1,411 characters); the file's only non-ASCII byte is the U+2014 em dash on L1 |
| Blanks | **none** in L71–L110 |
| Leading spaces | **none** — all 40 window lines start at column 0 |
| Trailing whitespace | none; no tabs, no CR |
| Longest window line | **59 B (L106)**, `test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok` |
| Layout | L71 `header_structure_is_correct`; L72–L96 the 26 `s1_header_*` results; L97–L102 the `s4` results; L103–L105 `s5`; L106 `s4_rs_encoding`; L107 `s5_mc3m_framed_match_goldens`; L108 `s2_zlib_streams_match_goldens`; L109–L110 the first two `s8_framed_*` results |

Arithmetic that closes: **1,411 content bytes = 1,411 characters** (pure ASCII) and **1,411 + 39 =
1,450 B** for the block; L110 ends at byte 6,229 and its LF at 6,230.

## 2. L71–110, verbatim (byte-exact block)

Line numbers are 71 through 110; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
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

## 3. Line map

- **L71** `test header_structure_is_correct ... ok` — a direct `#[test]`.
- **L72–L81** ten `s1_header_*` cases: C1_B00, C1_BFF, C0_EMPTY, C2_B223, C2_B222, C2_B224, C2_B255, C2_B446, C2_B669, C1_A.
- **L82–L94** the remaining macro cases in output order: C3_RAND64 (L82), C4_TWO_BLOCKS (L83), C4_ZERO_RUN (L84), C4_ALLBYTE_X8 (L85), C4_ALTERNATING (L86), C5_COMBINING (L87), C4_FF_RUN (L88), C5_EMBEDDED_NUL (L89), C5_EMOJI (L90), C5_CJK (L91), C5_MEMOIRE (L92), C5_RTL (L93), C5_U1F3B6 (L94).
- **L95** `test s1_header_empty_bytes_match_golden ... ok` — direct test, inside the s1 run.
- **L96** `test s1_header_C4_FOUR_BLOCKS ... ok`; **L101** `test s1_header_C3_RAND4096 ... ok` — the 26th and 25th macro cases, interleaved with the s4/s5 output.
- **L97–L100, L102** the six `s4_*` results: bad_version, crc_flip, length_overrun, bad_magic, truncated_header (plus L106 below).
- **L103–L105** `s5_mc3m_framed_c0_matches_golden`, `s5_mc3m_slots_match_goldens`, `s5_slots_empty_matches_golden`.
- **L106** `test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok` (longest window line, 59 B).
- **L107** `test s5_mc3m_framed_match_goldens ... ok`; **L108** `test s2_zlib_streams_match_goldens ... ok`.
- **L109–L110** `test s8_framed_C0_EMPTY ... ok` and `test s8_framed_C1_B00 ... ok`; the s8 run continues at L111.

## 4. Per-line measurements (L71–L110)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L71 | 39 | 39 | 4,780–4,818 | 0 | 0 |
| L72 | 28 | 28 | 4,820–4,847 | 0 | 0 |
| L73 | 28 | 28 | 4,849–4,876 | 0 | 0 |
| L74 | 30 | 30 | 4,878–4,907 | 0 | 0 |
| L75 | 29 | 29 | 4,909–4,937 | 0 | 0 |
| L76 | 29 | 29 | 4,939–4,967 | 0 | 0 |
| L77 | 29 | 29 | 4,969–4,997 | 0 | 0 |
| L78 | 29 | 29 | 4,999–5,027 | 0 | 0 |
| L79 | 29 | 29 | 5,029–5,057 | 0 | 0 |
| L80 | 29 | 29 | 5,059–5,087 | 0 | 0 |
| L81 | 26 | 26 | 5,089–5,114 | 0 | 0 |
| L82 | 31 | 31 | 5,116–5,146 | 0 | 0 |
| L83 | 35 | 35 | 5,148–5,182 | 0 | 0 |
| L84 | 33 | 33 | 5,184–5,216 | 0 | 0 |
| L85 | 35 | 35 | 5,218–5,252 | 0 | 0 |
| L86 | 36 | 36 | 5,254–5,289 | 0 | 0 |
| L87 | 34 | 34 | 5,291–5,324 | 0 | 0 |
| L88 | 31 | 31 | 5,326–5,356 | 0 | 0 |
| L89 | 37 | 37 | 5,358–5,394 | 0 | 0 |
| L90 | 30 | 30 | 5,396–5,425 | 0 | 0 |
| L91 | 28 | 28 | 5,427–5,454 | 0 | 0 |
| L92 | 32 | 32 | 5,456–5,487 | 0 | 0 |
| L93 | 28 | 28 | 5,489–5,516 | 0 | 0 |
| L94 | 31 | 31 | 5,518–5,548 | 0 | 0 |
| L95 | 46 | 46 | 5,550–5,595 | 0 | 0 |
| L96 | 36 | 36 | 5,597–5,632 | 0 | 0 |
| L97 | 45 | 45 | 5,634–5,678 | 0 | 0 |
| L98 | 42 | 42 | 5,680–5,721 | 0 | 0 |
| L99 | 48 | 48 | 5,723–5,770 | 0 | 0 |
| L100 | 43 | 43 | 5,772–5,814 | 0 | 0 |
| L101 | 33 | 33 | 5,816–5,848 | 0 | 0 |
| L102 | 50 | 50 | 5,850–5,899 | 0 | 0 |
| L103 | 44 | 44 | 5,901–5,944 | 0 | 0 |
| L104 | 39 | 39 | 5,946–5,984 | 0 | 0 |
| L105 | 41 | 41 | 5,986–6,026 | 0 | 0 |
| L106 | 59 | 59 | 6,028–6,086 | 0 | 0 |
| L107 | 40 | 40 | 6,088–6,127 | 0 | 0 |
| L108 | 41 | 41 | 6,129–6,169 | 0 | 0 |
| L109 | 30 | 30 | 6,171–6,200 | 0 | 0 |
| L110 | 28 | 28 | 6,202–6,229 | 0 | 0 |

Span **bytes 4,780–6,229 = 1,450 bytes**; the fenced block is the same **1,450 bytes**, made of
**1,411 content bytes = 1,411 characters** plus **39** newlines. L110 ends at byte 6,229; its LF sits
at **6,230**, and L111 begins at **6,231**. Every line has equal char and byte counts (pure ASCII), no
line is indented, no line is blank and no line has trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| 40 result lines, all `... ok` | ✅ every window line ends with the literal ` ... ok`; the file holds **72** result lines in total (L69–L140) and **no** `FAILED` text anywhere |
| Window is a contiguous slice | ✅ the 72 results start at L69 (`s1_header_1b_matches_golden_c1_a`) and end at L140; L71–L110 are results **#3–#42**, with no gap and no reordering |
| Each test name exists | ✅ all **40** names resolve in `memdio-rs/tests/byte_parity.rs`: **13** are direct `fn` definitions and **27** are generated by the `s1_tests!`/`s8_tests!` macros (macro ids `C1_B00`, `C4_TWO_BLOCKS`, `C5_EMOJI`, `C0_EMPTY`, `C1_B00`, …) |
| Category mix | ✅ 26 `s1_header_*` (the full macro set), 6 `s4_*`, 4 `s5_*`, 1 `s2_*`, 2 `s8_*`, 1 `header_structure_is_correct` = 40 |
| L68/L69 context on both sides | ✅ L68 above the window is `running 72 tests`; L70 is the first `... ok` (byte_parity's golden header test), so the window starts at the third result |
| Criterion 2 | ✅ `plans/phase5-exit-criteria.md:6` requires `(cd memdio-rs && cargo test --locked --test byte_parity)` to exit 0; the file records `exit code: 0` on L60 |
| Snapshot state | ✅ absent from both manifests (born after both captures), so this file is the live authority |

## 6. Byte-exactness traps

- **The window is a slice of the result list, not a section.** It starts mid-run at L71 and ends
  mid-`s8` at L110; quoting “the test output” would include L68 and L69–L70 or run to L140.
- **Test order is not alphabetical.** The cargo output interleaves `s1_header_C3_RAND4096` (L101) and
  `s4_rs_encoding…` (L106) between the s4/s5 results; sorting or regrouping the lines is byte-visible.
- **`... ok` is three dots plus ` ok`**, never an ellipsis character, and each line has exactly one
  space before `test` (none) and after `...`.
- **Pure ASCII window**, so bytes = chars on every line.
- **No blank lines, no indentation, no trailing whitespace**; `cat -A` shows only `$` end-of-line
  markers.
- **The macro-generated names carry the fixture id in the function name** (`s1_header_C2_B223`,
  `s8_framed_C1_B00`); collapsing case or dropping `s1_header_` breaks the match.
- **L106 is 59 B** — the longest window line; re-wrapping it breaks the 40-line count.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c2*.md` against joined L71–L110 finds **14 block
reproductions** — **13 exact** and **1 display-prefixed** (`N|` labels that strip back to the same
1,450 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l71-110-cm-s26.md` | L71–110 block | ✅ 1,450 B, byte-identical |
| `work-p5-c2-l71-110-cw-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-cz-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-de-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-dh-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-di-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-dk-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-dm-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-dp-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-dt-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-eg-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-er-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-ew-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-db-s26.md` | L71–110 block | ⚠️ display-prefixed `N|`: 1,581 B = 1,450 + 131 label overhead; strips to 1,450 B |
| `plans/phase5-exit-criteria.md:6` | criterion 2 command | ✅ same `cargo test --locked --test byte_parity`, run from `memdio-rs/` |
| `phase5-results/INDEX.md:11` (row 2) | `c2-byte_parity-{ubuntu,macos}.txt` (2) + CI logs | ⚠️ the row names the older pair, not this `-final-s24` refresh |
| Sibling records | `c2-byte-parity-s24.txt` (4,249 B / 102 L), `c2-byte_parity-ubuntu.txt` (4,538 B / 92 L) | ✅ distinct documents |

No checked record gives a different text, size or digest for L71–L110. The only deltas are the one
presentation prefix and the stale INDEX naming.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse`, `git log`, plus a `.venv/bin/python` pass that split the
  file on `\n` (148 parts), computed per-line chars/bytes/offsets/leading/trailing spaces for
  L71–L110, the blank/CR/tab/ASCII censuses, the `... ok` and `FAILED` censuses, the result-index
  mapping (window = results #3–#42 of 72), the test-name resolution against
  `memdio-rs/tests/byte_parity.rs` (direct `fn` plus `s1_tests!`/`s8_tests!` ids), and
  extraction/re-comparison of every fenced block in `plans/*c2*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  40 lines (1,450 bytes); it was not retyped.
- No cargo test, build, benchmark or gate was executed.

Only `plans/work-p5-c2-l71-110-fh-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l71-110-fh-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T22:07Z; sizes, hashes, offsets and Git states are capture-time.*
