# P5-C3-L41-73-DP-S26 — L41–73 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 41–73 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Answer:** the window is the **last 33 lines** of a 73-line file: a **2,105-byte** block at byte
offsets **3,410–5,514**, made of **2,073 content bytes = 2,073 characters** (the window is pure
ASCII) plus **32** newlines. It runs from the **last build-input hash**
(`memdio-rs/src/multichannel.rs`) through the toolchain/command block, `RUN 1`, the captured
`pytest` output with its two `pytest_asyncio` warning lines, `11 passed in 1.29s`, and the
`VERIFY SUMMARY` ending in **`C3-VERDICT=PASS`** with `exit code: 0`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no test, no build, no benchmark**; no network call.
The recorded `pytest` run was **not** re-executed.
**Capture:** **2026-12-17T21:19Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

Three files share the `c3-native-python-byte-parity` stem; only the first is the target:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **5,516 B** | **73** | **`7dbc44e7dc1d…`** | **this file**: the FINAL FREEZE s24 record with header, provenance, run and verdict |
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | 71 | `e4b223e6…` | the earlier s24-tree record listed in both manifests |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B | 30 | `30b24587…` | a shorter s24 record listed in the final manifest |
| `plans/phase5-exit-criteria.md:7` | — | — | — | criterion 3, whose proof command the file's L51 spells out |
| `phase5-results/INDEX.md:13` | — | — | — | row 3, which names `c3-native-python-byte-parity.txt` and CI logs, not this FINAL FREEZE file |

The window is inside the first file; quoting either sibling would give different bytes. No file was
created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** (`wc -c` = `stat` size) |
| Lines | **73** (`wc -l` = 73; 73 LF; L73 terminated; 0 CR) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty for it); HEAD blob `c26f0384ac698f46b40b2020ae26d190a78fc58f`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Charset | **one** non-ASCII character in the file: U+2014 on **L1** (3 bytes); the window is pure ASCII |
| Blanks | L65 and L69 — **both inside the window**; no other blank lines |
| Leading spaces | L66 = 2, L72 = 2, L73 = 2 — all inside the window |
| Trailing spaces / tabs / CR | none / none / none |
| Longest lines | 429 B (L64), 373 B (L23), 193 B (L20), 185 B (L63); the 429-B warning line is inside the window |
| Structure | L1–L53 evidence header and build provenance; L54–L61 run header/exit; L62–L68 captured output; L69 blank; L70–L73 summary |

The whole file is **5,443 content bytes = 5,441 characters + 2** (the L1 em dash) plus 73 LFs =
**5,516 B**.

## 2. L41–73, verbatim (byte-exact block)

Line numbers are 41 through 73; the block is the file's own bytes with no prefixes and no
re-wrapping. It starts at byte 3,410 and does **not** include the LF at byte 5,515 that ends L73.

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

| Part | Lines | Content |
|---|---|---|
| Build-input hash | L41 | `#     memdio-rs/src/multichannel.rs: bfa3b2f1…` — the last of the seven hashes listed under L33 |
| Versions | L42–L49 | `# Versions:` then Python, Python executable, rustc, cargo, rustup toolchain, maturin, pytest |
| Commands | L50–L52 | `# Commands to run:`, the command line, the `MEMDIO_PARITY_REQUIRE=1` environment note |
| Separator | L53 | a single `#` (1 B) |
| Run header | L54–L61 | 80-char rule, `RUN 1`, `command:`, `cwd:`, `env_extra:`, UTC start/end, `exit code: 0` |
| Captured output | L62–L68 | `stdout+stderr (verbatim, merged; complete):`, warning line 1, warning line 2, blank, warning source line, progress line, `11 passed in 1.29s` |
| Blank | L69 | 0 B |
| Summary | L70–L73 | 80-char rule, `VERIFY SUMMARY:`, `  run 1: exit code 0; output_bytes=793`, `  C3-VERDICT=PASS` |

Boundaries: L40 is the preceding build-input hash (`memdio-rs/src/lib.rs`), L41 is the last one, and
**L73 is the final line of the file** — the window has no line after it. The 33 lines are 1 hash +
8 version lines + 3 command lines + 1 separator + 8 run-header lines + 7 output lines + 1 blank +
4 summary lines.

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
**2,073 content bytes = 2,073 characters** plus **32** newlines. L73 ends at byte 5,514; its LF
sits at **5,515**, the file's last byte (hence 5,516 B). Every line has equal char and byte counts
(pure ASCII). L66, L72 and L73 carry two leading spaces each; no line has trailing whitespace.

## 5. The window in its file

| Context | Value |
|---|---|
| Criterion | L1 `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)` |
| Run count | one run, `RUN 1` at L55 |
| Test file | `tests/test_native_python_byte_parity.py` (L51, L56) |
| Tests | **11** — 11 progress dots on L67 and 11 passed on L68; the test module defines **11** `def test_` functions |
| Warning | `pytest_asyncio` `PytestDeprecationWarning`, `plugin.py:306`, two logical lines on L63–L64 plus the source statement on L66 |
| Result | L68 `11 passed in 1.29s` |
| Exit / verdict | L61 `exit code: 0`; L72 `  run 1: exit code 0; output_bytes=793`; L73 `  C3-VERDICT=PASS` |

The window includes the whole run and its verdict; unlike a mid-file window, it reaches EOF and so
can stand as the complete evidence for this run — but it still excludes the L1–L40 header,
provenance and build hashes.

## 6. What reproduces read-only

| Claim in the file | Live read-only check |
|---|---|
| L1 names criterion 3 | ✅ criterion 3 is **`plans/phase5-exit-criteria.md:7`**: `**Python/native byte parity and authority/ECC guards pass.**` with proof `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exiting 0, Local-only |
| L51 command | ✅ equals `#   ` + criterion span with `pytest` replaced by `.venv/bin/python -m pytest` (programmatic compare True) |
| L4 HEAD `64fae9be…` | ✅ full 40-hex s24 SHA; `git merge-base --is-ancestor 64fae9be… HEAD` exits 0 |
| L5 host | ✅ byte-identical to `# Host: ` + live `uname -a` |
| L6 OS | ✅ live `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| L7 `2026-12-17T07:52:14Z` | ✅ same second as the file's birth `07:52:14.895Z` |
| L43–L49 tool versions | ✅ live `Python 3.11.2`, `pytest 9.2.0`, `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, rustup active `1.85.0-x86_64-unknown-linux-gnu` overridden by the crate's `rust-toolchain.toml`; the file records `maturin 1.16.0`, `pyo3=0.29.3` and `pin=1.85.0` on L30 |
| L41 build-input hash | ✅ `sha256sum memdio-rs/src/multichannel.rs` = `bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a`, the value on L41 |
| L9 snapshot id / L10 manifest digest | ✅ final manifest is 523,936 B with SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`, captured `2026-12-17T07:51:12Z` |
| L63–L64, L66 warning | ✅ L63 and L64 equal the installed `pytest_asyncio` `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` lines after the `plugin.py:306:` prefix; L66 equals two spaces + that source statement stripped of its 8-space indent |
| L67 progress | ✅ exactly **11** dots and **62** spaces, 79 B, ending `  [100%]` |
| L68 `11 passed in 1.29s` | 🔒 record-level result, consistent with the 11 progress lines and the 11 test functions in the named file |
| L60–L61, L72–L73 | 🔒 record-level exit 0 and `C3-VERDICT=PASS`; the verdict token is byte-exact |
| Tracking | ✅ tracked at HEAD blob `c26f0384…`, clean |

## 7. Byte-exactness traps

- **This is the last 33 of 73 lines.** It starts in the middle of the build-input hash list (L41 is
  the seventh and last hash) and ends at EOF; the L1–L40 provenance is outside the window.
- **The block is 2,105 B; the file is 5,516 B.** The block excludes only the LF at byte 5,515.
- **Pure ASCII inside the window**, so bytes = chars on every line; the file's only non-ASCII byte is
  the L1 em dash outside the window.
- **L53 is a single `#` (1 B)**, a comment separator, not a blank and not a rule.
- **The two 80-char `=` rules (L54, L70)** must stay at exactly 80 characters.
- **L65 and L69 are empty lines** (0 B) and are part of the 2,073-byte content.
- **L66 has exactly two leading spaces**, and **L72/L73 exactly two**; the indentation is payload.
- **L64 is one 429-B physical line**; re-wrapping the `pytest_asyncio` warning changes bytes and
  would break the `plugin.py:306:` line pairing.
- **L67 carries 11 dots and 62 spaces**, not a shorter pad; the dot count is the test count.
- **`C3-VERDICT=PASS` is one uppercase token with no spaces around `=`**; L72's
  `output_bytes=793` is the recorded byte count, not a live value.
- **The `.so` provenance (L15–L32)** is outside this window; do not infer it from the window.

## 8. Consistency with other records

A scan of every fenced block in `plans/work-p5-c3*.md` against joined L41–L73 finds **10 prior
exact reports**, each with a 2,105-B, 33-line block identical to live L41–L73:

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
| `plans/phase5-exit-criteria.md:7` | criterion 3 | ✅ same command as L51, with the venv interpreter spelled out |
| `phase5-results/INDEX.md:13` (row 3) | `c3-native-python-byte-parity.txt` + CI logs, **PRESENT**; “must pair with c8 red leg” | ⚠️ partial/stale naming: the row does not cite this `-final-s24.txt`; it also refers to a c8 pairing requirement. INDEX-owner record, not edited here |
| Sibling `c3-native-python-byte-parity.txt` (4,562 B / 71 L) and `c3-native-python-byte-parity-s24.txt` (2,919 B / 30 L) | different documents | ✅ distinct sizes, lines and digests from the target |
| Snapshot manifests | final captured `07:51:12Z`, about 63 s **before** the file's `07:52:14.895Z` birth | ✅ the target is absent from both manifest file lists and both `tree/` copies; the final manifest lists `c3-native-python-byte-parity-s24.txt` (`30b24587…`) and `c3-native-python-byte-parity.txt` (`e4b223e6…`) instead |

No checked record gives a different text, size or digest for L41–L73; all ten prior reports
reproduce the same 2,105 bytes.

## 9. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls`, `sed -n`, `grep -n`,
  `grep -c`, `uname -a`, `rustc --version`, `cargo --version`, `rustup show active-toolchain`,
  `.venv/bin/python --version`, `.venv/bin/python -m pytest --version` (version query only),
  `git status --porcelain`, `git rev-parse`, `git cat-file`, `git merge-base --is-ancestor`,
  `git log`, plus a `.venv/bin/python` pass that split the file on `\n` (73 parts), computed
  per-line chars/bytes/offsets/leading/trailing spaces, the non-ASCII and blank censuses, the window
  arithmetic, the 11-test census, the warning-constant comparisons, the criterion-3 command compare,
  the `multichannel.rs` hash, the manifest digest and the extraction/re-comparison of every fenced
  block in `plans/work-p5-c3*.md`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live
  L41–L73 (2,105 bytes); it was not retyped.
- No `pytest`, `maturin`, build, benchmark or gate command was executed; nothing was executed on the
  host quoted inside L5.

Only `plans/work-p5-c3-l41-73-dp-s26.md` was written. No source, plan, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l41-73-dp-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T21:19Z; sizes, hashes, offsets and Git states are capture-time.*