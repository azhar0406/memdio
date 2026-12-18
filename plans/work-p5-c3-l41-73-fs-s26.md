# P5-C3-L41-73-FS-S26 — L41–73 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 41–73 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Answer:** the window is the tail of the criterion-3 record and runs to end of file: the last
build-input hash, the `Versions:` block, the `Commands to run:` block, the environment note, a bare
`#`, the RUN 1 header with its command, cwd, env, `07:52:13Z..07:52:14Z` window and `exit code: 0`,
the six output lines (pytest-asyncio deprecation warning, progress line, `11 passed in 1.29s`), a
blank line, the closing separator, `VERIFY SUMMARY:`, the `output_bytes=793` line and
`C3-VERDICT=PASS`. The quote is a **2,105-byte** block at byte offsets **3,410–5,514**, made of
**2,073 content bytes = 2,073 characters** (the window is pure ASCII) plus **32** newlines; L73's LF
sits at byte **5,515**, the file's last byte (5,516 B).
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded pytest run was **not** re-executed; its output is quoted as a record and cross-checked
statically.
**Capture:** **2026-12-17T22:11Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Exactly one live file carries this name: `phase5-results/c3-native-python-byte-parity-final-s24.txt`
(5,516 B / 73 lines, born `07:52:14Z`). It must not be confused with the two older records:

| Path | Size / lines | Role |
|---|---:|---|
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **5,516 B / 73** | **the target**: the refreshed RUN 1 record |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B / 30 | an earlier s24 run of the same test |
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B / 71 | the original criterion-3 record |

The live file is absent from **both** snapshot manifests (stable-s24 captured `04:34:00Z`, final-s24
`07:51:12Z`, both before its `07:52:14Z` birth), so no tree copy exists. No file was created, moved or
renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** (`wc -c` = `stat` size) |
| Lines | **73** (`wc -l` = 73; 73 LF; L73 terminated; 0 CR) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `c26f0384ac698f46b40b2020ae26d190a78fc58f`; only commit `dfdef82` (2026-12-17 08:28:07 +0000) |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Charset | **pure ASCII in the window**; the file's only non-ASCII byte is the U+2014 em dash on L1 (outside the window) |
| Blanks | **L65** and **L69** (both 0 B) |
| Leading spaces | **2** on L66, L72 and L73; the other 30 window lines start at column 0 |
| Trailing spaces / tabs / CR | none / none / none |
| Longest window line | **429 B (L64)**, the second warning line |
| Layout | L41 hash tail; L42–L49 versions; L50–L52 command and environment; L53–L54 bare hash and separator; L55–L61 RUN 1 header and result; L62–L68 output; L69–L73 summary and verdict |

Arithmetic that closes: **2,073 content bytes = 2,073 characters** (pure ASCII) and **2,073 + 32 =
2,105 B** for the block; L73 ends at byte 5,514 and its LF at 5,515.

## 2. L41–73, verbatim (byte-exact block)

Line numbers are 41 through 73; the block is the file's own bytes with no prefixes and no re-wrapping.

```text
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
RUN 1
command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
cwd: /home/node/work/memdio
env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
UTC start: 2026-12-17T07:52:13Z
UTC end: 2026-12-17T07:52:14Z
exit code: 0
stdout+stderr (verbatim, merged; complete):
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
...........                                                              [100%]
11 passed in 1.29s

================================================================================
VERIFY SUMMARY:
  run 1: exit code 0; output_bytes=793
  C3-VERDICT=PASS
```

## 3. Line map

- **L41** `#     memdio-rs/src/multichannel.rs: bfa3b2f1…` — the last of the **eight** entries under `build_inputs_sha256` (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-toolchain.toml, dsp.rs, lib.rs, multichannel.rs).
- **L42** `# Versions:`.
- **L43–L49** Python 3.11.2 (with its build string), the `.venv` interpreter path, rustc 1.85.0, cargo 1.85.0, the rustup override line (131 B), maturin 1.16.0, pytest 9.2.0.
- **L50** `# Commands to run:`; **L51** `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`.
- **L52** the environment note: `MEMDIO_PARITY_REQUIRE=1` is the native-required gate, a missing `.so` fails hard.
- **L53** bare `#`; **L54** the 80-character `=` separator.
- **L55** `RUN 1`; **L56** `command: …`; **L57** `cwd: /home/node/work/memdio`; **L58** `env_extra: MEMDIO_PARITY_REQUIRE=1 …`.
- **L59–L60** `UTC start: 2026-12-17T07:52:13Z` and `UTC end: 2026-12-17T07:52:14Z`; **L61** `exit code: 0`.
- **L62** `stdout+stderr (verbatim, merged; complete):`.
- **L63** the `PytestDeprecationWarning` opening line naming `pytest_asyncio/plugin.py:306` (185 B); **L64** its 429-B continuation; **L65** blank; **L66** `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`.
- **L67** eleven dots, padding, `[100%]`; **L68** `11 passed in 1.29s`.
- **L69** blank; **L70** the closing 80-character separator.
- **L71** `VERIFY SUMMARY:`; **L72** `  run 1: exit code 0; output_bytes=793`; **L73** `  C3-VERDICT=PASS`.

## 4. Per-line measurements (L41–L73)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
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
| L55 | 5 | 5 | 4,230–4,234 | 0 | 0 |
| L56 | 101 | 101 | 4,236–4,336 | 0 | 0 |
| L57 | 27 | 27 | 4,338–4,364 | 0 | 0 |
| L58 | 82 | 82 | 4,366–4,447 | 0 | 0 |
| L59 | 31 | 31 | 4,449–4,479 | 0 | 0 |
| L60 | 29 | 29 | 4,481–4,509 | 0 | 0 |
| L61 | 12 | 12 | 4,511–4,522 | 0 | 0 |
| L62 | 43 | 43 | 4,524–4,566 | 0 | 0 |
| L63 | 185 | 185 | 4,568–4,752 | 0 | 0 |
| L64 | 429 | 429 | 4,754–5,182 | 0 | 0 |
| L65 | 0 | 0 | 5,184–5,184 | 0 | 0 |
| L66 | 76 | 76 | 5,185–5,260 | 2 | 0 |
| L67 | 79 | 79 | 5,262–5,340 | 0 | 0 |
| L68 | 18 | 18 | 5,342–5,359 | 0 | 0 |
| L69 | 0 | 0 | 5,361–5,361 | 0 | 0 |
| L70 | 80 | 80 | 5,362–5,441 | 0 | 0 |
| L71 | 15 | 15 | 5,443–5,457 | 0 | 0 |
| L72 | 38 | 38 | 5,459–5,496 | 2 | 0 |
| L73 | 17 | 17 | 5,498–5,514 | 2 | 0 |

Span **bytes 3,410–5,514 = 2,105 bytes**; the fenced block is the same **2,105 bytes**, made of
**2,073 content bytes = 2,073 characters** plus **32** newlines. L73 ends at byte 5,514; its LF sits
at **5,515**, the file's last byte (hence 5,516 B). Every line has equal char and byte counts (pure
ASCII in this window); L66, L72 and L73 are indented 2 spaces, L65 and L69 are empty, and no line has
trailing whitespace.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| L41 hash tail | ✅ live `memdio-rs/src/multichannel.rs` hashes to `bfa3b2f1…`, exactly as recorded |
| L43 Python | ✅ live `.venv/bin/python -VV` is `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`, matching the recorded string character for character |
| L44 interpreter path | ✅ `/home/node/work/memdio/.venv/bin/python` exists |
| L45–L47 rust toolchain | ✅ inside `memdio-rs/` the pinned toolchain reports rustc **1.85.0** and cargo **1.85.0**, and `rustup show active-toolchain` prints `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')` — the same override line recorded on L47 (the repo root, without the override, shows the default stable 1.100.1, so the directory matters) |
| L48–L49 maturin / pytest | ✅ live `.venv` has maturin **1.16.0** and pytest **9.2.0** |
| L51 command | ✅ criterion 3 at `plans/phase5-exit-criteria.md:7` is `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0; L51 adds the local `.venv/bin/python` prefix and the `-m` form |
| L52 gate semantics | ✅ `tests/_parity_native.py:224` `require_native()` hard-fails when the compiled extension is missing and the flag is set, which is what the note describes |
| L59–L60 timestamps | ✅ the two-second window `07:52:13Z`–`07:52:14Z` brackets the file's birth `07:52:14.895Z` |
| L61 exit 0 | 🔒 record-level result; criterion 3 requires exactly this |
| L63–L66 warning | ✅ reproducible statically: live `.venv` has **pytest-asyncio 1.5.0**, `pyproject.toml:67` sets `asyncio_mode = "auto"` but no `asyncio_default_fixture_loop_scope`, and `pytest_asyncio/plugin.py:306` is exactly the `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` call quoted on L66; `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` is defined at `:277` |
| L67 progress | ✅ the recorded line has **11** dots, matching the 11 tests |
| L68 `11 passed` | ✅ `tests/test_native_python_byte_parity.py` defines **11** `def test_` functions |
| L72 `output_bytes=793` | ✅ arithmetic closes on the file's own output lines: L63–L68 hold 185 + 429 + 0 + 76 + 79 + 18 = **787** content bytes plus 6 newlines = **793** |
| L73 verdict | ✅ `C3-VERDICT=PASS` with exit 0, as criterion 3 requires |
| INDEX pairing | ✅ `phase5-results/INDEX.md:13` (row 3) requires pairing with the c8 red leg, and `phase5-results/c8-red-leg-scratch-venv.txt` exists |

## 6. Byte-exactness traps

- **The window is a suffix, not a header.** It starts at the last hash line (L41) and ends with the
  verdict; quoting “the header” would start at L1 or L2 instead.
- **L41 is mid-list**: it is the eighth and last `build_inputs_sha256` entry; the `build_inputs_sha256:`
  label and the seven earlier entries are above the window.
- **L53 is a bare `#`** and L54/L70 are 80-character `=` separators; both survive as content.
- **The warning is split across four lines** (L63, L64, L65 blank, L66). Re-wrapping it or dropping
  the blank L65 changes the 32-newline count and the 2,073 content bytes.
- **L64 is 429 B** and L63 is 185 B; these are single long lines and must not be wrapped.
- **L66, L72 and L73 are indented 2 spaces**; that indentation is payload.
- **Pure ASCII window**: bytes = chars on every line, unlike the file's L1 em dash outside the window.
- **L67's dots are exactly 11** literal `.` characters, not an ellipsis.
- **No trailing whitespace, tabs or CR**; `cat -A` shows only `$` end-of-line markers.
- **The final LF at byte 5,515** is not part of the fenced block; the file still ends with it.

## 7. Consistency with other records

A scan of every fenced block in `plans/*c3*.md` against joined L41–L73 finds **17 block
reproductions** — **13 exact** and **4 display-prefixed** (`N|` labels that strip back to the same
2,105 bytes):

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l41-73-cp-s26.md` | L41–73 block | ✅ 2,105 B, byte-identical |
| `work-p5-c3-l41-73-ct-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-cu-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-cv-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-cw-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-db-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-de-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-dh-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-dk-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-dm-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-dp-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-ei-s26.md` | L41–73 block | ✅ 2,105 B |
| `work-p5-c3-l41-73-et-s26.md` | L41–73 block | ✅ 2,105 B (its prose says “twelve” build-input hashes; the enumerated list has **eight**, a description slip only) |
| `work-p5-c3-l41-73-cz-s26.md` | L41–73 block | ⚠️ display-prefixed `N|`: 2,204 B = 2,105 + 99 label overhead; strips to 2,105 B |
| `work-p5-c3-l41-73-ec-s26.md` | L41–73 block | ⚠️ display-prefixed `N|`: 2,204 B, same overhead |
| `work-p5-c3-l41-73-ex-s26.md` | L41–73 block | ⚠️ display-prefixed `N|`: 2,204 B, same overhead |
| `work-p5-c3-l41-73-fj-s26.md` | L41–73 block | ⚠️ display-prefixed `N|`: 2,204 B, same overhead |
| `plans/phase5-exit-criteria.md:7` | criterion 3 | ✅ same test file and the `MEMDIO_PARITY_REQUIRE=1` gate, `exits 0` |
| `phase5-results/INDEX.md:13` (row 3) | `c3-native-python-byte-parity.txt` + a CI log | ⚠️ the row names the older `-parity.txt` record (4,562 B / 71 L) and a CI log, not this `-final-s24` refresh; PRESENT still holds |
| Sibling records | `c3-native-python-byte-parity-s24.txt` (2,919 B / 30 L) and `c3-native-python-byte-parity.txt` (4,562 B / 71 L) | ✅ distinct documents, distinct sizes and digests |
| Snapshot manifests | no entry for this path | ✅ born after both captures, so this record is the live authority |

No checked record gives a different text, size or digest for L41–L73. The only deltas are the four
presentation prefixes, the older INDEX naming and the one prose miscount.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `find`, `grep -n`, `sed -n`,
  `cat -A`, `.venv/bin/python -VV`, `.venv/bin/python -m pytest --version`, `.venv/bin/python -c`
  (importlib.metadata), `rustc --version`, `cargo --version`, `rustup show active-toolchain`,
  `.venv/bin/maturin --version`, `git status --porcelain`, `git rev-parse`, `git log`, plus a
  `.venv/bin/python` pass that split the file on `\n` (74 pieces), computed per-line
  chars/bytes/offsets/leading/trailing spaces for L41–L73, the blank/CR/tab/non-ASCII censuses, the
  sums (2,073 + 32 = 2,105; the 793 = 787 + 6 output arithmetic), the dot and `def test_` counts, and
  extraction/re-comparison of every fenced block in `plans/*c3*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the
  33 lines (2,105 bytes); it was not retyped.
- No pytest run, build, benchmark or gate was executed; the version and plugin reads are static.

Only `plans/work-p5-c3-l41-73-fs-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l41-73-fs-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T22:11Z; sizes, hashes, offsets and Git states are capture-time.*
