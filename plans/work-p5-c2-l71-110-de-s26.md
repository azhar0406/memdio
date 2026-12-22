# P5-C2-L71-110-DE-S26 — L71–110 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 71–110 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window is **40 lines**, a **1,450-byte** block at byte offsets **4,780–6,229**: the
middle stretch of the captured `cargo test --locked --test byte_parity` output, namely **40** of the
**72** per-test `… ok` lines — `header_structure_is_correct` at L71 through `s8_framed_C1_B00` at
L110, spanning 26 `s1_header_*` tests, 5 `s4_malformed_*` tests, 4 `s5_*` tests, 1 `s4_rs_encoding`
test, 1 `s2_zlib_*` test, 2 `s8_framed_*` tests and `header_structure_is_correct`. The window is
**pure ASCII** and contains no blank line, so its **1,411 content bytes = 1,411 characters** plus
**39** newlines = **1,450 B**, exactly equal to the span. It starts one line after the run header's
first test and ends one line before `s8_framed_C1_BFF` at L111.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, review, decision,
evidence, index or fixture file was edited; no Git-mutating command; **no test, no build, no
benchmark**; no network call. The recorded `cargo test` run was **not** re-executed.
**Capture:** **2026-12-17T20:52Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The target resolves to exactly one live path: **`phase5-results/c2-byte-parity-final-s24.txt`**. Two
siblings carry similar names and neither may be substituted:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B** | **148** | **`b3edf050087c…d757`** | **this file**: the 07:52:13Z final-freeze byte-parity record |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | 102 | `4d16dd2f…` | an earlier s24 record; its copy is in the final snapshot tree |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B | 92 | `f93049874d5d…` | the Ubuntu-host record, present in both manifests |

Snapshot binding is **absent by construction**: the target was born `2026-12-17T07:52:13.274Z`, i.e.
**61.3 s after** the final snapshot capture closed (`07:51:12Z`), so it appears in **neither** manifest
(`source-snapshot-s24`, 691 entries, `04:34:00Z`; `source-snapshot-final-s24`, 1,542 entries,
`07:51:12Z`) and has **no `tree/` copy**. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** (`wc -c` = `stat` size) |
| Lines | **148** (`wc -l` = 148; 148 LF; **L148 is terminated**, final byte `0x0a`) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** |
| MD5 | `0be6a5df7689bc07d6116e3540d03977` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `bf78e7d409387e350768268e9ac3d8dbc4a811c3`; only commit `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-17 07:52:13.274196044Z` / `2026-12-17 07:52:13.275746618Z` / `644` |
| Charset | the file is almost ASCII: **one** non-ASCII code point in the whole file, U+2014 `—` on **L1** (outside this window); the window L71–L110 is **pure ASCII** |
| Blanks / tabs / CR / trailing spaces | the file's only blanks are **L67, L141, L143, L144** (all outside this window); window has 0 blanks, 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest in window | **59 B (L106)**; next **50 B (L102)** and **48 B (L99)** |
| Leading spaces | **0** on every window line; each begins with `test ` |
| Structure | header L1–L52; run block L53–L60; output L61–L144; rule L145; summary L146–L148 (the window is inside the output) |

Arithmetic that must close: **7,403 content bytes = 7,401 characters + 2** for the file (the single
3-byte U+2014 on L1) and **7,403 + 148 newlines = 7,551 B**. For this window: **1,411 content bytes =
1,411 characters** (pure ASCII) and **1,411 + 39 newlines = 1,450 B** = the span **4,780–6,229**.
## 2. L71–110, verbatim (byte-exact block)

Line numbers are **71 through 110** (the fence below shows the text only, with no line-number
prefixes and no re-wrapping). The block is the file's own bytes; it starts at byte 4,780, does
**not** include the LF at 4,779 that ends L70, and does **not** include the LF at byte 6,230 that
ends L110.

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

Every line in the window is one cargo-test progress line of the form `test <name> ... ok`; there is
no other content, and the window is entirely inside the captured stdout block that starts at L61.

- **L71** `test header_structure_is_correct ... ok` (39 B) — the third test line of the run and the
  first line of the window.
- **L72–L96** **25** `test s1_header_* ... ok` lines — the s1 header vector family (C0 empty, C1
  B00/BFF/A, C2 byte patterns, C3 RAND64, C4 runs and block counts, C5 combining/embedded-NUL/emoji/
  CJK/MEMOIRE/RTL/U1F3B6, and `s1_header_empty_bytes_match_golden`).
- **L97–L100** **4** `test s4_malformed_* ... ok` lines — bad version, CRC flip, length overrun,
  bad magic.
- **L101** `test s1_header_C3_RAND4096 ... ok` (33 B) — an s1 header case listed after the s4 block.
- **L102** `test s4_malformed_truncated_header_detected ... ok` (50 B) — the fifth s4 malformed case.
- **L103–L105** **3** `test s5_* ... ok` lines — mc3m framed C0, mc3m slots, empty slots.
- **L106** `test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok` (**59 B**, longest in the
  window).
- **L107** `test s5_mc3m_framed_match_goldens ... ok` (40 B).
- **L108** `test s2_zlib_streams_match_goldens ... ok` (41 B).
- **L109–L110** **2** `test s8_framed_* ... ok` lines — C0 empty and C1 B00; the `s8_framed` family
  continues at L111 (`s8_framed_C1_BFF`), the first line after the window.

Counts: **40 lines** = 1 `header_structure_is_correct` + **26** `s1_header_*` (25 in L72–L96 plus
L101) + **5** `s4_malformed_*` (4 in L97–L100 plus L102) + **4** `s5_*` (3 in L103–L105 plus L107) +
1 `s4_rs_encoding_*` + 1 `s2_zlib_*` + **2** `s8_framed_*` = 1 + 26 + 5 + 4 + 1 + 1 + 2 = **40**.
**0** blank lines, **0** lines with leading or trailing spaces, 0 tabs, 0 CR.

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

Span **bytes 4,780–6,229 = 1,450 bytes**; the fenced block is the same **1,450 bytes**, made
of **1,411 content bytes = 1,411 characters** plus **39** newlines. L110 ends at byte 6,229,
its LF sits at **6,230**, and L111 starts at **6,231**. The window is pure ASCII, so bytes and
characters coincide on every line; every line has **0** leading and **0** trailing spaces.
## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L71–L110 are 40 lines, each of the form `test <name> ... ok` | ✅ a regex `^test .+ \.\.\. ok$` matches all **40** lines; the window contains no other line |
| Each test name is a real test in the Rust test source | ✅ all **40** names occur in `memdio-rs/tests/byte_parity.rs`; the names are unique within the window (40 distinct strings) |
| The names belong to the s1/s2/s4/s5/s8 families | ✅ 26 `s1_header_*`, 5 `s4_malformed_*`, 4 `s5_*`, 1 `s4_rs_encoding_*`, 1 `s2_zlib_*`, 2 `s8_framed_*`, 1 `header_structure_is_correct` |
| The run lists **72** tests in total | ✅ the file has exactly **72** lines matching the same `test … ok` pattern, from L69 (`s1_header_1b_matches_golden_c1_a`) to L140 (`s8_framed_outputs_match_goldens`); the window is tests 3–42 of that list |
| L68 (just before the window) says `running 72 tests` | ✅ L68 is exactly `running 72 tests`; L69 and L70 are the two test lines before the window |
| The run's result (after the window) is `72 passed` | ✅ L142 reads `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| The window starts and ends mid-list | ✅ L70 is `crc32_computed_correctly_for_test_payloads ... ok` (before) and L111 is `s8_framed_C1_BFF ... ok` (after); neither is part of the window |
| No blank or non-ASCII line in the window | ✅ the file's blanks are L67, L141, L143, L144 and its only non-ASCII character is on L1; the window has 0 blanks and 0 non-ASCII bytes |
| L106 is the longest window line at 59 B | ✅ length census gives 59 B for L106, 50 B for L102, 48 B for L99 |
| The run header states the command and exit 0 | ✅ outside the window: L55 `command: cargo test --locked --test byte_parity`, L60 `exit code: 0` |
| Criterion 2 fit (`plans/phase5-exit-criteria.md:6`) | 📄 the criterion requires `(cd memdio-rs && cargo test --locked --test byte_parity)` to exit 0, Local-only; this file records that command (L55), exit 0 (L60), `72 passed` (L142) and `C2-VERDICT=PASS` (L148) |
| `phase5-results/INDEX.md:12` (row 2) | ⚠️ the row cites `c2-byte_parity-{ubuntu,macos}.txt` and marks macOS **PENDING**; it does not cite this `-final-s24` file, and its old “clippy/machete/deny BLOCKED” neighbours belong to other rows |
| File tracking and snapshots | ✅ tracked and clean, blob `bf78e7d4…`; absent from both manifests because it was born 61.3 s after the final capture |
## 6. Byte-exactness traps

- **This is a slice of the test list, not the list.** The window is 40 of the run's **72** test
  lines; it begins after `running 72 tests` (L68) and the first two tests (L69–L70), and ends one
  line before `s8_framed_C1_BFF` (L111). Quoting it as “the test output” drops 32 test lines plus the
  run header and the result line.
- **Span equals block here, and that is not a contradiction.** The window excludes the LF before L71
  (byte 4,779) and the LF after L110 (byte 6,230), so **span 4,780–6,229 = 1,450 B = block size**.
  Adding either newline makes 1,451 B and is wrong for this window; the file itself is 7,551 B.
- **Pure ASCII, unlike the file's L1.** The single U+2014 in the file sits on the title line, outside
  this window; a non-ASCII dash smuggled into the window would break the 1,411 = 1,411 equality.
- **The ` ... ok` suffix is exact.** Each line has a space, three ASCII periods, a space and `ok`;
  a Unicode ellipsis or `..` changes the bytes on all 40 lines.
- **Test names encode bytes as ASCII tokens.** `C0`, `C1_B00`, `C1_BFF`, `C2_B255`, `C2_B446`,
  `C4_ALLBYTE_X8`, `C5_EMBEDDED_NUL`, `C5_U1F3B6` and the like are names, not byte escapes; they must
  not be “normalized” or decoded.
- **The ordering is the run's, not a sorted list.** L101 `s1_header_C3_RAND4096` appears after four
  `s4_malformed_*` lines, and two `s8_framed_*` lines end the window; reordering to group families
  would change the quoted sequence.
- **No blank line inside the window.** The file's blanks are L67, L141, L143 and L144; inserting a
  separator adds bytes and changes the 40-line count.
- **L106 is a single 59-B line** and the longest here; L102 (50 B) and L99 (48 B) follow. They must not
  be re-wrapped.
- **The window boundary matters.** L111 starts at byte 6,231; a quote that includes L111 is the
  41-line L71–L111 window and is 1,450 + 1 + 28 = 1,479 B, not this one.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c2*.md` against all contiguous windows of this file finds the
prior windows below. No earlier report quotes a different size, digest or span for L71–L110.

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l71-110-cm-s26.md` (53 L) | L71–110 block | ✅ 1,450 B, byte-identical to live L71–L110 |
| `work-p5-c2-l71-110-cw-s26.md` (70 L) | L71–110 block | ✅ 1,450 B, byte-identical |
| `work-p5-c2-l71-110-cz-s26.md` (165 L) | L71–110 block | ✅ 1,450 B, byte-identical |
| `work-p5-c2-l71-110-db-s26.md` (130 L) | L71–110 block | ⚠️ display-prefixed (`NNN\|`): 1,581 B as shown = 1,450 + 131 (29 three-digit line labels `71`–`99` at 3 B each plus 11 labels `100`–`110` at 4 B each); stripping them reproduces live L71–L110 |
| `work-p5-c2-l61-100-bd/bi/bu/by/cc/ce/ci-s26.md` | L61–100 blocks | ✅ each 1,474 B, byte-identical; overlaps this window at L71–L100 |
| `work-p5-c2-l101-129-bf/bn/bv/by/cd-s26.md` | L101–129 blocks | ✅ each 1,049 B, byte-identical; overlaps at L101–L110 |
| `work-p5-c2-l101-148-bq/ci-s26.md` | L101–148 blocks | ✅ each 1,734 B, byte-identical; overlaps at L101–L110 |
| `work-p5-c2-l111-148-cw/db-s26.md` | L111–148 blocks | ✅ each 1,319 B, byte-identical; L111 is the first line after this window |
| `work-p5-c2-l36-70-cm/cw/cz/db-s26.md` | L36–70 blocks | ✅ each 1,838 B, byte-identical; L70 is the line before this window |
| `phase5-results/INDEX.md:12` (row 2) | `c2-byte_parity-{ubuntu,macos}.txt` + CI logs; PRESENT (ubuntu), macOS **PENDING** | ⚠️ the row cites the per-host names, not this `-final-s24` file; the macOS pendency is an unrelated open item |
| `plans/phase5-exit-criteria.md:6` | criterion 2: `cargo test --locked --test byte_parity` exits 0; Local-only | ✅ same file records command (L55), exit 0 (L60), `72 passed` (L142) and `C2-VERDICT=PASS` (L148) |
| Snapshot manifests and trees | target absent; `-s24` (4,249 B) and `_parity-ubuntu` (4,538 B) present | ✅ expected: the target was born 61.3 s after the `07:51:12Z` capture |

No checked record gives a different size, digest or span for L71–L110. The only defects are
presentation defects in other records (one display prefix) and a stale INDEX row, never in the quoted
bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `grep -c`,
  `grep -n`, `sed -n`, `head`, `tail`, `uname`, `date -u`, `.venv/bin/python --version`,
  `git status --porcelain`, `git rev-parse`, `git cat-file -t`, `git merge-base --is-ancestor`,
  `git log`, plus a `.venv/bin/python` pass that split the file (`split(b"\n")` → 149 parts, last
  empty), computed per-line chars/bytes/offsets/leading/trailing spaces, the blank/tab/CR/non-ASCII
  censuses, the block/span arithmetic, the 72-line test census and the 40-name uniqueness/source
  check, and extraction/re-comparison of every fenced block in `plans/*c2*.md` against all contiguous
  windows.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live
  L71–L110 (40 lines, 1,450 bytes); it was not retyped.
- No `cargo test`, build, benchmark or gate command was executed; nothing was executed on the host
  quoted inside the file's L5.

Only `plans/work-p5-c2-l71-110-de-s26.md` was written. No source, plan, review, decision, evidence,
index or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l71-110-de-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:52Z; sizes, hashes, offsets and Git states are capture-time.*