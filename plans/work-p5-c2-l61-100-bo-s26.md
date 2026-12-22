# P5-C2-L61-100-BO-S26 — verbatim L61–L100 of c2-byte-parity-final-s24.txt

**Task:** Quote lines 61–100 of `phase5-results/c2-byte-parity-final-s24.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C2 `cargo test` was
**not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| **Lines (`wc -l`)** | **148** |
| **Bytes (`wc -c`)** | **7,551 B** |
| **SHA-256** | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| SHA-256 (16-prefix) | `b3edf050087cbc7a` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 148 `\n` bytes = 148 physical lines) |
| Non-ASCII | **none** in L61–L100 (pure ASCII window); the **whole file** has one non-ASCII character, U+2014 EM DASH (`—`) on L1 |

The file is 148 lines; **L61–L100** is a **40-line** interior window (starts L61, ends L100 — neither
the file start nor end). This window is the **`cargo test` stdout/stderr** for the C2 byte-parity
test binary `byte_parity.rs`: the **compile** lines (pyo3-ffi, pyo3, memdio-rs) → `running 72 tests`
→ the **first 32 of the 72** individual `test … … ok` result lines (L69–L100). It sits inside the
"stdout+stderr (verbatim, merged; complete)" capture that begins at L61 and whose `test result:
ok. 72 passed` summary lies later in the file (recorded at L142 by the earlier C2 task).

## 2. Lines 61–100 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L61** | `stdout+stderr (verbatim, merged; complete):` |
| **L62** | `   Compiling pyo3-ffi v0.29.3` |
| **L63** | `   Compiling pyo3 v0.29.3` |
| **L64** | `   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)` |
| **L65** | `    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s` |
| **L66** | `     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)` |
| **L67** | *(empty line)* |
| **L68** | `running 72 tests` |
| **L69** | `test s1_header_1b_matches_golden_c1_a ... ok` |
| **L70** | `test crc32_computed_correctly_for_test_payloads ... ok` |
| **L71** | `test header_structure_is_correct ... ok` |
| **L72** | `test s1_header_C1_B00 ... ok` |
| **L73** | `test s1_header_C1_BFF ... ok` |
| **L74** | `test s1_header_C0_EMPTY ... ok` |
| **L75** | `test s1_header_C2_B223 ... ok` |
| **L76** | `test s1_header_C2_B222 ... ok` |
| **L77** | `test s1_header_C2_B224 ... ok` |
| **L78** | `test s1_header_C2_B255 ... ok` |
| **L79** | `test s1_header_C2_B446 ... ok` |
| **L80** | `test s1_header_C2_B669 ... ok` |
| **L81** | `test s1_header_C1_A ... ok` |
| **L82** | `test s1_header_C3_RAND64 ... ok` |
| **L83** | `test s1_header_C4_TWO_BLOCKS ... ok` |
| **L84** | `test s1_header_C4_ZERO_RUN ... ok` |
| **L85** | `test s1_header_C4_ALLBYTE_X8 ... ok` |
| **L86** | `test s1_header_C4_ALTERNATING ... ok` |
| **L87** | `test s1_header_C5_COMBINING ... ok` |
| **L88** | `test s1_header_C4_FF_RUN ... ok` |
| **L89** | `test s1_header_C5_EMBEDDED_NUL ... ok` |
| **L90** | `test s1_header_C5_EMOJI ... ok` |
| **L91** | `test s1_header_C5_CJK ... ok` |
| **L92** | `test s1_header_C5_MEMOIRE ... ok` |
| **L93** | `test s1_header_C5_RTL ... ok` |
| **L94** | `test s1_header_C5_U1F3B6 ... ok` |
| **L95** | `test s1_header_empty_bytes_match_golden ... ok` |
| **L96** | `test s1_header_C4_FOUR_BLOCKS ... ok` |
| **L97** | `test s4_malformed_bad_version_detected ... ok` |
| **L98** | `test s4_malformed_crc_flip_detected ... ok` |
| **L99** | `test s4_malformed_length_overrun_detected ... ok` |
| **L100** | `test s4_malformed_bad_magic_detected ... ok` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture); L67 is the
only empty line in this window.

## 3. Reading of the window

- **L61** — the **capture label**: `stdout+stderr (verbatim, merged; complete):` — the raw merged
  output of the C2 `cargo test` command (criterion 2: the byte-parity Rust test binary) follows.
- **L62–L64** — the **cargo compile** lines (the test build): `pyo3-ffi v0.29.3`, `pyo3 v0.29.3`,
  and `memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)`.
- **L65** — the **cargo build-finished** line: `Finished `test` profile [unoptimized + debuginfo]
  target(s) in 1.55s` (note the backtick-wrapped `test` profile token).
- **L66** — the **test-binary run** line: `Running tests/byte_parity.rs
  (target/debug/deps/byte_parity-b0eef8420fb18c3e)` (the `-b0eef8420fb18c3e` is the target hash).
- **L67** — blank line (compile/run header → test list separator).
- **L68** — `running 72 tests` — the count of the C2 byte-parity test suite.
- **L69–L100** — the **first 32 of the 72** individual test-result lines, each of the form
  `test <name> ... ok`. The names visible in this window group into the C2 byte-parity test families:
  - `s1_header_1b_matches_golden_c1_a`, `crc32_computed_correctly_for_test_payloads`,
    `header_structure_is_correct` (L69–L71) — the 1-byte header / CRC32 / structure checks.
  - `s1_header_C0_EMPTY`, `C1_*`, `C2_*`, `C3_RAND64`, `C4_*`, `C5_*` (L74–L96) — the
    **S1 header** golden tests across the content classes (empty, C1, C2, C3, C4, C5), including
    the multibyte / edge cases `EMOJI`, `CJK`, `MEMOIRE`, `RTL`, `U1F3B6`, `EMBEDDED_NUL`,
    `ALLBYTE_X8`, `ALTERNATING`, `FF_RUN`, `ZERO_RUN`, `TWO_BLOCKS`, `FOUR_BLOCKS`.
  - `s4_malformed_bad_version_detected`, `s4_malformed_crc_flip_detected`,
    `s4_malformed_length_overrun_detected`, `s4_malformed_bad_magic_detected` (L97–L100) — the
    **S4 malformed-input** detection tests (bad version, CRC flip, length overrun, bad magic).
  All 32 lines in this window end `... ok` (no failure, no `panicked`, no `FAILED`).

## 4. Cross-check

- Identity (148 L / 7,551 B / sha `b3edf050…`) matches the earlier C2 task this session
  (`work-p5-c2-tail-exact-au-s26.md`, which recorded the same identity and quoted L140–L148 — the
  tail, including `test result: ok. 72 passed; 0 failed … in 0.04s` at L142 and the C2-VERDICT=PASS
  at L148) — **live re-measure confirms 0 drift**. This window (L61–L100) is the **head** of that
  same `running 72 tests` list; the remaining 40 of the 72 `… ok` lines (L101–L140) and the
  `test result: ok. 72 passed` summary (L142) lie just beyond this window, recorded by the earlier
  task.
- The **`running 72 tests`** (L68) count is consistent with the **`test result: ok. 72 passed`** at
  L142 (all 72 enumerated individually at L69–L140, all `ok`). The 32 lines shown here (L69–L100)
  are the first 32 of that 72-line enumeration.
- The **C2 criterion** (byte-parity: the Rust `byte_parity.rs` test binary passes — the codec/header/
  CRC / malformed detection families) is established by this output: compile + run + 72 `… ok` lines.

## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 lines / 7,551 B**, SHA-256
**`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**, tracked, clean,
newline-terminated. **The whole file** has exactly one non-ASCII character (U+2014 EM DASH on L1); **L61–L100** are pure ASCII and are quoted byte-exact
above: the capture label (L61, `stdout+stderr (verbatim, merged; complete):`), the cargo compile
lines (L62–L64: pyo3-ffi / pyo3 v0.29.3, memdio-rs v0.1.0), the build-finished line (L65,
`Finished `test` profile … in 1.55s`), the test-binary run line (L66,
`Running tests/byte_parity.rs …`), the blank (L67), **`running 72 tests`** (L68), and the **first
32 of the 72** individual `test … … ok` result lines (L69–L100) covering the S1-header golden
families (C0–C5) and the first four S4 malformed-detection tests. **0 discrepancies; no file was
modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C2 `cargo test` was not re-executed.*