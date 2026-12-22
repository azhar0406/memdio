# P5-C2-L71-110-QO-S26 — L71–110 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 71–110 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window is a **40-line contiguous run of `test … ... ok` progress lines**, a
**1,450-byte** block at byte offsets **4,780–6,229**, made of **1,411 content bytes = 1,411
characters** (the window is pure ASCII) plus **39** newlines. These are **tests 3–42 of the 72**
tests in the recorded `cargo test --locked --test byte_parity` run; the file reports
`running 72 tests`, `72 passed; 0 failed; 0 ignored`, `exit code: 0` and `C2-VERDICT=PASS`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `cargo test` run was **not** re-executed.
**Capture:** **2026-12-18T03:15Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Three files share the `c2-byte` stem; only the first is the target:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B** | **148** | **`b3edf050087c…`** | **this file**: the FINAL FREEZE s24 record with header, run, output and verdict |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | 102 | `4d16dd2f…` | an earlier s24 record (also listed in the final snapshot manifest) |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B | 92 | `f9304987…` | the ubuntu run named by INDEX row 2 |
| `plans/phase5-exit-criteria.md:6` | — | — | — | criterion 2, whose proof command the file's L1 quotes |
| `phase5-results/INDEX.md:12` | — | — | — | row 2, which names the ubuntu/macos pair, not this FINAL FREEZE file |

The window is inside the first file; quoting either sibling would give different bytes. No file was
created, moved or renamed by this task.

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
| Charset | **one** non-ASCII character in the file: U+2014 on **L1** (3 bytes); the whole window is ASCII |
| Blanks | L67, L141, L143, L144 — **none inside the window** |
| Leading spaces | L62–L66 and L147–L148 only — **none inside the window** |
| Trailing spaces / tabs / CR | none / none / none |
| Longest lines | 373 B (L23), 193 B (L20), 181 B (L30); the longest window line is 59 B (L106) |
| Structure | L1–L55 evidence header; L56–L60 run metadata and exit code; L61–L140 captured `cargo test` output; L141–L144 blanks; L145–L148 verify summary |

The whole file is **7,403 content bytes = 7,401 characters + 2** (the L1 em dash) plus 148 LFs =
**7,551 B**.

## 2. L71–110, verbatim (byte-exact block)

Line numbers are 71 through 110; the block is the file's own bytes with no prefixes and no
re-wrapping. It starts at byte 4,780 and does **not** include the LF at byte 6,230 that ends L110.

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

The window contains **no blanks, no headers and no summary lines**: all 40 lines are per-test
progress lines of the form `test <name> ... ok`.

| Boundary | Line | Content |
|---|---|---|
| 2 lines before | L69 | `test s1_header_1b_matches_golden_c1_a ... ok` (test #1) |
| 1 line before | L70 | `test crc32_computed_correctly_for_test_payloads ... ok` (test #2) |
| **window start** | **L71** | **`test header_structure_is_correct ... ok` (test #3)** |
| **window end** | **L110** | **`test s8_framed_C1_B00 ... ok` (test #42)** |
| 1 line after | L111 | `test s8_framed_C1_BFF ... ok` (test #43) |
| last test | L140 | `test s8_framed_outputs_match_goldens ... ok` (test #72) |

Name prefixes inside the window:

| Prefix | Lines in window |
|---|---:|
| `header_` | 1 |
| `s1_` | 26 |
| `s4_` | 6 |
| `s5_` | 4 |
| `s2_` | 1 |
| `s8_` | 2 |
| **Total** | **40** |

All 40 names are unique, all 40 are `... ok`, and the window is a strict subset of the 72 unique test
lines on L69–L140.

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
**1,411 content bytes = 1,411 characters** plus **39** newlines. L110 ends at byte 6,229; its LF
sits at **6,230** and L111 starts at **6,231**. Every line has equal char and byte counts (pure
ASCII); no line has leading or trailing whitespace.

## 5. The window in its file

| Context | Value |
|---|---|
| Run line | L68 `running 72 tests` |
| Test lines | L69–L140, **72** lines, **72 unique** names |
| This window | L71–L110 = tests **3–42** of 72 |
| Result | L142 `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| Exit code | L60 `exit code: 0` |
| Run timestamps | L58 `UTC start: 2026-12-17T07:52:11Z`, L59 `UTC end: 2026-12-17T07:52:13Z` |
| Verdict | L146–L148 `VERIFY SUMMARY:` / `  run 1: exit code 0; output_bytes=3010` / `  C2-VERDICT=PASS` |

The window alone is 40 of the 72 passing tests; it neither contains the result line nor the verdict,
so it must not be cited as the whole run.

## 6. What reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1 names criterion 2 with `cargo test --locked --test byte_parity` | ✅ criterion 2 is **`plans/phase5-exit-criteria.md:6`**: `**Rust byte parity passes.**` with proof `(cd memdio-rs && cargo test --locked --test byte_parity)` exiting 0, Local-only |
| L4 HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` | ✅ the full 40-hex s24 SHA; `git merge-base --is-ancestor 64fae9be… HEAD` exits 0 |
| L5 host | ✅ byte-identical to `# Host: ` + live `uname -a` (including the kernel's double space before `Sep  4`) |
| L6 OS | ✅ live `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| L7 `2026-12-17T07:52:13Z` | ✅ same second as the file's birth `07:52:13.274Z` |
| L9 snapshot id, L10 manifest digest | ✅ final manifest is 523,936 B with SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`, captured `2026-12-17T07:51:12Z` |
| L13 entries 1542 / total_bytes 30602759 | 🔒 manifest-level record; the live final manifest lists 1,542 entries |
| L68 / L142 / L60 | 🔒 record-level run: 72 progress lines and 72 unique names match the `running 72 tests` and `72 passed` lines; exit 0 |
| Window content | ✅ 40/40 lines byte-identical to live L71–L110; all end `... ok`; no `FAILED`, no `ignored` |
| Tracking | ✅ tracked at HEAD blob `bf78e7d4…`, clean |

## 7. Byte-exactness traps

- **This is 40 of 148 lines.** The header, run metadata, the other 32 test lines and the verdict are
  outside the window; a quote that claims “the file” or “the run” would be wrong.
- **The block is 1,450 B; the span is 1,450 B; the file is 7,551 B.** The block excludes only the LF
  at byte 6,230; there is no other difference.
- **Pure ASCII inside the window**, so bytes = chars on every line. The file's only non-ASCII byte is
  the L1 em dash, outside this window.
- **Every line is exactly `test <name> ... ok`.** The three dots, one space before `...`, one space
  before `ok`, and the `ok` suffix are payload; a tab or a stripped suffix changes the line.
- **Test names are case-sensitive:** `C1_B00`, `C4_FF_RUN`, `C5_U1F3B6`, `C2_BFF`, `C5_CJK`,
  `C5_RTL`, `C5_MEMOIRE` must keep their exact case and underscores.
- **Order is execution order, not alphabetical.** Sorting these 40 lines or the surrounding 32 would
  produce a valid-looking but non-verbatim transcript.
- **No blank line inside the window.** The next blank is L141, after all 72 tests; inserting a
  separator between tests changes the line count.
- **The window starts mid-run (test #3) and ends mid-run (test #42)** — L69/L70 precede it and
  L111/L112 follow it, so neither boundary can be inferred without the line numbers.

## 8. Consistency with other records

A scan of every fenced block in `plans/work-p5-c2*.md` against joined L71–L110 finds **42 prior
reproductions** for this window: **41 exact** and **1 display-prefixed** (`N|`
labels that strip back to the same 1,450 bytes; 1,581 B with the labels).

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
| `work-p5-c2-l71-110-fh-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-ge-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-gf-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-gz-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-hk-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-hs-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-in-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-ir-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-is-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-ix-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-iz-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-jb-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-jg-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-jl-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-js-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-jw-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-jx-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-kc-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-ke-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-kv-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-lm-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-lu-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-lx-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-mb-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-me-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-pd-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-pz-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-qf-s26.md` | L71–110 block | ✅ 1,450 B |
| `work-p5-c2-l71-110-db-s26.md` | L71–110 block | ⚠️ display-prefixed `N|`: 1,581 B = 1,450 + 131 label overhead; strips to 1,450 B |
| `work-p5-c2-l71-110-jd-s26.md` | L71–110 block | ⚠️ table-only presentation, no fenced byte block; all 40 rows match |
| `work-p5-c2-l71-110-kx-s26.md` | L71–110 block | ⚠️ table-only presentation, no fenced byte block; all 40 rows match |
| `plans/phase5-exit-criteria.md:6` | criterion 2 | ✅ same command as L1, with the `(cd memdio-rs && …)` form |
| `phase5-results/INDEX.md:12` (row 2) | `c2-byte_parity-{ubuntu,macos}.txt` (2) + CI logs; **PRESENT (ubuntu)**, macOS **PENDING** | ⚠️ partial/stale naming: the row does not cite this `-final-s24.txt`, and it still lists macOS as pending. INDEX-owner record, not edited here |
| Sibling `c2-byte-parity-s24.txt` (4,249 B / 102 L) and `c2-byte_parity-ubuntu.txt` (4,538 B / 92 L) | different documents | ✅ distinct sizes, lines and digests from the target |
| Snapshot manifests | final captured `07:51:12Z`, 61 s **before** the file's `07:52:13.274Z` birth | ✅ the target is absent from both manifest file lists and both `tree/` copies; the final manifest instead lists `c2-byte-parity-s24.txt` (`4d16dd2f…`) and `c2-byte_parity-ubuntu.txt` (`f9304987…`) |

No checked record gives a different text for L71–L110; forty-one prior reports reproduce the same
1,450 bytes exactly, and one strips to them.

## 9. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `sed -n`, `grep -n`,
  `grep -c`, `uname -a`, `git status --porcelain`, `git rev-parse`, `git cat-file`,
  `git merge-base --is-ancestor`, `git log`, plus a `.venv/bin/python` pass that split the file on
  `\n` (148 parts), computed per-line chars/bytes/offsets/leading/trailing spaces, the non-ASCII and
  blank censuses, the window arithmetic, the test-name census and uniqueness check, the criterion-2
  comparison, the manifest digest and entry count, and the extraction/re-comparison of every fenced
  block in `plans/work-p5-c2*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live
  L71–L110 (1,450 bytes); it was not retyped.
- No `cargo test`, `pytest`, build, benchmark or gate command was executed; nothing was executed on
  the host quoted inside L5.

Only `plans/work-p5-c2-l71-110-qo-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l71-110-qo-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T03:15Z; sizes, hashes, offsets and Git states are capture-time.*