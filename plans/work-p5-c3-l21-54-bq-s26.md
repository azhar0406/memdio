# P5-C3-L21-54-BQ-S26 — L21–54 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 21–54 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T18:20Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the unique live file is
**`phase5-results/c3-native-python-byte-parity-final-s24.txt`**. `find` returns **only this one path**: the
file has **no `source-snapshot-*` tree copy and no manifest entry in either snapshot** (stable-s24, 691
entries; final-s24, 1,542), because it was born at **2026-12-17 07:52:14.895Z**, about 62 seconds after the
final-s24 freeze it names on L8–L12. That is expected, not a defect, and matches
`plans/work-p5-c123-recheck-s26.md:36` ("post-snapshot evidence, not a manifest entry"). No file was created,
moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (73 LF, 0 CR, final `\n` present — `split(b"\n")` gives 74 parts with an empty tail) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII (whole file) | exactly **1** code point: one `—` U+2014 on **L1** (the title) |
| Non-ASCII in L21–L54 | **none — the window is pure ASCII** |

## 2. L21–54, verbatim (byte-exact block)

```
#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped
#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]
#   undefined_cpython_symbols: 81
#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked
#   working_directory: memdio-rs (repo root /home/node/work/memdio)
#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z
#   build_task: P5-C12-TOOLCHAIN-FIX (s24)
#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0
#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   source_matches_build_inputs: True
#   build_inputs_sha256:
#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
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
#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)
#
================================================================================
```

Line map — the window is the **native-extension / build provenance and header tail**, ending at the `=` rule
that separates the header from the run body:

- **L21–L24** ELF identity of the installed extension: `elf_file` (BuildID `142fc95a…`, `with debug_info, not
  stripped`), `elf_build_id`, `dt_needed` (five NEEDED libraries), `undefined_cpython_symbols: 81`.
- **L25–L29** build provenance: the exact `maturin develop --locked` command with the `VIRTUAL_ENV` prefix and
  `cd memdio-rs &&`, the working directory, the UTC build window `07:47:29Z .. 07:47:33Z`, the build task
  `P5-C12-TOOLCHAIN-FIX (s24)`, and the raw build-log path under `phase5-results/c12-raw-final-s24-toolchain-fix/`.
- **L30–L32** the toolchain summary, the **`rustup_active_toolchain`** override line (single-quoted path) and
  `source_matches_build_inputs: True`.
- **L33–L41** `build_inputs_sha256:` plus **eight** indented `path: sha256` entries — `deny.toml`,
  `memdio-rs/Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`,
  `src/multichannel.rs`.
- **L42–L49** the `Versions:` block: Python (`3.11.2`, with the interpreter's own build string), the Python
  executable, rustc, cargo, the **`rustup active toolchain`** line, maturin, pytest.
- **L50–L52** `Commands to run:` with the relative `.venv` parity command, then the `Environment:` note.
- **L53** a lone `#`; **L54** an exactly-80-`=` rule, after which L55 is `RUN 1` (outside this window).

## 3. Per-line measurements (L21–L54)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L21 | 175 | 175 | 1,351–1,525 | 0 | 0 |
| L22 | 68 | 68 | 1,527–1,594 | 0 | 0 |
| L23 | 373 | 373 | 1,596–1,968 | 0 | 0 |
| L24 | 33 | 33 | 1,970–2,002 | 0 | 0 |
| L25 | 119 | 119 | 2,004–2,122 | 0 | 0 |
| L26 | 67 | 67 | 2,124–2,190 | 0 | 0 |
| L27 | 66 | 66 | 2,192–2,257 | 0 | 0 |
| L28 | 42 | 42 | 2,259–2,300 | 0 | 0 |
| L29 | 83 | 83 | 2,302–2,384 | 0 | 0 |
| L30 | 181 | 181 | 2,386–2,566 | 0 | 0 |
| L31 | 131 | 131 | 2,568–2,698 | 0 | 0 |
| L32 | 37 | 37 | 2,700–2,736 | 0 | 0 |
| L33 | 24 | 24 | 2,738–2,761 | 0 | 0 |
| L34 | 81 | 81 | 2,763–2,843 | 0 | 0 |
| L35 | 92 | 92 | 2,845–2,936 | 0 | 0 |
| L36 | 92 | 92 | 2,938–3,029 | 0 | 0 |
| L37 | 90 | 90 | 3,031–3,120 | 0 | 0 |
| L38 | 101 | 101 | 3,122–3,222 | 0 | 0 |
| L39 | 92 | 92 | 3,224–3,315 | 0 | 0 |
| L40 | 92 | 92 | 3,317–3,408 | 0 | 0 |
| L41 | 101 | 101 | 3,410–3,510 | 0 | 0 |
| L42 | 11 | 11 | 3,512–3,522 | 0 | 0 |
| L43 | 77 | 77 | 3,524–3,600 | 0 | 0 |
| L44 | 62 | 62 | 3,602–3,663 | 0 | 0 |
| L45 | 46 | 46 | 3,665–3,710 | 0 | 0 |
| L46 | 46 | 46 | 3,712–3,757 | 0 | 0 |
| L47 | 131 | 131 | 3,759–3,889 | 0 | 0 |
| L48 | 27 | 27 | 3,891–3,917 | 0 | 0 |
| L49 | 24 | 24 | 3,919–3,942 | 0 | 0 |
| L50 | 18 | 18 | 3,944–3,961 | 0 | 0 |
| L51 | 97 | 97 | 3,963–4,059 | 0 | 0 |
| L52 | 85 | 85 | 4,061–4,145 | 0 | 0 |
| L53 | 1 | 1 | 4,147–4,147 | 0 | 0 |
| L54 | 80 | 80 | 4,149–4,228 | 0 | 0 |

Span **bytes 1,351–4,228 = 2,878 bytes** (the thirty-four lines joined by thirty-three newlines); the
L54-terminating newline is byte **4,229**. Every line is pure ASCII, so chars = bytes throughout; the window is
**2,845 content bytes + 33 newline bytes = 2,878**. **No line is empty**, none is whitespace-only, no
line has trailing whitespace, and **no line has leading whitespace either** — all indentation is internal
(`#` at column 0, then two or four spaces before the field name).

## 4. Byte-exactness traps

- **L23 is 373 bytes of repeated fixed-width records.** `0x0000000000000001 (NEEDED)` is followed by
  **exactly 13 spaces** before `Shared library:`, five times (after `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`,
  `libc.so.6`, `ld-linux-x86-64.so.2`), and the records are separated by `; `. Collapsing the padding or the
  separator changes the line length and the byte offsets of everything below it.
- **L31 and L47 are both exactly 131 bytes but are not equal**: L31 spells `rustup_active_toolchain:` (two
  underscores), L47 spells `rustup active toolchain:` (two spaces). The substitution is length-preserving, so a
  diff by eye or by size alone will not catch a mix-up.
- **L43 contains a double space**: `Oct  7 2026` (two spaces between `Oct` and `7`) inside the nested
  parentheses `Python: Python 3.11.2 (3.11.2 (main, …) [GCC 12.2.0])`.
- **L21 and L22 repeat the same BuildID** (`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`) in two different
  formats: `BuildID[sha1]=…` inside the ELF description, and `Build ID: …` on its own line.
- **L25 holds shell operators and a relative path**: `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv
  ../.venv/bin/maturin develop --locked` — the `&&`, the absolute `VIRTUAL_ENV`, the `../` and `--locked` are
  all content.
- **L31/L47 embed single quotes** around the `rust-toolchain.toml` path; **L52 embeds a semicolon and
  parentheses** (`(native-required gate; missing .so fails hard)`).
- **L53 is a lone `#`** (1 byte) immediately before the 80-`=` rule on L54. It is not blank and not a comment
  with trailing text; dropping it merges two lines and shifts L54.
- **L54 is exactly 80 `=`** and nothing else; L23's `=` signs and the sha256 hex columns are not dividers.
- **The window starts mid-block.** It opens with `elf_file` (L21) after the `.so` `sha256`/`size`/`mtime_utc`/
  `abi` lines (L17–L20), and it closes with the divider (L54) before `RUN 1` (L55) — neither boundary is a
  structural start or end of the file.
- **L28's build task is a different criterion's fix** (`P5-C12-TOOLCHAIN-FIX (s24)`): the C3 evidence records
  that its native extension was produced by the C12 toolchain work. This is provenance, not a C12 verdict.

## 5. What the window is (and what it is not)

It is the **tail of the provenance header**: everything the file says about *which* native extension was
loaded and *what* it was built from (ELF identity, build command, build window, toolchain, eight build-input
hashes, the version block) plus the command/environment restatement and the divider. Together with L1–L20 it
constitutes the context for the single `RUN 1` that starts on L55.

It is **not** the run or its result. There is no pytest output, no `11 passed`, no exit code and no
`C3-VERDICT` line in this window — those sit at L61, L68 and L73 (and the merged output at L63–L68), outside
the requested range. It is also **not** the file's first line (the title with the file's only em dash, L1) nor
the command-label block at L1–L16.

Criterion 3 itself is `plans/phase5-exit-criteria.md:7` (Local-only).

## 6. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l21-29-bf-s26.md:35,48,61` | the `dt_needed` line quoted in full, including the five NEEDED libraries | ✅ identical, including the 13-space padding |
| `work-p5-c3-l30-54-bb-s26.md:79,95,101,109,114,118` | L31 and L47 each 131 B; L43 double space `Oct  7`; L53 lone `#`; L54 80-`=` rule; the eight build inputs listed | ✅ every item matches this window (L31/L47 offsets and sizes identical) |
| `work-p5-c3-l30-54-bi-s26.md`, `-bl-s26.md` | further quotes of L30–L54 | ✅ same lines |
| `work-p5-c3-l21-54-bj-s26.md` | same window; 34 lines; 5,516 B / 73 lines / sha `7dbc44e7…ce75` / blob `c26f0384…`; pure ASCII | ✅ identity and boundary agree; ⚠️ observation: that report describes the `build_inputs_sha256` block as "7-file", while live L34–L41 hold **eight** entries (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-toolchain.toml, dsp.rs, lib.rs, multichannel.rs) |
| `work-p5-c3-l55-73-bn-s26.md` | the next window starts at L55 `RUN 1` after an 80-`=` rule | ✅ L54 is that rule and L55 is `RUN 1` |
| `work-p5-c3-final-approval-s26.md:30,81–82` | 5,516 B / 73 L / sha / blob `c26f038`, `dfdef82` | ✅ |
| `work-p5-c123-recheck-s26.md:36` | 5,516 B, same sha, tracked-clean, post-snapshot (not a manifest entry) | ✅ snapshot absence documented in §0 |
| both snapshot manifests (691 / 1,542) | no entry for this path | ✅ absent from both |

No record states a different size, hash or line count for this path.

## 7. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `find`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log -1`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 74 parts), offset arithmetic, run-length counts of
  spaces (to isolate L23's 13-space padding and L43's double space), a per-line codepoint census and a
  manifest lookup with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L21–L54 (2,878 bytes, including L23's five padded records, the underscore/space difference between L31 and
  L47, the lone `#` on L53 and the 80-`=` rule on L54); it was not retyped.
- No test, build, benchmark or gate was run; the recorded run, build and verdicts were **not** re-executed.

Only `plans/work-p5-c3-l21-54-bq-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l21-54-bq-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:20Z; sizes, hashes, offsets and Git states are capture-time.*