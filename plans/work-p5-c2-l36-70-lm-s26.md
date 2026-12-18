# P5-C2-L36-70-LM-S26 — L36–70 of `c2-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 36–70 verbatim of `c2-byte-parity-final-s24.txt`.
**Answer:** the window covers the tail of the build-input hash list (six entries), the `Versions:`
block, the `Commands to run:` block, the RUN 1 banner, the cargo command and its environment, the
`07:52:11Z..07:52:13Z` window with `exit code: 0`, the four compile/finish/run lines, one blank line,
`running 72 tests`, and the first two `... ok` test lines. The quote is a **1,838-byte** block at
byte offsets **2,941–4,778**, made of **1,804 content bytes = 1,804 characters** (the window is pure
ASCII) plus **34** newlines; L70's LF sits at byte **4,779** and L71 begins at **4,780**.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `cargo test` run was **not** re-executed; its results are quoted as record-level values.
**Capture:** **2026-12-18T00:29Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c2-byte-parity-final-s24.txt` (7,551 B / 148
lines, born `07:52:13Z`, after the final snapshot capture `07:51:12Z`). It must not be confused with
the sibling records:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c2-byte-parity-final-s24.txt`** | **7,551 B / 148** | **the target**: the refreshed RUN 1 record |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B / 102 | an earlier s24 run of the same test |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B / 92 | the earlier Ubuntu CI-style record |

The live file is absent from **both** snapshot manifests (stable-s24 captured `04:34:00Z`, final-s24
`07:51:12Z`, both before its birth), so no tree copy exists. No file was created, moved or renamed by
this task.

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
| Charset in window | **pure ASCII** (1,804 bytes = 1,804 characters); the file's non-ASCII characters sit outside L36–L70 |
| Blanks | **L67** only, inside the window |
| Leading spaces | **3** on L62–L64 (`Compiling`), **4** on L65 (`Finished`), **5** on L66 (`Running`); every other window line starts at column 0 |
| Trailing whitespace | none in the window; no tabs, no CR |
| Longest window line | **131 B (L47)**, the rustup active-toolchain line |
| Layout | L36–L41 build-input hashes; L42–L49 versions; L50–L51 commands; L52–L53 run banner; L54–L61 RUN 1 header and result; L62–L66 compile/run lines; L67 blank; L68–L70 test-start lines |

Arithmetic that closes: **1,804 content bytes = 1,804 characters** (pure ASCII) and **1,804 + 34 =
1,838 B** for the block; L70 ends at byte 4,778 and its LF at 4,779.

## 2. L36–70, verbatim (byte-exact block)

Line numbers are 36 through 70; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
# Versions:
#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
#   Python executable: /home/node/work/memdio/.venv/bin/python
#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   maturin: maturin 1.16.0
#   pytest: pytest 9.2.0
# Commands to run:
#   cd memdio-rs && cargo test --locked --test byte_parity
#
================================================================================
RUN 1
command: cargo test --locked --test byte_parity
cwd: /home/node/work/memdio/memdio-rs
env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:11Z
UTC end: 2026-12-17T07:52:13Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
   Compiling pyo3-ffi v0.29.3
   Compiling pyo3 v0.29.3
   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 1.55s
     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)

running 72 tests
test s1_header_1b_matches_golden_c1_a ... ok
test crc32_computed_correctly_for_test_payloads ... ok
```

## 3. Line map

- **L36–L41** the last six `build_inputs_sha256` entries: `memdio-rs/Cargo.toml` (`326053e5…`), `build.rs` (`deab561b…`), `rust-toolchain.toml` (`c5d4a3a3…`), `src/dsp.rs` (`114e732a…`), `src/lib.rs` (`d6708630…`), `src/multichannel.rs` (`bfa3b2f1…`).
- **L42** `# Versions:`.
- **L43–L49** Python 3.11.2 (with build string), the `.venv` interpreter path, rustc/cargo 1.85.0, the rustup override line (longest, 131 B), maturin 1.16.0, pytest 9.2.0.
- **L50** `# Commands to run:`; **L51** `cd memdio-rs && cargo test --locked --test byte_parity`.
- **L52** `#`; **L53** the 80-character `=` separator.
- **L54** `RUN 1`; **L55** the command without the `cd` prefix; **L56** `cwd: /home/node/work/memdio/memdio-rs`; **L57** `env_extra: <none> …`.
- **L58–L59** `UTC start: 2026-12-17T07:52:11Z` and `UTC end: 2026-12-17T07:52:13Z`; **L60** `exit code: 0`.
- **L61** the `stdout+stderr (verbatim, merged; complete):` label.
- **L62–L64** three `Compiling` lines (pyo3-ffi 0.29.3, pyo3 0.29.3, memdio-rs 0.1.0).
- **L65** `Finished … in 1.55s`; **L66** `Running tests/byte_parity.rs (target/debug/deps/byte_parity-…)`.
- **L67** blank; **L68** `running 72 tests`.
- **L69–L70** the first two results: `test s1_header_1b_matches_golden_c1_a ... ok` and `test crc32_computed_correctly_for_test_payloads ... ok`.

## 4. Per-line measurements (L36–L70)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L36 | 92 | 92 | 2,941–3,032 | 0 | 0 |
| L37 | 90 | 90 | 3,034–3,123 | 0 | 0 |
| L38 | 101 | 101 | 3,125–3,225 | 0 | 0 |
| L39 | 92 | 92 | 3,227–3,318 | 0 | 0 |
| L40 | 92 | 92 | 3,320–3,411 | 0 | 0 |
| L41 | 101 | 101 | 3,413–3,513 | 0 | 0 |
| L42 | 11 | 11 | 3,515–3,525 | 0 | 0 |
| L43 | 77 | 77 | 3,527–3,603 | 0 | 0 |
| L44 | 62 | 62 | 3,605–3,666 | 0 | 0 |
| L45 | 46 | 46 | 3,668–3,713 | 0 | 0 |
| L46 | 46 | 46 | 3,715–3,760 | 0 | 0 |
| L47 | 131 | 131 | 3,762–3,892 | 0 | 0 |
| L48 | 27 | 27 | 3,894–3,920 | 0 | 0 |
| L49 | 24 | 24 | 3,922–3,945 | 0 | 0 |
| L50 | 18 | 18 | 3,947–3,964 | 0 | 0 |
| L51 | 58 | 58 | 3,966–4,023 | 0 | 0 |
| L52 | 1 | 1 | 4,025–4,025 | 0 | 0 |
| L53 | 80 | 80 | 4,027–4,106 | 0 | 0 |
| L54 | 5 | 5 | 4,108–4,112 | 0 | 0 |
| L55 | 47 | 47 | 4,114–4,160 | 0 | 0 |
| L56 | 37 | 37 | 4,162–4,198 | 0 | 0 |
| L57 | 65 | 65 | 4,200–4,264 | 0 | 0 |
| L58 | 31 | 31 | 4,266–4,296 | 0 | 0 |
| L59 | 29 | 29 | 4,298–4,326 | 0 | 0 |
| L60 | 12 | 12 | 4,328–4,339 | 0 | 0 |
| L61 | 43 | 43 | 4,341–4,383 | 0 | 0 |
| L62 | 29 | 29 | 4,385–4,413 | 3 | 0 |
| L63 | 25 | 25 | 4,415–4,439 | 3 | 0 |
| L64 | 64 | 64 | 4,441–4,504 | 3 | 0 |
| L65 | 72 | 72 | 4,506–4,577 | 4 | 0 |
| L66 | 82 | 82 | 4,579–4,660 | 5 | 0 |
| L67 | 0 | 0 | 4,662–4,662 | 0 | 0 |
| L68 | 16 | 16 | 4,663–4,678 | 0 | 0 |
| L69 | 44 | 44 | 4,680–4,723 | 0 | 0 |
| L70 | 54 | 54 | 4,725–4,778 | 0 | 0 |

Span **bytes 2,941–4,778 = 1,838 bytes**; the fenced block is the same **1,838 bytes**, made of
**1,804 content bytes = 1,804 characters** plus **34** newlines. L70 ends at byte 4,778; its LF sits
at **4,779**, and L71 begins at **4,780**. Every line has equal char and byte counts (pure ASCII in
this window); only L62–L66 are indented, and no line has trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L36–L41 build-input hashes | ✅ all six live files hash exactly as recorded (`Cargo.toml 326053e5…`, `build.rs deab561b…`, `rust-toolchain.toml c5d4a3a3…`, `dsp.rs 114e732a…`, `lib.rs d6708630…`, `multichannel.rs bfa3b2f1…`) |
| L43–L49 versions | ✅ live `.venv` = Python **3.11.2**, pytest **9.2.0**, maturin **1.16.0**; inside `memdio-rs/` the pinned toolchain reports rustc/cargo **1.85.0**, and the rustup line names the same override file |
| L51/L55 command | ✅ criterion 2 is `plans/phase5-exit-criteria.md:6`: `(cd memdio-rs && cargo test --locked --test byte_parity)`; L51 adds the `cd`, L55 is the bare command with L56 supplying the cwd |
| L56 cwd | ✅ `memdio-rs/` exists and the test file is `memdio-rs/tests/byte_parity.rs` |
| L58–L59 timestamps | ✅ record-level 2-second window `07:52:11Z`–`07:52:13Z`; the file was born `07:52:13.274Z`, 0.27 s after the recorded end |
| L60 `exit code: 0` | 🔒 record-level result; criterion 2 requires exit 0 |
| L62–L66 compiler lines | 🔒 the compiler output is quoted; `pyo3 0.29.3` and `memdio-rs 0.1.0` match the committed lockfile and crate version |
| L68 `running 72 tests` | ✅ `byte_parity.rs` defines **20** direct `#[test]` functions plus the `s1_tests!` macro (**26** cases) and the `s8_tests!` macro (**26** cases): 20 + 26 + 26 = **72** |
| L69–L70 test names | ✅ both functions exist in `byte_parity.rs` (`:703` and `:683`) |
| Snapshot/manifest state | ✅ absent from both manifests (born after both captures), so this record is the live authority |

## 6. Byte-exactness traps

- **The window starts mid-hash-list.** L35 is the Cargo.lock hash; L36 is Cargo.toml, and L42 switches
  from hash entries to `# Versions:`. Quoting “the hash block” instead of L36–L41 changes the bytes.
- **L53 is an 80-character separator** and L52 is a bare `#`; both survive as content.
- **L54 `RUN 1` and L55's bare command are different lines.** L55 omits the `cd memdio-rs &&` prefix
  that L51 carries; L56 supplies the cwd instead.
- **L67 is the window's only blank line**, between `Running …` (L66) and `running 72 tests` (L68).
- **Indentation is output-driven:** 3 spaces on the `Compiling` lines, 4 on `Finished`, 5 on `Running`;
  normalising the compiler's indentation is byte-visible.
- **Pure ASCII, so bytes = chars on every line**, unlike the file's header lines outside the window.
- **L70 ends `... ok` with no trailing space**; the `...` is three dots, not an ellipsis character.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c2*.md` against joined L36–L70 finds **42 block
reproductions** — **36 exact** and **6 display-prefixed** (`N|` labels that strip back to the same
1,838 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c2-l36-70-cm-s26.md` | L36–70 block | ✅ 1,838 B, byte-identical |
| `work-p5-c2-l36-70-cw-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-cz-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-db-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-de-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-di-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-dk-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-dm-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-dp-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-ds-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-dt-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-eg-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-ek-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-er-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-eu-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-fh-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-fs-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-ge-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-gf-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-gx-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-hg-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-hs-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-ia-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-id-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-in-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-iq-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-iu-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-iz-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-jj-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-jl-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-jn-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-jv-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-jx-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-jz-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-kc-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-ky-s26.md` | L36–70 block | ✅ 1,838 B |
| `work-p5-c2-l36-70-dh-s26.md` | L36–70 block | ⚠️ display-prefixed `N|`: 1,943 B = 1,838 + 105 label overhead; strips to 1,838 B |
| `work-p5-c2-l36-70-if-s26.md` | L36–70 block | ⚠️ display-prefixed `N|`: 1,943 B, same overhead |
| `work-p5-c2-l36-70-ix-s26.md` | L36–70 block | ⚠️ display-prefixed `N|`: 1,943 B, same overhead |
| `work-p5-c2-l36-70-jb-s26.md` | L36–70 block | ⚠️ display-prefixed `N|`: 1,943 B, same overhead |
| `work-p5-c2-l36-70-jg-s26.md` | L36–70 block | ⚠️ display-prefixed `N|`: 1,943 B, same overhead |
| `work-p5-c2-l36-70-jo-s26.md` | L36–70 block | ⚠️ display-prefixed `N|`: 1,943 B, same overhead |
| `plans/phase5-exit-criteria.md:6` | criterion 2 command | ✅ same `cargo test --locked --test byte_parity`, with the `cd memdio-rs &&` prefix |
| `phase5-results/INDEX.md:12` (row 2) | `c2-byte_parity-{ubuntu,macos}.txt` (2) + CI logs | ⚠️ the row names the older `c2-byte_parity-ubuntu.txt` pair, not this `-final-s24` refresh |
| Sibling records | `c2-byte-parity-s24.txt` (4,249 B / 102 L) and `c2-byte_parity-ubuntu.txt` (4,538 B / 92 L) | ✅ distinct documents, distinct sizes and digests |

No checked record gives a different text, size or digest for L36–L70. The only deltas are the
presentation prefix in one report and the stale INDEX naming.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `nl`, `sed -n`, `grep -n`,
  `.venv/bin/python --version`, `.venv/bin/python -m pytest --version`, `pip show maturin`,
  `rustc --version`/`cargo --version` inside `memdio-rs/` (version query only), `git status
  --porcelain`, `git rev-parse`, `git log`, plus a `.venv/bin/python` pass that split the file on
  `\n` (148 parts), computed per-line chars/bytes/offsets/leading/trailing spaces for L36–L70, the
  blank/CR/tab/ASCII censuses, the code-point scan, the hash and version comparisons, the static
  `#[test]`/macro census (20 + 26 + 26 = 72), and extraction/re-comparison of every fenced block in
  `plans/*c2*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  35 lines (1,838 bytes); it was not retyped.
- No cargo test, build, benchmark or gate was executed.

Only `plans/work-p5-c2-l36-70-lm-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-l36-70-lm-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T00:29Z; sizes, hashes, offsets and Git states are capture-time.*
