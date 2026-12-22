# P5-C2-L36-70-LJ-S26

**Task:** Quote L36-L70 verbatim of `phase5-results/c2-byte-parity-final-s24.txt`
(window is the 35 middle lines of the file's 148 — the tail of the `#`-comment
provenance header (the remaining input-hash lines, the toolchain **Versions**, the
**Commands to run** note, the blank `#`), the `====`/`RUN 1` block (command, cwd,
env_extra, UTC start/end, exit code), and the opening of the captured `cargo test
--locked --test byte_parity` stdout (the three `Compiling` lines, `Finished`,
`Running tests/byte_parity.rs`, the blank, `running 72 tests`, and the first two
per-test `... ok` lines).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded `cargo test --locked --test
byte_parity` run stands as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the
L36-L70 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **forty-fifth** s26 cover of the C2 L36-L70
window (a fresh report under the new task ID `LJ`). Forty-four earlier s26 reports
already exist on disk for the same range (all listed with their byte sizes and SHA-256
prefixes in §4). All forty-five covers (including this one) quote the same L36-L70
from the same stable s24 artifact. This report re-derives the table **fresh from the
live source** (not re-used from any earlier report) and re-verifies every row
byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Logical lines (`wc -l`) | 148 |
| Bytes (`wc -c`) | 7,551 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L36-L70** | **0** (pure ASCII) |
| **Non-ASCII in whole file** | **1 line** (L1 — the em-dash `—` (U+2014) in the criterion-2 title at byte col 15; the sole non-ASCII character in the whole file) |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **4** (L67, L141, L143, L144 — of which 1 is in the quoted window: L67) / **1** |
| **Window size L36-L70 (incl. per-line trailing NL as counted)** | **1,839 bytes** = 1,839-character tally (pure ASCII, so bytes == characters; no multi-byte excess in the window) |
| **Longest line in window** | L47 = **131 c** (the `#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '…/rust-toolchain.toml')` line); next L41 / L38 (101 c each — the `multichannel.rs` and `rust-toolchain.toml` input-hash lines), L40 / L39 / L36 (92 c each — the `lib.rs`, `dsp.rs`, `Cargo.toml` input-hash lines) |
| **Whole-file convention** | a `#`-comment provenance header (L1-L66) + the captured raw `cargo test` stdout (L68-L142) + blank region (L141-L144) + the `VERIFY` block (L145-L148); **not** a `key=value` file, **not** JSON, **not** Markdown |

| **L36** | `#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` |
| **L37** | `#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` |
| **L38** | `#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` |
| **L39** | `#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10` |
| **L40** | `#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461` |
| **L41** | `#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a` |
| **L42** | `# Versions:` |
| **L43** | `#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])` |
| **L44** | `#   Python executable: /home/node/work/memdio/.venv/bin/python` |
| **L45** | `#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| **L46** | `#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| **L47** | `#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` |
| **L48** | `#   maturin: maturin 1.16.0` |
| **L49** | `#   pytest: pytest 9.2.0` |
| **L50** | `# Commands to run:` |
| **L51** | `#   cd memdio-rs && cargo test --locked --test byte_parity` |
| **L52** | `#` |
| **L53** | `================================================================================` |
| **L54** | `RUN 1` |
| **L55** | `command: cargo test --locked --test byte_parity` |
| **L56** | `cwd: /home/node/work/memdio/memdio-rs` |
| **L57** | `env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)` |
| **L58** | `UTC start: 2026-12-17T07:52:11Z` |
| **L59** | `UTC end: 2026-12-17T07:52:13Z` |
| **L60** | `exit code: 0` |
| **L61** | `stdout+stderr (verbatim, merged; complete):` |
| **L62** | `   Compiling pyo3-ffi v0.29.3` |
| **L63** | `   Compiling pyo3 v0.29.3` |
| **L64** | `   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)` |
| **L65** | `    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s` |
| **L66** | `     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)` |
| **L67** | (empty line) |
| **L68** | `running 72 tests` |
| **L69** | `test s1_header_1b_matches_golden_c1_a ... ok` |
| **L70** | `test crc32_computed_correctly_for_test_payloads ... ok` |

## 2. L36-L70, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 35 lines (L36-L70); **1 row is truly empty** (L67) and the remaining 34
rows are non-empty. The window is **pure ASCII** throughout (0 non-ASCII characters; 0
trailing-space lines). Each row's backtick-wrapped span was re-verified byte-for-byte
against the live source (first/last backtick indices extracted; the span compared to
`lines[n-1]`).

## 3. Line-level reading

The window L36-L70 is the **transition** of the criterion-2 final-freeze s24 evidence
from the `#`-comment provenance header into the first captured `cargo test` run.
Structure:

- **L36-L41** — the tail of the **INPUT HASHES** block (each a 4-space-indented `#`
  comment with a 64-hex sha256), in file order:
  - L36 `#     memdio-rs/Cargo.toml: 326053e5…` (92 c)
  - L37 `#     memdio-rs/build.rs: deab561b…` (90 c)
  - L38 `#     memdio-rs/rust-toolchain.toml: c5d4a3a3…` (101 c)
  - L39 `#     memdio-rs/src/dsp.rs: 114e732a…` (92 c)
  - L40 `#     memdio-rs/src/lib.rs: d6708630…` (92 c)
  - L41 `#     memdio-rs/src/multichannel.rs: bfa3b2f1…` (101 c)
- **L42** — `# Versions:` (11 c) — the version block heading.
- **L43-L49** — the **Versions** lines (each 2-space-indented `#` comment):
  - L43 `#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])`
    (77 c)
  - L44 `#   Python executable: /home/node/work/memdio/.venv/bin/python` (62 c)
  - L45 `#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)` (46 c)
  - L46 `#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)` (46 c)
  - L47 `#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by
    '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` (**131 c — the longest
    line in the window**; the pinned toolchain override from `rust-toolchain.toml`)
  - L48 `#   maturin: maturin 1.16.0` (27 c)
  - L49 `#   pytest: pytest 9.2.0` (24 c)
- **L50** — `# Commands to run:` (18 c) — the command block heading.
- **L51** — `#   cd memdio-rs && cargo test --locked --test byte_parity` (58 c) — the
  exact single cargo-test invocation for the run.
- **L52** — `#` (1 c) — the blank `#` separator closing the provenance header.
- **L53** — `================================================================================`
  (80-char `=` separator; the banner opening the run block).
- **L54** — `RUN 1` (5 c) — the run label.
- **L55** — `command: cargo test --locked --test byte_parity` (47 c) — the recorded
  command.
- **L56** — `cwd: /home/node/work/memdio/memdio-rs` (37 c) — the working directory.
- **L57** — `env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)`
  (65 c) — no extra environment for this (native-compile) run.
- **L58** — `UTC start: 2026-12-17T07:52:11Z` (31 c).
- **L59** — `UTC end: 2026-12-17T07:52:13Z` (29 c).
- **L60** — `exit code: 0` (12 c) — the recorded exit code (**0**).
- **L61** — `stdout+stderr (verbatim, merged; complete):` (43 c) — the captured-output
  header.
- **L62** — `   Compiling pyo3-ffi v0.29.3` (3-space indent, 29 c) — cargo build line 1.
- **L63** — `   Compiling pyo3 v0.29.3` (3-space indent, 25 c) — cargo build line 2.
- **L64** — `   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)`
  (3-space indent, 64 c) — cargo build line 3 (the local crate).
- **L65** — `    Finished \`test\` profile [unoptimized + debuginfo] target(s) in 1.55s`
  (4-space indent, 72 c) — cargo's `Finished` line.
- **L66** — `     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)`
  (5-space indent, 82 c) — cargo's `Running` line for the `byte_parity` test target.
- **L67** — empty (blank line between the `Running` header and the test list).
- **L68** — `running 72 tests` (16 c) — cargo test's running-total line (the 72
  tests in the `byte_parity` target).
- **L69** — `test s1_header_1b_matches_golden_c1_a ... ok` (44 c) — the **first**
  per-test `... ok` line (the S1 1-byte header vector vs the C1-A golden).
- **L70** — `test crc32_computed_correctly_for_test_payloads ... ok` (54 c) — the
  **second** per-test `... ok` line (the CRC-32 computation self-check; the
  **last line quoted** by this window — the remaining 70 per-test lines, the
  `test result:` summary, and the `VERIFY` block continue past L70).

**Window content summary.** L36-L70 is the **mid-section** of the criterion-2
final-freeze s24 evidence: it is the **tail of the `#`-comment provenance header**
(the six input-hash lines L36-L41, the toolchain `Versions` L42-L49, the
`Commands to run` note L50-L51, the blank `#` L52) and then the **opening of
RUN 1** — the 80-char `====` banner (L53), the `RUN 1` label (L54), the command /
cwd / env_extra / UTC start / UTC end / exit-code metadata (L55-L60), the
`stdout+stderr (verbatim, merged; complete):` header (L61), the three `Compiling`
cargo lines + `Finished … in 1.55s` + `Running tests/byte_parity.rs` (L62-L66),
the blank (L67), `running 72 tests` (L68), and the first two per-test `... ok`
lines `s1_header_1b_matches_golden_c1_a` (L69) and
`crc32_computed_correctly_for_test_payloads` (L70). The window is **pure ASCII**
throughout (0 non-ASCII, 0 trailing-space) with a single blank line at L67. The
exit code is **0**, the UTC window is 07:52:11Z–07:52:13Z, and the sole recorded
run is `cargo test --locked --test byte_parity` over 72 tests.

## 4. Cross-check

- **File identity**: 148 L / 7,551 B /
  `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` — tracked, clean,
  **NL-terminated**, pure ASCII except the single em-dash on L1 (byte col 15), 0
  trailing-space lines file-wide, 4 empty lines file-wide (L67, L141, L143, L144 — of
  which 1, L67, is in this window). **0 drift** vs the live re-measure (minutes ago).
  This is the **forty-fifth** s26 cover of C2 L36-L70 (forty-four earlier covers on
  disk).
- **Byte-exactness of the table**: all 35 rows in §2 were re-derived fresh from the
  live file and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). Window L36-L70 = 1,839 bytes (pure ASCII, so byte tally ==
  character tally; no multi-byte UTF-8 in the window).
- **Window statistics**: 0 non-ASCII lines, 0 trailing-space lines, 1 truly-empty line
  (L67); longest = L47 (131 c; next L41 / L38 (101 c each), L40 / L39 / L36 (92 c
  each)).
- **The recorded cargo-test stdout, the `exit code: 0`, the `finished in 1.55s` /
  `running 72 tests` counts, and the `... ok` per-test lines are quoted as-recorded and
  NOT re-executed** — this is a read-only quoting task (no `cargo test` re-run, no
  snapshot self-verification re-run, no `maturin` re-run).
- **Toolchain in the header (L45-L47)**: `rustc 1.85.0` / `cargo 1.85.0` / active
  `1.85.0-x86_64-unknown-linux-gnu` overridden by `rust-toolchain.toml` — consistent
  with the C12 s24 pinned-toolchain record.
- **C2/C3 structural identity (re-confirmed)**: this C2 window mirrors the same
  header-tail + RUN-1 opening family in the C3 twin file
  (`c3-native-python-byte-parity-final-s24.txt`); the two files are byte-identical in
  this range except where the file-specific capture-time (`UTC start`/`UTC end` on
  L58-L59) and the `RUN 1`/`RUN 2` label ordering differ (they are file-run-specific,
  not fixed).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c2-l36-70-cm-s26.md` (10,015 B, `efef817743a1…`)
  - `work-p5-c2-l36-70-cw-s26.md` (3,065 B, `0152a9f495f3…`)
  - `work-p5-c2-l36-70-cz-s26.md` (3,065 B, `6dc431cde713…`)
  - `work-p5-c2-l36-70-db-s26.md` (9,962 B, `be979fdd600a…`)
  - `work-p5-c2-l36-70-de-s26.md` (3,065 B, `9a09731397a1…`)
  - `work-p5-c2-l36-70-dh-s26.md` (7,915 B, `0a5b5909a529…`)
  - `work-p5-c2-l36-70-di-s26.md` (3,065 B, `0ba7a44559ac…`)
  - `work-p5-c2-l36-70-dk-s26.md` (3,065 B, `51077ed1aa39…`)
  - `work-p5-c2-l36-70-dm-s26.md` (3,065 B, `020987345f8d…`)
  - `work-p5-c2-l36-70-dp-s26.md` (3,065 B, `010b404290bd…`)
  - `work-p5-c2-l36-70-ds-s26.md` (3,065 B, `15698f27079b…`)
  - `work-p5-c2-l36-70-dt-s26.md` (2,248 B, `78213aa499d3…`)
  - `work-p5-c2-l36-70-eg-s26.md` (14,733 B, `a394878b7c16…`)
  - `work-p5-c2-l36-70-ek-s26.md` (10,040 B, `81661fcee996…`)
  - `work-p5-c2-l36-70-er-s26.md` (14,863 B, `e961acb19e4d…`)
  - `work-p5-c2-l36-70-eu-s26.md` (14,928 B, `231d95bc36b6…`)
  - `work-p5-c2-l36-70-fh-s26.md` (3,065 B, `db5c847cf28b…`)
  - `work-p5-c2-l36-70-fs-s26.md` (3,065 B, `37a06c4b47ce…`)
  - `work-p5-c2-l36-70-ge-s26.md` (3,065 B, `4cec8cd764b7…`)
  - `work-p5-c2-l36-70-gf-s26.md` (2,248 B, `a721a85dab75…`)
  - `work-p5-c2-l36-70-gx-s26.md` (6,866 B, `d9daebf0b782…`)
  - `work-p5-c2-l36-70-hg-s26.md` (3,065 B, `0e9b32ba76d0…`)
  - `work-p5-c2-l36-70-hs-s26.md` (15,383 B, `f0b2ea6dd170…`)
  - `work-p5-c2-l36-70-ia-s26.md` (6,885 B, `c0b9a6a54061…`)
  - `work-p5-c2-l36-70-id-s26.md` (15,513 B, `fdc94ed8c012…`)
  - `work-p5-c2-l36-70-if-s26.md` (8,000 B, `b422dd6e2e76…`)
  - `work-p5-c2-l36-70-in-s26.md` (15,684 B, `7fa05546a335…`)
  - `work-p5-c2-l36-70-iq-s26.md` (2,248 B, `9b9cbabefe94…`)
  - `work-p5-c2-l36-70-iu-s26.md` (6,866 B, `452d2e93fb0a…`)
  - `work-p5-c2-l36-70-ix-s26.md` (8,030 B, `bcc6fa0360ad…`)
  - `work-p5-c2-l36-70-iz-s26.md` (3,065 B, `1bc8c9fadb70…`)
  - `work-p5-c2-l36-70-jb-s26.md` (8,036 B, `b16ad1757c49…`)
  - `work-p5-c2-l36-70-jg-s26.md` (8,042 B, `29b1e28db9bb…`)
  - `work-p5-c2-l36-70-jj-s26.md` (16,262 B, `94c022edf7eb…`)
  - `work-p5-c2-l36-70-jl-s26.md` (2,248 B, `26ed65de3ddd…`)
  - `work-p5-c2-l36-70-jn-s26.md` (3,065 B, `997516ae37c2…`)
  - `work-p5-c2-l36-70-jo-s26.md` (8,066 B, `9bc7a44efed1…`)
  - `work-p5-c2-l36-70-jv-s26.md` (2,248 B, `08b0adc613cf…`)
  - `work-p5-c2-l36-70-jx-s26.md` (3,065 B, `f3f4eb4ece4c…`)
  - `work-p5-c2-l36-70-jz-s26.md` (2,248 B, `760ffbf3988a…`)
  - `work-p5-c2-l36-70-kb-s26.md` (17,633 B, `b95b908e93bb…`)
  - `work-p5-c2-l36-70-kc-s26.md` (3,065 B, `b34447dfe624…`)
  - `work-p5-c2-l36-70-kv-s26.md` (17,693 B, `e39e6cc6a0f5…`)
  - `work-p5-c2-l36-70-ky-s26.md` (3,065 B, `74fdd0ab3b64…`)


## 5. Conclusion

`phase5-results/c2-byte-parity-final-s24.txt` is **148 logical lines / 7,551 B**,
SHA-256 **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`**,
tracked, clean, **NL-terminated**, pure ASCII except one em-dash (L1 byte col 15), with
4 blank lines file-wide (L67/L141/L143/L144 — of which 1 is in the quoted range) and 0
trailing-space lines file-wide. **L36-L70** (1,839 B, pure ASCII) is the **mid-section**
of the criterion-2 final-freeze s24 evidence: the tail of the `#`-comment provenance
header (the six input-hash lines L36-L41, the toolchain `Versions` L42-L49 —
`rustc/cargo 1.85.0` pinned, `Python 3.11.2`, `maturin 1.16.0`, `pytest 9.2.0` — the
`Commands to run` note L50-L51, the blank `#` L52) and the opening of **RUN 1** (the
80-char `====` banner L53, the `RUN 1` label L54, the command / cwd / env_extra /
UTC start `2026-12-17T07:52:11Z` / UTC end `2026-12-17T07:52:13Z` / **exit code 0**
L55-L60, the `stdout+stderr (verbatim, merged; complete):` header L61, the three
`Compiling` cargo lines + `Finished … in 1.55s` + `Running tests/byte_parity.rs`
L62-L66, the blank L67, `running 72 tests` L68, and the first two per-test `... ok`
lines `s1_header_1b_matches_golden_c1_a` L69 /
`crc32_computed_correctly_for_test_payloads` L70). All 35 lines are quoted
byte-exact above (regenerated fresh from the live file, re-verified row-by-row, 0
mismatches). **0 drift** vs the live source and the forty-four earlier s26 L36-L70
covers; no `cargo test` re-executed, no snapshot self-verification re-run, no
`maturin` re-run.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or recorded command re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python
byte-level rescan for non-ASCII / trailing-space / empty / length over the L36-L70
window) were used.*