# P5-C8-RED-L20-60-BT-S26 — L20–60 of `c8-red-leg-scratch-venv.txt`, verbatim

**Task:** quote lines 20–60 verbatim of `c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command; no benchmark, build or test; no network call, and **no pytest run** — the red leg
was not re-executed.
**Capture:** **2026-12-17T18:30Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name has no root-level file; the **worktree** file is
**`phase5-results/c8-red-leg-scratch-venv.txt`** (the criterion-8 red-leg record). `find` returns four paths: the
worktree file plus three snapshot copies (`source-snapshot-final-s24/tree/…`, `source-snapshot-s24/tree/…`, and
the nested stable copy inside final-s24), and **all three copies are byte-identical** to it (`cmp`). Both manifests
list the path — stable-s24 (691 entries) once, final-s24 (1,542 entries) twice (worktree path + nested stable
copy) — each at 35,134 B / `c2c29cfb…`. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | **35,134 bytes** |
| Lines | **634** (634 LF, 0 CR, final `\n` present — `split(b"\n")` gives 635 parts with an empty tail) |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| birth / mtime / mode | `2026-12-16 18:48:21.578136201Z` / `2026-12-17 03:45:28.117095023Z` / `644` |
| Tabs / CR | 0 / 0 |
| Non-ASCII (whole file) | **9** code points on 6 lines: `—` U+2014 on L2, L56, L111, L425, L440 and twice on L451 (7 total), plus `·` U+00B7 twice on L19 |
| Non-ASCII in L20–L60 | exactly **1** code point: the `—` U+2014 on **L56** |

So the window is *almost* pure ASCII: only L56 differs between chars and bytes (68 chars / 70 bytes). L19's two
middle dots sit one line **above** the window; L20–L55 and L57–L60 are pure ASCII.

## 2. L20–60, verbatim (byte-exact block)

```
Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)
Source hashes (repo == scratch copy):
  tests/_parity_native.py                 sha256 01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa
  tests/test_native_python_byte_parity.py sha256 1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379
  memdio/core/ecc.py                      sha256 a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf
  pyproject.toml                          sha256 67d66590680aac0066e66882839460d1cb48f7de6976305a66ab6fac41887b4a
Python                  : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]
Interpreter             : /tmp/opencode/p5-c8-rerun-venv/bin/python
pytest                  : 9.2.0
numpy                   : 2.4.6
reedsolo                : 1.7.0

================================================================================
ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)
================================================================================
cwd: /tmp/opencode/p5-c8-rerun-repo
sys.executable: /tmp/opencode/p5-c8-rerun-venv/bin/python
sys.prefix: /tmp/opencode/p5-c8-rerun-venv
sys.path:
  [0] 
  [1] /usr/lib/python311.zip
  [2] /usr/lib/python3.11
  [3] /usr/lib/python3.11/lib-dynload
  [4] /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages
repo-.venv/target-wheels entries on sys.path: []
PYTHONPATH: None
VIRTUAL_ENV: None
HOME: /tmp/opencode/p5-c8-rerun-home
PYTHONNOUSERSITE: 1
importlib.util.find_spec('memdio_rs_native') -> None
tests._parity_native.find_extension() -> None
load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
locator-probe assertions: PASS
# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)

================================================================================
RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5
MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired
================================================================================
E                                                                        [100%]
==================================== ERRORS ====================================
```

Line map — the window starts on the **last line of the host/source/versions block** and runs to the ERRORS banner
that opens the captured pytest error:

- **L20** `Working tree at capture : …` — the pre-existing dirty-file note (capture-time state).
- **L21** `Source hashes (repo == scratch copy):` heading.
- **L22–L25** the four source hashes, one per line, in the `path … sha256 <64 hex>` shape.
- **L26–L30** the tool versions: `Python` (with the interpreter's own build string), `Interpreter`, `pytest`,
  `numpy`, `reedsolo`.
- **L31** empty line; **L32/L34** 80-`=` rules around **L33**, the isolation/locator-probe heading.
- **L35–L37** `cwd`, `sys.executable`, `sys.prefix` of the scratch run.
- **L38** `sys.path:`; **L39–L43** its five entries, including the **empty entry `[0]`**.
- **L44–L48** the isolation assertions: no repo `.venv`/`target-wheels` entries, `PYTHONPATH: None`,
  `VIRTUAL_ENV: None`, `HOME: /tmp/opencode/p5-c8-rerun-home`, `PYTHONNOUSERSITE: 1`.
- **L49–L50** the two negative locator results (`find_spec(...) -> None`, `find_extension() -> None`).
- **L51** the raised `NativeExtensionRequired` message.
- **L52–L53** the probe verdict `locator-probe assertions: PASS` and its `# locator_probe_rc=0 (…)` comment line.
- **L54** empty line; **L55/L58** 80-`=` rules around **L56–L57**, the `RED LEG A` heading and its expectation.
- **L59** the single `E` pytest progress line; **L60** the `ERRORS` banner (36 `=`, ` ERRORS `, 36 `=`).

The window ends at the banner; **L61** (`___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________`)
opens the traceback and is outside the quote.

## 3. Per-line measurements (L20–L60)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L20 | 206 | 206 | 2,145–2,350 | 0 | 0 |
| L21 | 37 | 37 | 2,352–2,388 | 0 | 0 |
| L22 | 113 | 113 | 2,390–2,502 | 2 | 0 |
| L23 | 113 | 113 | 2,504–2,616 | 2 | 0 |
| L24 | 113 | 113 | 2,618–2,730 | 2 | 0 |
| L25 | 113 | 113 | 2,732–2,844 | 2 | 0 |
| L26 | 75 | 75 | 2,846–2,920 | 0 | 0 |
| L27 | 67 | 67 | 2,922–2,988 | 0 | 0 |
| L28 | 31 | 31 | 2,990–3,020 | 0 | 0 |
| L29 | 31 | 31 | 3,022–3,052 | 0 | 0 |
| L30 | 31 | 31 | 3,054–3,084 | 0 | 0 |
| L31 | 0 | 0 | 3,086–3,086 | 0 | 0 |
| L32 | 80 | 80 | 3,087–3,166 | 0 | 0 |
| L33 | 87 | 87 | 3,168–3,254 | 0 | 0 |
| L34 | 80 | 80 | 3,256–3,335 | 0 | 0 |
| L35 | 35 | 35 | 3,337–3,371 | 0 | 0 |
| L36 | 57 | 57 | 3,373–3,429 | 0 | 0 |
| L37 | 42 | 42 | 3,431–3,472 | 0 | 0 |
| L38 | 9 | 9 | 3,474–3,482 | 0 | 0 |
| L39 | 6 | 6 | 3,484–3,489 | 2 | 1 |
| L40 | 28 | 28 | 3,491–3,518 | 2 | 0 |
| L41 | 25 | 25 | 3,520–3,544 | 2 | 0 |
| L42 | 37 | 37 | 3,546–3,582 | 2 | 0 |
| L43 | 65 | 65 | 3,584–3,648 | 2 | 0 |
| L44 | 48 | 48 | 3,650–3,697 | 0 | 0 |
| L45 | 16 | 16 | 3,699–3,714 | 0 | 0 |
| L46 | 17 | 17 | 3,716–3,732 | 0 | 0 |
| L47 | 36 | 36 | 3,734–3,769 | 0 | 0 |
| L48 | 19 | 19 | 3,771–3,789 | 0 | 0 |
| L49 | 52 | 52 | 3,791–3,842 | 0 | 0 |
| L50 | 45 | 45 | 3,844–3,888 | 0 | 0 |
| L51 | 178 | 178 | 3,890–4,067 | 0 | 0 |
| L52 | 30 | 30 | 4,069–4,098 | 0 | 0 |
| L53 | 169 | 169 | 4,100–4,268 | 0 | 0 |
| L54 | 0 | 0 | 4,270–4,270 | 0 | 0 |
| L55 | 80 | 80 | 4,271–4,350 | 0 | 0 |
| L56 | 68 | 70 | 4,352–4,421 | 0 | 0 |
| L57 | 99 | 99 | 4,423–4,521 | 0 | 0 |
| L58 | 80 | 80 | 4,523–4,602 | 0 | 0 |
| L59 | 79 | 79 | 4,604–4,682 | 0 | 0 |
| L60 | 80 | 80 | 4,684–4,763 | 0 | 0 |

Span **bytes 2,145–4,763 = 2,619 bytes** (the forty-one lines joined by forty newlines); the L60-terminating
newline is byte **4,764**, and L61 begins at byte 4,765. The window is **2,579 content bytes + 40 newline
bytes = 2,619 bytes**, and **2,577 characters** because L56's em dash costs two extra bytes. **L39 is the
only line in the window with trailing whitespace** (a single space: it ends `[0] `), **L31 and L54 are the only
empty lines**, and leading indentation exists only on the four hash lines (L22–L25, two spaces) and the five
`sys.path` entries (L39–L43, two spaces).

## 4. Byte-exactness traps

- **L39 ends in a space** — `  [0] ` — because the first `sys.path` entry is the empty string. It is the window's
  only trailing whitespace; trimming it changes the byte count and misrepresents the path list.
- **L22–L25 are column-aligned by hand**: after the two-space indent the path field is padded to **40 columns**, so
  `sha256` starts at column 42 on all four lines and every line is exactly **113 bytes**. `tests/test_native_python_byte_parity.py`
  is 39 characters and therefore gets **one** space; `pyproject.toml` gets 26. Tab-ifying or re-padding breaks the
  block.
- **L20 uses a space before the colon** (`Working tree at capture : …`) while the labels on L26–L30 are padded to a
  **24-character field** and then given `: ` (`Python` + 18 spaces, `Interpreter` + 13, `pytest` + 18, `numpy` + 19,
  `reedsolo` + 16). The two alignment styles sit next to each other and must not be normalised.
- **L26 contains a double space**: `Oct  7 2026` inside `3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`.
- **L31 and L54 are completely empty** and are the only blanks; L32/L34/L55/L58 are 80-byte `=` rules, not blanks.
- **L56 holds the window's only non-ASCII code point**: `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5`
  is 68 characters but **70 bytes**. Reducing the em dash to `-` changes both the bytes and the offset of every
  later line.
- **L59 is 1 `E` + 72 spaces + `[100%]`** (79 bytes). The error marker is a single letter and the padding is
  **72** spaces — a different width from the 62-space progress padding in the c3 record; both are pytest output.
- **L60 is not a plain rule**: `==================================== ERRORS ====================================` is
  36 `=` + ` ERRORS ` + 36 `=` = 80 bytes, whereas L32/L34/L55/L58 are 80 `=` and nothing else.
- **L49/L50 embed single quotes and an arrow**: `importlib.util.find_spec('memdio_rs_native') -> None` and
  `tests._parity_native.find_extension() -> None`. The `-> None` is the *result*, not a return annotation.
- **L51 is 178 bytes of prose with quotes and a semicolon**: `load_native() raised NativeExtensionRequired: compiled
  memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified`.
- **L53 is a comment line inside the output**: it starts `# locator_probe_rc=0 (` and carries the four assertions in
  parentheses; it is not a heading and its `#` is one character of content.
- **L57 packs three facts with semicolons**: `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup
  error + NativeExtensionRequired` — the `+` joins two expected outcomes.
- **The recorded scratch paths are `/tmp/...`** (`/tmp/opencode/p5-c8-rerun-{venv,repo,home}` on L27, L35–L37,
  L43, L47): they are capture-time locations, and at this capture **none of the three directories still exists** —
  the quote must not be "updated" to a live path.

## 5. What the window asserts, and which parts reproduce read-only

The window is the **negative-control half** of the criterion-8 evidence: it proves the scratch environment had no
native extension available before the red leg was expected to fail.

| Claim (line) | Live read-only check |
|---|---|
| Four source hashes (L22–L25) — `tests/_parity_native.py 01aacb2c…`, `tests/test_native_python_byte_parity.py 1b7c3a75…`, `memdio/core/ecc.py a13ee10e…`, `pyproject.toml 67d66590…` | ✅ **all four reproduce exactly** against the live worktree files (`sha256sum`), so the working-tree sources have not drifted since capture — the "repo == scratch copy" heading still holds for these four inputs |
| `pytest 9.2.0`, `numpy 2.4.6`, `reedsolo 1.7.0`, `Python 3.11.2` (L26–L30) | recorded values; the scratch venv is gone (next row), so they cannot be re-queried — the paired c3 record independently shows `Python 3.11.2` and `pytest` on the same host |
| Scratch paths `/tmp/opencode/p5-c8-rerun-{venv,repo,home}` and the empty `sys.path[0]` (L35–L43) | ⚠️ the three directories **no longer exist** (tmp was cleared); the recorded listing cannot be re-inspected and is quoted as historical evidence only |
| `find_spec(...) -> None`, `find_extension() -> None`, `load_native()` raised, `locator-probe assertions: PASS`, `# locator_probe_rc=0` (L49–L53) | recorded assertions; **not re-executed** (that would mean building/importing the extension). Their internal consistency is what is checked here: a `None` spec, a `None` locator and a raised `NativeExtensionRequired` are exactly the three conditions L53 lists |
| `E` progress line and `ERRORS` banner (L59–L60) | ✅ the arithmetic is exact: 1 + 72 + 6 = 79 bytes on L59, and 36 + 8 + 36 = 80 on L60 — consistent with a **setup error**, not a test assertion failure |
| `Expected pytest setup error + NativeExtensionRequired` (L57) | matches the next line's banner (`ERROR at setup of test_zlib_stream_c0_c5`, L61, just outside the window) |

So the *inputs* of the run (four source hashes) still verify byte-for-byte, while the *environment* that produced
the output no longer exists. The recorded non-zero outcome is the file's statement; it was not re-run.

## 6. What the window is (and what it is not)

It is the **isolation proof plus the start of the red leg**: the working-tree note, the four source hashes, the
tool versions, the scratch `sys.path` and environment, the two locator negatives, the raised
`NativeExtensionRequired`, the probe's PASS/rc=0 line, and the `RED LEG A` heading with its expectation, down to
the single `E` line and the `ERRORS` banner.

It is **not** the traceback (L61 ff.) or the recorded red-leg result. Those sit below the window: the
`ERROR at setup` heading (L61), the traceback excerpt, the `NativeExtensionRequired` message in pytest's own
framing, and the final `1 error …`/exit-status lines that the later windows quote (e.g.
`work-p5-c8-red-l61-120-bj-s26.md` and its siblings). It is also **not** the file's header: L1–L19 (title,
`#UTC` stamp, the four `CMD` lines, the scratch-venv setup block, host OS and the `Repository … HEAD 64fae9b`
line) sit above L20, and L19 is the last line before the window.

Criterion 8 itself is `plans/phase5-exit-criteria.md:12` (**Local-only**): run the parity test with
`MEMDIO_PARITY_REQUIRE=1` in a scratch venv **without** the built wheel, require a **nonzero** exit, and keep the
result alongside the successful native run (the c3 record). This window documents the "without the wheel" half;
the exit status itself is recorded further down the same file.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c8-red-l20-60-bm-s26.md` | the same 41 lines quoted in a `text` fence | ✅ byte-for-byte the same content (that report carries no measurements; this one measures the window) |
| `work-p5-c8-red-l1-20-bk-s26.md:92–97` | L20 = 206 B at 2,145–2,350; L1–L20 = 2,351 B at 0–2,350; three typographic code points in that window | ✅ identical; this window therefore starts exactly on L20's first byte (2,145) and shares that line |
| `work-p5-c8-red-l1-20-br-s26.md` | the same 20 lines | ✅ same content |
| `work-p5-c8-red-l1-19-bh-s26.md`, `-bl-s26.md`, `-bq-s26.md` | L1–L19 quotes (header only) | ✅ non-overlapping window; L20 here is the first line after them |
| `work-p5-c8-red-l40-80-be-s26.md`, `-l1-40-bc-s26.md` | overlapping quotes | ✅ same lines at the overlap |
| `work-p5-c8-red-l61-120-bj-s26.md:118,179` | L61 = 4,765–4,844; L61–L120 = 3,211 B at 4,765–7,975 | ✅ consistent: this window ends at L60 byte 4,763, the L60 newline is 4,764, and L61 starts at 4,765 |
| `work-p5-c8-red-l61-120-bo-s26.md`, `-bs-s26.md` | further L61–L120 quotes | ✅ same tail boundary |
| `review-work-p5-c8-approval-status-s26.md:10` | 35,134 B / 634 lines / sha `c2c29cfb…` / mtime 03:45:28 / tracked-clean | ✅ |
| `review-work-p5-c8-evidence-exist-s26.md:7` | corrects the size to **35,134** bytes (not 35,840) | ✅ 35,134 confirmed |
| `review-work-p5-c8-evidence-header-s26.md:16`, `header-order-s26.md:9` | 634 lines / 35,134 B / same sha | ✅ |
| `review-work-p5-c8-evidence-sha-s26.md:12` | 35,134 B / 634 lines / sha / mode 0644 / `dfdef82` | ✅ |
| `review-work-p5-c8-files-s26.md:10` | 35,134 B, same sha, match | ✅ |
| both manifests (691 / 1,542) | 35,134 B / `c2c29cfb…`; final-s24 lists the nested stable copy too | ✅ both entries, copies byte-identical |
| `phase5-results/INDEX.md:18` (row 8) | `PRESENT`, "Native-import failure AND exit ≠ 0", "paired with c3 as the plan requires", "Proper evidence header" | ✅ consistent with the live file (no stale claim found in this row) |

No record states a different size, line count or hash for this path.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `sed -n`, `grep -n`,
  `git status --porcelain`, `git rev-parse HEAD:<path>`, `git ls-files --error-unmatch`, `git log -1`, plus
  `hashlib` re-hashing, byte splitting (`split(b"\n")` → 635 parts), offset arithmetic, run-length counts of spaces
  (L39's trailing space, L59's 72 spaces, L60's two 36-`=` runs), a per-line codepoint census, a JSON manifest
  lookup, `ls -d` on the three recorded `/tmp` scratch paths, and `sha256sum` of the four live source files, with
  `.venv/bin/python` and coreutils.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L20–L60
  (2,619 bytes, including L39's trailing space, the four 113-byte hash lines, the two empty lines, the five
  80-`=` rules, the em dash on L56 and the 72-space `E` line); it was not retyped.
- No test, build, benchmark or gate was run; the red leg and the locator probe were **not** re-executed and no
  native extension was built or imported.

Only `plans/work-p5-c8-red-l20-60-bt-s26.md` was written. No source, plan, review, decision or evidence file was
edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l20-60-bt-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T18:30Z; sizes, hashes, offsets and Git states are capture-time.*