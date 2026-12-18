# P5-C3-L30-54-BB-FIX-S26 (FIX of `work-p5-c3-l30-54-bb-s26.md`) — L30–L54 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** Re-issue `plans/work-p5-c3-l30-54-bb-s26.md` addressing the three required changes of
`plans/review-work-p5-c3-l30-54-bb-s26.md`: (1) byte offsets, (2) L34–L41 indentation, (3) report-file
creation statement. The L30–L54 quote itself is unchanged and byte-exact.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-18T03:42Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here); plus untracked files from the shared worktree.

## 0. Path resolution (stated up front)

The assigned name `c3-native-python-byte-parity-final-s24.txt` has **no root-level file**; the single
file in the tree with that basename is `phase5-results/c3-native-python-byte-parity-final-s24.txt`, the
canonical C3 final-freeze evidence file cited by prior reports
(`plans/work-p5-c3-approval-status-s26.md:66`, `plans/work-p5-c3-mid-exit-az-s26.md`). The match is
unique, so this report quotes that file and names the full path in every table. This task created only
this report file, `plans/work-p5-c3-l30-54-bb-fix-s26.md`; no other workspace file was created, moved or
renamed, and no tracked file was modified.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (73 LF, 0 CR, final `\n` present) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`c26f0384ac698f46b40b2020ae26d190a78fc58f`** |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Non-ASCII (whole file) | exactly **1** × `—` U+2014 (in the L1 title, **outside** this window) |
| Non-ASCII in L30–L54 | **none (pure ASCII)** |

The file was written at 07:52:14Z, i.e. **after** the final-s24 freeze (07:51:12Z), so neither snapshot
manifest has an entry and there is **no snapshot-tree copy**
(`plans/work-p5-c3-snapshot-copies-s-s26.md:38`: "0 snapshot copies").

## 2. L30–L54, verbatim (byte-exact block)

```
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

Line map: L30 toolchain summary · L31 rustup active toolchain · L32 `source_matches_build_inputs` ·
L33–L41 build-input SHA-256 block (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-toolchain.toml,
dsp.rs, lib.rs, multichannel.rs) · L42 `# Versions:` · L43–L49 interpreter/rustc/cargo/rustup/maturin/
pytest versions · L50 `# Commands to run:` · L51 the pytest command · L52 the environment note ·
L53 a lone `#` · L54 an 80-`=` rule.

## 3. Per-line measurements (L30–L54)

| Line | Chars = Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---|---:|---:|
| L30 | 181 | 2,386–2,566 | 0 | 0 |
| L31 | 131 | 2,568–2,698 | 0 | 0 |
| L32 | 37 | 2,700–2,736 | 0 | 0 |
| L33 | 24 | 2,738–2,761 | 0 | 0 |
| L34 | 81 | 2,763–2,843 | 0 | 0 |
| L35 | 92 | 2,845–2,936 | 0 | 0 |
| L36 | 92 | 2,938–3,029 | 0 | 0 |
| L37 | 90 | 3,031–3,120 | 0 | 0 |
| L38 | 101 | 3,122–3,222 | 0 | 0 |
| L39 | 92 | 3,224–3,315 | 0 | 0 |
| L40 | 92 | 3,317–3,408 | 0 | 0 |
| L41 | 101 | 3,410–3,510 | 0 | 0 |
| L42 | 11 | 3,512–3,522 | 0 | 0 |
| L43 | 77 | 3,524–3,600 | 0 | 0 |
| L44 | 62 | 3,602–3,663 | 0 | 0 |
| L45 | 46 | 3,665–3,710 | 0 | 0 |
| L46 | 46 | 3,712–3,757 | 0 | 0 |
| L47 | 131 | 3,759–3,889 | 0 | 0 |
| L48 | 27 | 3,891–3,917 | 0 | 0 |
| L49 | 24 | 3,919–3,942 | 0 | 0 |
| L50 | 18 | 3,944–3,961 | 0 | 0 |
| L51 | 97 | 3,963–4,059 | 0 | 0 |
| L52 | 85 | 4,061–4,145 | 0 | 0 |
| L53 | 1 | 4,147 | 0 | 0 |
| L54 | 80 | 4,149–4,228 | 0 | 0 |

Span **bytes 2,386–4,228 = 1,843 bytes** (the twenty-five lines joined by twenty-four newlines); L29 ends
at byte 2,384, the newline after it is byte 2,385, the L54-terminating newline is byte 4,229.

**Review item 1 (offsets) - not reproduced.** The review states that every offset is 28 bytes too high,
that L30 starts at 2,358, and that L54 ends at 4,200 (LF 4,201). Re-measured independently from the raw
bytes (`LC_ALL=C awk` running a byte position counter, `python3` offset arithmetic, and `dd bs=1
skip=...`):
`awk` reports `29 start=2302`, `30 start=2386`, `31 start=2568`; `dd skip=2386 count=40` prints
`#   toolchain: maturin=maturin 1.16.0; r`, while `dd skip=2358 count=40` prints `chain-fix/maturin-build.log`
- i.e. byte 2,358 is inside L29 (`#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`,
which starts at 2,302 and is 83 bytes, ending 2,384). Likewise L54 is bytes 4,149–4,228 (`dd skip=4149`
prints the `=` rule) and the bytes at 4,228–4,229 are `=\n`: the L54 terminating LF is 4,229, not 4,201.
The table's offsets (and the 2,386–4,228 span) are therefore correct as originally written; the review's
28-byte shift is not applied, since applying it would make the table point into L29.

Byte-exactness traps:

- **L30 and L47 are each exactly 131 bytes** and both contain
  `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`;
  they are **not** duplicates (L30 prefixes `rustup_active_toolchain:` with the `#   ` comment indent,
  L47 prefixes `rustup active toolchain:` with a space instead of `_`), so one cannot stand in for the
  other.
- **L43 contains a double space**: `Oct  7 2026` (two spaces between `Oct` and `7`), reproduced from the
  Python build string. Normalising it to one space shortens the line by one byte and is not byte-exact.
- **L34–L41 each have exactly five spaces after `#`** (`#     deny.toml:`, `#     memdio-rs/...`; measured
  on every one of the eight lines), while every other line in the window uses three spaces after `#`
  (`#   toolchain:`). The indentation is content.
- **L53 is a lone `#`** (1 byte) immediately before the 80-`=` rule on L54; dropping it merges two lines.
- **L54 is exactly 80 `=` characters**; a shorter rule is not byte-exact.
- All 64-hex build-input digests on L34–L41 are full-length; abbreviating any to `…` turns a quotation
  into a citation.

## 4. What L30–L54 is (and what it is not)

The window is the **native-extension build provenance and pre-run declaration**: toolchain versions,
the `source_matches_build_inputs: True` claim, the SHA-256 of every build input (deny.toml, Cargo
lock/manifest, build.rs, rust-toolchain.toml, and the three Rust sources dsp.rs / lib.rs /
multichannel.rs), the interpreter and tool versions, the command to run, and the `MEMDIO_PARITY_REQUIRE=1`
environment note, then a bare `#` and an `=` rule that separate the header from the run report.

It is **not** the run output. The recorded run begins at **L55** (`RUN 1`) and ends at **L73**
(`C3-VERDICT=PASS`), covered by `plans/work-p5-c3-mid-exit-az-s26.md`. Quoting L30–L54 documents the
build provenance and the declared command; it does not rebuild the extension, re-hash the inputs or run
pytest.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c3-evidence-command-lines-av-s26.md` §4 | provenance header, then exit/verdict at L61/L72/L73 | ✅ this window ends at L54, one line before `RUN 1` at L55 |
| `plans/work-p5-c3-mid-exit-az-s26.md` §2 | L55–L73 block; file 5,516 B / 73 L, sha `7dbc44e7…` | ✅ adjacent window, same file, no overlap |
| `plans/work-p5-c3-approval-status-s26.md:66` | 5,516 B / 73, sha `7dbc44e7…`, blob `c26f038`; `exit 0`, `11 passed in 1.29s`, `C3-VERDICT=PASS` | ✅ identity matches |
| `plans/work-p5-c3-snapshot-copies-s-s26.md:13,38` | 5,516 B `7dbc44e7…`; 0 snapshot copies | ✅ |
| `plans/work-p5-c3-distinct-variants-v-s26.md:27` | final variant 5,516 B, snapshot-pinned header, ends `C3-VERDICT=PASS` | ✅ this window shows the header it refers to |
| `plans/work-p5-evidence-map-s26.md:44` | 5,516 B; `7dbc44e7dc1d`; APPROVED, bound | ✅ |

No document states a different size or hash for this path. The digests on L34–L41 are the file's own
recorded build-input hashes; they are quoted as text and were **not** recomputed here.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `grep -n`,
  `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log -1`,
  plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint census with
  `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L30–L54 (1,843 bytes, including the `Oct  7` double space, the 5-vs-3-space comment indents and the
  80-`=` rule); it was not retyped from memory.
- No test, build, benchmark or gate was run; the recorded build-input hashes, toolchain versions and
  pytest command were **not** recomputed or re-executed.

This task created only `plans/work-p5-c3-l30-54-bb-fix-s26.md`. No other workspace file was created, moved
or renamed; no source, plan, review, decision or evidence file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l30-54-bb-fix-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-18T03:42Z; sizes, hashes, offsets and Git states are capture-time.*