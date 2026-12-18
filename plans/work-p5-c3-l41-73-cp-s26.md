# P5-C3-L41-73-CP-S26 — L41–73 of `c3-native-python-byte-parity-final-s24.txt`, verbatim

**Task:** quote lines 41–73 verbatim of `c3-native-python-byte-parity-final-s24.txt`.
**Answer:** the window is **33 lines**, **2,105 bytes** at byte offsets **3,410–5,514**, and it runs from the
**fifth (last) build-input hash** to the file's **last line**: the `Versions:` block, the command and
environment block, the lone `#` marker, both 80-`=` rules, the whole `RUN 1` record (command, cwd, env, UTC
start/end, exit code, verbatim pytest output) and the `VERIFY SUMMARY` verdict. It is the file's **tail**, so
it ends at the last byte of content.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no build, no pytest, no maturin, no benchmark**; no network
call. The recorded run was not re-executed and the native extension was not rebuilt.
**Capture:** **2026-12-17T20:04Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`c3-native-python-byte-parity-final-s24.txt` resolves to exactly one live path,
**`phase5-results/c3-native-python-byte-parity-final-s24.txt`**. It is the newest of **three** similarly named
criterion-3 files, and they are different documents — the names must not be shortened:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | 71 | `e4b223e60651…5711` | an earlier, different capture (older header) |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B | 30 | `30b2458797a0…5da8` | a short s24 addendum |
| **`phase5-results/c3-native-python-byte-parity-final-s24.txt`** | **5,516 B** | **73** | **`7dbc44e7dc1d…ce75`** | **this file**: the final-freeze record, 07:52:14Z (the target) |

The same bytes exist at **no** snapshot copy, and that is expected: the file was **born at
`2026-12-17T07:52:14.895Z`, 62 seconds after** `phase5-results/source-snapshot-final-s24/manifest.json` was
captured (`2026-12-17T07:51:12Z`). Neither manifest lists it and no `tree/` path carries it
(`find phase5-results/source-snapshot-*/tree -name '*c3-native*'` returns only the two siblings). By contrast
`…-s24.txt` has one final-s24 tree copy and `…parity.txt` has three copies across the two trees. The file's own
L7–L14 record that freeze (`snapshot_id`, `manifest.json sha256`, `identity_digest`, entry counts), which this
report re-verifies below. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size | **5,516 bytes** |
| Lines | **73** (`wc -l` = 73; 73 LF; final newline present, **L73 is non-empty**) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `c26f0384ac698f46b40b2020ae26d190a78fc58f`; the only commit touching it is `dfdef82` (`2026-12-17T08:28:07Z`, the s24 preservation commit) |
| birth / mtime / mode | `2026-12-17 07:52:14.895196122Z` / `2026-12-17 07:52:14.896806238Z` / `644` |
| Charset | **1** non-ASCII code point in the whole file: a single `—` U+2014 on **L1**; every other character, including all of L41–73, is ASCII |
| Blanks / tabs / CR / trailing spaces | blanks **L65 and L69** (both inside the window); 0 tabs, 0 CR, **0** lines with trailing whitespace |
| Longest line | **429 B**, L64 (the pytest-asyncio advice paragraph, inside the window) |
| Header self-description | L1—`CRITERION 3 — … (FINAL FREEZE s24)`; L7 `UTC evidence header captured: 2026-12-17T07:52:14Z`, which matches the file's birth second |

The window starts mid-list (the build-input hashes begin at L34; L41 is the fifth of the five listed at
L37–L41) and is **flush at the bottom**: L73 is the file's last line.

## 2. L41–73, verbatim (byte-exact block)

Line numbers are **41 through 73**. The block is the file's own bytes, with no line-number prefixes, no tab
separators and no re-wrapping; it is the whole tail of the file.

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

- **L41** the last `build_inputs_sha256` entry, prefixed `#     ` (hash mark + five spaces):
  `memdio-rs/src/multichannel.rs: bfa3b2f1…987a` (101 B). The four earlier hash lines (L37–L40:
  `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`) are **above** this window.
- **L42** `# Versions:` (11 B).
- **L43–L49** the seven version lines: Python (with its build date and compiler), Python executable, rustc,
  cargo, rustup active toolchain (with the `rust-toolchain.toml` override path), maturin, pytest.
- **L50** `# Commands to run:`; **L51** the exact command
  `#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`;
  **L52** the gate explanation (`MEMDIO_PARITY_REQUIRE=1`, missing `.so` fails hard).
- **L53** a **lone `#`** — one byte, the marker line that closes the header block.
- **L54** an 80-`=` rule; **L55** `RUN 1` (5 B).
- **L56–L62** the run record: absolute-path command, `cwd: /home/node/work/memdio`, `env_extra:` line,
  `UTC start: 2026-12-17T07:52:13Z`, `UTC end: 2026-12-17T07:52:14Z`, `exit code: 0`, and the
  `stdout+stderr (verbatim, merged; complete):` header.
- **L63–L64** the pytest-asyncio deprecation warning: the `plugin.py:306` message (185 B) and the long advice
  paragraph naming every scope (429 B, the file's longest line).
- **L65** blank; **L66** the warning's source echo, **2-space indented** (76 B); **L67** the progress line —
  **11 dots + 62 spaces + `[100%]` = 79 characters**; **L68** `11 passed in 1.29s` (18 B).
- **L69** blank.
- **L70** the closing 80-`=` rule; **L71** `VERIFY SUMMARY:`; **L72** `  run 1: exit code 0; output_bytes=793`;
  **L73** `  C3-VERDICT=PASS` (L72 and L73 are 2-space indented, 38 and 17 B).

Counts: **33 lines** = 2 blank (L65, L69) + 31 non-blank (1 hash, 1 `# Versions:`, 7 version lines,
3 command/gate lines, 1 lone `#`, 2 rules, `RUN 1`, 7 run-record lines, 2 warning lines, 1 source echo,
1 progress line, 1 pass summary, 3 summary lines). The run's own output is only L63–L68; L69–L73 are the
harness's verdict.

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

Span **bytes 3,410–5,514 = 2,105 bytes**. Every line in the window is ASCII, so the 33 lines carry
**2,073 bytes = 2,073 characters**, and the **32** terminators of L41–L72 give a fenced block of
content + 32 newlines = **2,105 bytes**, equal to the span. L40 ends at byte 3,408 with its LF at 3,409, so
the window's first byte is **3,410**. L73 is non-empty: it ends at 5,514 and its LF at **5,515** is the file's
last byte (5,516 B total). Indentation is 0 on 30 lines and exactly **2 spaces** on 3 lines (L66, L72, L73);
there are no tabs and no trailing whitespace anywhere in the range.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| The hash on L41, and the eight `build_inputs_sha256` digests as a set | ✅ all eight (L34–L41) equal the live files byte-for-byte: `deny.toml`, `memdio-rs/Cargo.lock`, `Cargo.toml`, `build.rs`, `rust-toolchain.toml`, `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs` recompute to exactly the recorded SHA-256 values, so L32's `source_matches_build_inputs: True` still holds; L41's own `multichannel.rs` digest is `bfa3b2f1…987a` live |
| `Versions:` block (L43–L49) | ✅ the rust toolchain pin is still `channel = "1.85.0"` in `memdio-rs/rust-toolchain.toml`, matching the recorded `rustc/cargo 1.85.0`; `pyo3 0.29` is the pinned binding in `memdio-rs/Cargo.toml`. The interpreter/pytest version lines are record-only |
| The command (L51) equals the run command (L56) modulo the interpreter path | ✅ both name `tests/test_native_python_byte_parity.py` with `-q` and the `MEMDIO_PARITY_REQUIRE=1` gate; that module still defines exactly **11** `def test_` functions |
| `11 passed in 1.29s` (L68) and 11 progress dots (L67) | ✅ 11 dots and 11 tests agree with the test module's 11 definitions; the progress line is 11 dots + 62 spaces + `[100%]` = 79 chars (no rule characters) |
| `exit code: 0` (L61) and `C3-VERDICT=PASS` (L73) | 🔒 record-only as a verdict: the run happened at `07:52:13–07:52:14Z`; **no pytest was re-run** for this task, so the exit status is quoted, not reproduced |
| `output_bytes=793` (L72) | ✅ arithmetic reproduces it exactly: the captured output L63–L68 carries 185 + 429 + 0 + 76 + 79 + 18 = **787** content bytes plus **6** newlines (one per line, trailing one included) = **793** |
| The pytest-asyncio warning text (L63–L64) and its source echo (L66) | ✅ L63 and L64 are character-identical to the same warning lines in the c4 evidence files (L16–L17 there), and L66 stripped of its indent equals the installed `pytest_asyncio/plugin.py` line 306 exactly |
| The warning's location label `plugin.py:306` (L63) | ✅ that line of the installed file is the `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` statement, i.e. the same line L66 echoes |
| Build provenance (L16–L24, above the window) | ✅ the installed `.so` still hashes to `d70bd1e9…d6a5`, is 9,188,200 B, and is timestamped `07:47:33Z`; `file` reports the recorded ELF description and BuildID `142fc95a…1da6`; `readelf -d` lists the same five `NEEDED` libraries in the same order; `nm -D -u` finds **81** undefined `Py*` symbols, matching L24 |
| Freeze identity (L8–L14, above the window) | ✅ `sha256sum` of `source-snapshot-final-s24/manifest.json` is `b3944c7e…5808` (L10), its `snapshot_id` is `p5-final-s24-20261217T075112Z-faa149c6` (L9), its `identity_digest` is `faa149c6…2e88` (L12), and its counts are 1,542 entries / 527 tracked / 1,014 untracked / 1 native `.so` / 30,602,759 B, matching L13 digit for digit |
| Recorded HEAD `64fae9b` (L4, above the window) | ✅ `64fae9be3e4e…062e` exists and is an **ancestor** of the current HEAD `e1b9066` (a 2026-12-16 commit), so the run was made on a commit that is still in this history |
| Criterion 3 fit (`plans/phase5-exit-criteria.md:7`) | 📄 record-level: criterion 3 requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` to exit 0, Local-only; the window carries that command (L51/L56), exit 0 (L61) and `C3-VERDICT=PASS` (L73). **No test was run for this task** |

## 6. Byte-exactness traps

- **The window is the file's tail.** L73 is the last line and the file ends with a single newline after it, so
  the block ends without a trailing blank and the final LF (5,515) is outside it. Adding a newline would make
  the file 5,517 B.
- **The window starts on the fifth of five hash lines.** L37–L40 (build.rs, rust-toolchain.toml, dsp.rs,
  lib.rs) are outside, so quoting “the build-input block” instead of exactly L41–L73 changes the top edge; the
  first four hashes are not quoted here.
- **L53 is a one-byte line: a lone `#`.** An “empty comment” cleanup deletes a real byte (and one earlier
  report does exactly that, see §7); two blanks (L65, L69) and this `#` are the only degenerate-length lines in
  the window.
- **The window is pure ASCII; the file is not.** The single em dash is on **L1**, outside the window, so here
  chars = bytes (2,073 each). A whole-file quote would show 5,516 B against 5,514 characters.
- **Two 80-`=` rules (L54, L70) and one 79-character progress line (L67).** The dots line is 11 dots + 62
  spaces + `[100%]`; padding it to 80 or trimming the spaces changes the recorded output.
- **L66's 2-space indent is the pytest source echo**, not layout of this record; L72 and L73 are indented by 2
  for the same visual reason. Dedenting any of them changes bytes.
- **`#     ` is hash + five spaces** on L41 (the deepest header level), while L42–L52 use `#`, `#   ` and the
  lone `#`. Harmonising the comment prefixes would rewrite thirteen lines (L41–L53).
- **L63–L64 are verbatim third-party text.** The 185-B message ends with `is unset.` and the 429-B advice line
  contains four quoted scope names in ASCII double quotes plus the phrase `"fixture-scope"`; the punctuation
  and spacing belong to the text.
- **`RUN 1` is upper-case and unpadded** (L55), and `exit code: 0`, `UTC start:`/`UTC end:` and
  `output_bytes=793` are lower-case harness field names — case is load-bearing in this record's format.
- **The path strings are absolute and exact.** L56 repeats
  `/home/node/work/memdio/.venv/bin/python` and L44 records the same interpreter; rewriting them as relative
  paths (or corrupting the directory name) changes the evidence, as one overlapping report does.
- **The window is interior at the top, flush at the bottom.** L40's LF sits at 3,409 and the window's first
  byte at 3,410; the balanced sections are L15–L41 (provenance), L42–L53 (versions/commands), L54–L73
  (run + verdict).

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c3-l37-73-cm-s26.md` (51 L) | the larger L37–73 window | ✅ its fenced block is 2,484 B and **ends with exactly** the live L41–L73 bytes (2,105 B), so the overlap is agreed byte for byte |
| `work-p5-c3-l37-73-co-s26.md` (267 L) | the same L37–73 window | ✅ 2,484 B block, also ending with exactly the live L41–L73 tail |
| `work-p5-c3-l55-73-bg-s26.md` (113 L), `-bn-s26.md` (203 L), `-by-s26.md` (33 L), `-cc-s26.md` (50 L), `-ce-s26.md` (33 L), `-ci-s26.md` (50 L) | L55–73 blocks | ✅ all six are byte-identical to live L55–L73 (1,285 B), the sub-window of this quote |
| `work-p5-c3-l55-73-bv-s26.md` (33 L) | L55–73 block | ⚠️ 1,287 B and **not** equal: its line 9 replaces `/home/node/work/memdio/.venv` with `/home/node/workStarParaPkgBody/`, corrupting the interpreter path in the warning line (live L63, inside this window) |
| `work-p5-c3-l30-54-bb-s26.md` (173 L), `-bi-s26.md` (39 L), `-bl-s26.md` (56 L), `-bt-s26.md` (39 L), `-bx-s26.md` (265 L), `-cb-s26.md` (273 L) | L30–54 blocks | ✅ each byte-identical to live L30–L54 (1,843 B), so their L41–L54 overlap agrees with this quote |
| `work-p5-c3-l30-54-cd-s26.md` (116 L) | L30–54 block | ⚠️ display-prefixed (`NN|`): 1,918 B as shown; stripping the prefixes reproduces live L30–L54 (1,843 B) exactly, so the content is right but the block is not byte-exact as displayed |
| `work-p5-c3-l21-54-bq-s26.md` (217 L) | L21–54 block | ✅ byte-identical to live L21–L54 (2,878 B) |
| `work-p5-c3-l21-54-bj-s26.md` (159 L) | L21–54 block | ⚠️ 2,877 B, one byte short: its 33rd line is empty where live L53 is the lone `#` — a line inside this window is lost |
| `work-p5-c3-l1-36-cm-s26.md` (67 L), `work-p5-c3-l1-36-co-s26.md` (50 L) | adjacent slice L1–L36 | ✅ both blocks byte-identical to live L1–L36 (3,030 B); no overlap with this window, but they confirm the bytes immediately above it |
| `work-p5-c3-l1-20-cf-s26.md` (34 L) | L1–20 block | ⚠️ outside this window: 1,351 B with CJK characters (`도`) replacing `0c` inside the `identity_digest` value (live L12), so that quote is corrupt |
| `phase5-results/INDEX.md:13` (row 3) | criterion 3 evidence = `c3-native-python-byte-parity.txt` (+ CI logs), **PRESENT** | ⚠️ observation only, no edit: the row names the **older 4,562-B** file, not this 5,516-B final-freeze record; the bytes this report quotes exist on disk and in Git |
| `plans/phase5-exit-criteria.md:7` | criterion 3 text (command, exit 0, Local-only) | ✅ the window's command, exit line and verdict match the criterion's proof |
| Snapshot and manifest | this file is absent from both manifests and all trees | ✅ expected: born `07:52:14Z`, 62 s after the final capture `07:51:12Z`; the two siblings are listed and copied |

No record gives a different size, digest or span for L41–L73 of this file. The defects found are all in other
records' text (`bv` corrupts a path, `bj` drops L53, `cd` prefixed its block, `cf` corrupts L12), never in the
bytes this report quotes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `file`, `readelf -d`,
  `nm -D -u`, `sed -n`, `grep -c`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git merge-base --is-ancestor`, `git log`, plus a `.venv/bin/python` pass that byte-split the file and both
  siblings (`split(b"\n")` → 74 parts, last empty), computed per-line chars/bytes/offsets and leading/trailing
  spaces, blank/tab/CR/non-ASCII censuses, the dot/space census of L67, the `output_bytes` arithmetic, parsed
  the final manifest for its id/digest/counts, re-hashed the eight build inputs, and re-extracted the fenced
  blocks of the overlapping c3 reports.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L41–L73
  (33 lines, 2,105 bytes, including the lone `#` on L53, both blanks and the 429-B L64); it was not
  retyped.
- No build, maturin invocation, pytest run, benchmark or gate was executed; `file`, `readelf`, `nm` and the
  hash commands only read the already-installed `.so` and source files.

Only `plans/work-p5-c3-l41-73-cp-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l41-73-cp-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:04Z; sizes, hashes, offsets and Git states are capture-time.*