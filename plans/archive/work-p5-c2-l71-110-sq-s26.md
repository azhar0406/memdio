# P5-C2-L71-110-SQ-S26 — lines 71–110 (verbatim) of `c2-byte-parity-final-s24.txt`

**Task:** quote lines 71–110 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim. This is
the fifth assignment of this window (suffix `sq`); the same window was already reported as
`plans/work-p5-c2-l71-110-sg-s26.md`, `plans/work-p5-c2-l71-110-sk-s26.md`,
`plans/work-p5-c2-l71-110-sl-s26.md` and `plans/work-p5-c2-l71-110-sp-s26.md`, and the bytes below are
unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded `cargo test --locked --test byte_parity` run was **not**
re-executed.
**Capture:** 2026-12-18T05:55Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c2 :N` = `phase5-results/c2-byte-parity-final-s24.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`.

## 1. Verdict

`phase5-results/c2-byte-parity-final-s24.txt` is **148 lines / 7,551 bytes**, tracked and clean (blob
`bf78e7d40938…`), SHA-256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`. It is the final-freeze criterion-2 evidence record: header,
native-extension provenance, build-input digests, and then the captured `cargo test` output.

Lines 71–110 are a **middle window inside that captured output**: the second half of the
`running 72 tests` block — forty consecutive `test <name> ... ok` lines. The `Compiling`/\`Finished\`
lines, the `Running tests/byte_parity.rs` line, the blank line and `running 72 tests` are L63–L68
and the first two test lines are L69–L70, all **outside** the window; the remaining test lines and
the `test result: ok. 72 passed …` summary (L142) are also outside. The window therefore starts and
ends mid-list and is **not** a complete block of output.

As a block the 40 lines are **1,450 bytes** at offsets **4,780–6,229**: **1,411 content bytes =
1,411 characters** (pure ASCII) plus **39** newlines. The newline after L110 (offset 6,230) is outside
the block.

Traps preserved: **no blank lines**, **no indents, no tabs, no CR, no trailing whitespace**, every line
ends in `... ok`, and the window holds **40 differently named tests** spanning suites s1, s2, s4, s5 and
s8.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | 7,551 B |
| Lines | 148 (`wc -l` = 148; final newline present; no CR) |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git blob at `HEAD` | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 07:52:13.275746618Z` |
| Own stamp | `2026-12-17T07:52:13Z` (`c2 :7`), matching the mtime to the second |
| Copies on disk | exactly one (`find` returns the worktree path only) |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L71–L110 (middle of the 72-test run) |
| Byte offsets in file | 4,780–6,229 inclusive |
| Block bytes | **1,450** |
| Content bytes | 1,411 |
| Characters | 1,450 (1,411 content + 39 newlines) |
| Multi-byte excess | 0 (pure ASCII) |
| Newlines inside block | 39 |
| Check | 1,411 + 0 + 39 = 1,450 ✅ |
| File bytes | 7,551, of which this window is 1,450 |

## 4. Per-line account (40 rows)

| Line | Chars | Bytes | Byte offsets | Shape |
|---:|---:|---:|---|---|
| L71 | 39 | 39 | 4,780–4,818 | test line |
| L72 | 28 | 28 | 4,820–4,847 | test line |
| L73 | 28 | 28 | 4,849–4,876 | test line |
| L74 | 30 | 30 | 4,878–4,907 | test line |
| L75 | 29 | 29 | 4,909–4,937 | test line |
| L76 | 29 | 29 | 4,939–4,967 | test line |
| L77 | 29 | 29 | 4,969–4,997 | test line |
| L78 | 29 | 29 | 4,999–5,027 | test line |
| L79 | 29 | 29 | 5,029–5,057 | test line |
| L80 | 29 | 29 | 5,059–5,087 | test line |
| L81 | 26 | 26 | 5,089–5,114 | test line |
| L82 | 31 | 31 | 5,116–5,146 | test line |
| L83 | 35 | 35 | 5,148–5,182 | test line |
| L84 | 33 | 33 | 5,184–5,216 | test line |
| L85 | 35 | 35 | 5,218–5,252 | test line |
| L86 | 36 | 36 | 5,254–5,289 | test line |
| L87 | 34 | 34 | 5,291–5,324 | test line |
| L88 | 31 | 31 | 5,326–5,356 | test line |
| L89 | 37 | 37 | 5,358–5,394 | test line |
| L90 | 30 | 30 | 5,396–5,425 | test line |
| L91 | 28 | 28 | 5,427–5,454 | test line |
| L92 | 32 | 32 | 5,456–5,487 | test line |
| L93 | 28 | 28 | 5,489–5,516 | test line |
| L94 | 31 | 31 | 5,518–5,548 | test line |
| L95 | 46 | 46 | 5,550–5,595 | test line |
| L96 | 36 | 36 | 5,597–5,632 | test line |
| L97 | 45 | 45 | 5,634–5,678 | test line |
| L98 | 42 | 42 | 5,680–5,721 | test line |
| L99 | 48 | 48 | 5,723–5,770 | test line |
| L100 | 43 | 43 | 5,772–5,814 | test line |
| L101 | 33 | 33 | 5,816–5,848 | test line |
| L102 | 50 | 50 | 5,850–5,899 | test line |
| L103 | 44 | 44 | 5,901–5,944 | test line |
| L104 | 39 | 39 | 5,946–5,984 | test line |
| L105 | 41 | 41 | 5,986–6,026 | test line |
| L106 | 59 | 59 | 6,028–6,086 | test line |
| L107 | 40 | 40 | 6,088–6,127 | test line |
| L108 | 41 | 41 | 6,129–6,169 | test line |
| L109 | 30 | 30 | 6,171–6,200 | test line |
| L110 | 28 | 28 | 6,202–6,229 | test line |

Offsets tile the block exactly; no line is empty and no two lines share a start offset.

## 5. Verbatim block (L71–L110, no prefixes)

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

## 6. Content walkthrough

Every line in the window has the same pytest/libtest shape, `test <name> ... ok`, so the walkthrough
groups them by the suite prefix rather than repeating 40 sentences:

- **L71–L73** — `header_structure_is_correct`, `s1_header_C1_B00`, `s1_header_C1_BFF`, closing
  the s1 header cases started at L69–L70.
- **L74–L75** — `s1_header_C0_EMPTY`, `s1_header_C2_B223`.
- **L76–L81** — the C2 block sizes `B222`, `B224`, `B255`, `B446`, `B669` and
  `s1_header_C1_A`.
- **L82–L86** — `s1_header_C3_RAND64` and the four C4 cases `TWO_BLOCKS`, `ZERO_RUN`,
  `ALLBYTE_X8`, `ALTERNATING`.
- **L87–L94** — the C5 unicode cases `COMBINING`, `EMBEDDED_NUL`, `EMOJI`, `CJK`, `MEMOIRE`,
  `RTL`, `U1F3B6`, plus `s1_header_C4_FF_RUN`.
- **L95–L96** — `s1_header_empty_bytes_match_golden` and `s1_header_C4_FOUR_BLOCKS`.
- **L97–L102** — five `s4_malformed_*` detection cases (`bad_version`, `crc_flip`,
  `length_overrun`, `bad_magic`, `truncated_header`) plus `s1_header_C3_RAND4096`.
- **L103–L107** — the `s5_mc3m_*` and `s5_slots_*` golden cases and
  `s4_rs_encoding_matches_goldens_for_zlib_outputs`.
- **L108–L110** — `s2_zlib_streams_match_goldens`, `s8_framed_C0_EMPTY`,
  `s8_framed_C1_B00`; the window stops there, mid-way through the s8 cases.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :6` (criterion 2) | `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0; local-only | ✅ the window is 40 `... ok` test lines from that run, and the file's own `exit code: 0` (L60) plus `test result: ok. 72 passed; 0 failed; …` (L142) sit outside this window, so the exit status is **not** asserted here — only that these 40 tests individually passed |
| L68 `running 72 tests` (outside) vs window | 40 of the 72 | ✅ live: the run block at L68 says 72 tests; L71–L110 carry 40 of them, all ending `... ok`. The window is a subset, not the whole list |
| `INDEX :12` (row 2) | Rust byte parity artifacts `c2-byte_parity-{ubuntu,macos}.txt` + CI logs, **PRESENT (ubuntu)**, macOS **PENDING** | ⚠️ the row names two differently named files and CI logs, **not** this final-s24 record; the row was not re-scored here (read-only). Same register/artifact-name mismatch already recorded for this file's head window |
| file state | tracked, single copy, not in the snapshot manifest | ✅ tracked and clean at `bf78e7d4`; exactly one on-disk copy; the file was written at `07:52:13.275Z`, 61 s after the `07:51:12Z` snapshot capture, so it cannot be a `manifest` entry |
| `decisions.md` | any C2 ruling | ✅ case-insensitive scans for `criterion 2` and for the word `c2` both return 0 hits (bounded keyword claim) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c2-l71-110-*.md` (75 files, excluding this `sq` report and the earlier
`sg`, `sk`, `sl` and `sp` reports for the same window, counted at 05:55Z) finds **72 exact
byte-identical reproductions** of the 1,450-byte block, **1 display-prefixed**
reproduction at 1,581 B = 1,450 B + 131 B of **absolute** `N|` labels (L71–L99 are 3 bytes each,
29 × 3 = 87, and L100–L110 are 4 bytes each, 11 × 4 = 44), and **2** files with no
whole-window fenced block.

| Record | Live check |
|---|---|
| `work-p5-c2-l71-110-db-s26.md` | ⚠️ absolute `N|` labels; 1,581 B = 1,450 + 131 |

The 2 files without a whole-window fenced block are `jd` and `kx` (both
`work-p5-c2-l71-110-<suffix>-s26.md`). All 72 exact and the single prefixed copy agree with the live
bytes.

## 9. Read-only statement

This report is `plans/work-p5-c2-l71-110-sq-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`). No cargo,
maturin, pytest or benchmark command was executed; the recorded run was quoted, not repeated. The only
side effect is a best-effort `memdio encode` attempt for session memory (reported in the task summary,
not treated as evidence).
