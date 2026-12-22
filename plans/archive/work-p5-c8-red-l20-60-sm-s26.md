# P5-C8-RED-L20-60-SM-S26 — lines 20–60 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** quote lines 20–60 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded locator probe and red-leg pytest run were **not** re-executed
and no scratch venv was created.
**Capture:** 2026-12-18T05:49Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c8 :N` = `phase5-results/c8-red-leg-scratch-venv.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 bytes**, tracked and clean (blob
`5e45c44f2c664b5afca1fd8f844e19792a9e8a16`), SHA-256
`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`. It is the criterion-8 red-leg record from a scratch venv with no native wheel.

Lines 20–60 are a **middle window** covering the tail of the header and the whole isolation/locator
probe: the working-tree note (L20), the four source hashes (L22–L25), the version lines (L26–L30),
the `ISOLATION / LOCATOR PROBE` banner (L32–L34), the `sys.path` census (L35–L43), the environment
and locator assertions (L44–L53), then the full `RED LEG A` banner (L55–L58), the first progress
line (L59) and the `ERRORS` rule (L60). The header above L20 and the RED LEG A traceback below L60 are
**outside** the window.

As a block the 41 lines are **2,619 bytes** at offsets **2,145–4,763**: **2,579 content bytes =
2,577 characters** plus **2** bytes of multi-byte excess from the single U+2014 em dash on L56, plus
**40** newlines. The newline after L60 (offset 4,764) is outside the block.

Traps preserved: **two empty lines** (L31, L54), **one line with a trailing space** (L39, the `[0] `
entry), **2-space indents** on L22–L25 and L39–L43, **one non-ASCII character** (L56) and
**three long lines** (L20 206 B, L51 178 B, L53 169 B). No tabs and no CR bytes.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | 35,134 B |
| Lines | 634 (`wc -l` = 634; final newline present; no CR) |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob at `HEAD` | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 03:45:28.117095023Z` |
| Snapshot | `manifest` entry: 35,134 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`c2c29cfbe7b8…`, 35,134 B): worktree, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L20–L60 (middle window, 41 lines) |
| Byte offsets in file | 2,145–4,763 inclusive |
| Block bytes | **2,619** |
| Content bytes | 2,579 |
| Characters | 2,617 (2,577 content + 40 newlines) |
| Multi-byte excess | +2 (one U+2014 on L56) |
| Newlines inside block | 40 |
| Check | 2,577 + 2 + 40 = 2,619 ✅ |
| File bytes | 35,134, of which this window is 2,619 |

## 4. Per-line account (41 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L20 | 206 | 206 | 2,145–2,350 | long line |
| L21 | 37 | 37 | 2,352–2,388 | — |
| L22 | 113 | 113 | 2,390–2,502 | 2-space indent |
| L23 | 113 | 113 | 2,504–2,616 | 2-space indent |
| L24 | 113 | 113 | 2,618–2,730 | 2-space indent |
| L25 | 113 | 113 | 2,732–2,844 | 2-space indent |
| L26 | 75 | 75 | 2,846–2,920 | — |
| L27 | 67 | 67 | 2,922–2,988 | — |
| L28 | 31 | 31 | 2,990–3,020 | — |
| L29 | 31 | 31 | 3,022–3,052 | — |
| L30 | 31 | 31 | 3,054–3,084 | — |
| L31 | 0 | 0 | 3,086–3,085 | empty |
| L32 | 80 | 80 | 3,087–3,166 | — |
| L33 | 87 | 87 | 3,168–3,254 | — |
| L34 | 80 | 80 | 3,256–3,335 | — |
| L35 | 35 | 35 | 3,337–3,371 | — |
| L36 | 57 | 57 | 3,373–3,429 | — |
| L37 | 42 | 42 | 3,431–3,472 | — |
| L38 | 9 | 9 | 3,474–3,482 | — |
| L39 | 6 | 6 | 3,484–3,489 | 2-space indent, trailing space |
| L40 | 28 | 28 | 3,491–3,518 | 2-space indent |
| L41 | 25 | 25 | 3,520–3,544 | 2-space indent |
| L42 | 37 | 37 | 3,546–3,582 | 2-space indent |
| L43 | 65 | 65 | 3,584–3,648 | 2-space indent |
| L44 | 48 | 48 | 3,650–3,697 | — |
| L45 | 16 | 16 | 3,699–3,714 | — |
| L46 | 17 | 17 | 3,716–3,732 | — |
| L47 | 36 | 36 | 3,734–3,769 | — |
| L48 | 19 | 19 | 3,771–3,789 | — |
| L49 | 52 | 52 | 3,791–3,842 | — |
| L50 | 45 | 45 | 3,844–3,888 | — |
| L51 | 178 | 178 | 3,890–4,067 | long line |
| L52 | 30 | 30 | 4,069–4,098 | — |
| L53 | 169 | 169 | 4,100–4,268 | long line |
| L54 | 0 | 0 | 4,270–4,269 | empty |
| L55 | 80 | 80 | 4,271–4,350 | — |
| L56 | 68 | 70 | 4,352–4,421 | non-ASCII |
| L57 | 99 | 99 | 4,423–4,521 | — |
| L58 | 80 | 80 | 4,523–4,602 | — |
| L59 | 79 | 79 | 4,604–4,682 | — |
| L60 | 80 | 80 | 4,684–4,763 | — |

Offsets tile the block exactly; each empty line has an end offset one below its start.

## 5. Verbatim block (L20–L60, no prefixes)

```text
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

## 6. Content walkthrough

- **L20** — `Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py;
  M tests/test_native_python_byte_parity.py …` (206 B, the window's longest line).
- **L21–L25** — `Source hashes (repo == scratch copy):` and four `sha256` lines for
  `tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`, `memdio/core/ecc.py` and
  `pyproject.toml`.
- **L26–L30** — `Python 3.11.2`, the scratch interpreter path
  `/tmp/opencode/p5-c8-rerun-venv/bin/python`, `pytest 9.2.0`, `numpy 2.4.6`, `reedsolo 1.7.0`.
- **L31** — empty; **L32–L34** — the `ISOLATION / LOCATOR PROBE (falling back to the actual
  locator; no native wheel present)` banner between two rules.
- **L35–L38** — `cwd`, `sys.executable`, `sys.prefix` (all the scratch copy and venv) and the
  `sys.path:` header.
- **L39–L43** — the five `sys.path` entries, `[0]` being an empty entry with a trailing space,
  then `/usr/lib/python311.zip`, `/usr/lib/python3.11`, its `lib-dynload`, and the scratch
  `site-packages`.
- **L44–L52** — the isolation assertions: no repo `.venv`/target-wheels on `sys.path` (L44),
  `PYTHONPATH: None` (L45), `VIRTUAL_ENV: None` (L46), scratch `HOME` (L47),
  `PYTHONNOUSERSITE: 1` (L48), `find_spec('memdio_rs_native') -> None` (L49),
  `find_extension() -> None` (L50), the `load_native() raised NativeExtensionRequired …` message
  (L51, 178 B) and `locator-probe assertions: PASS` (L52).
- **L53–L54** — `# locator_probe_rc=0 …` (169 B) and a blank line.
- **L55–L58** — the full `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST:
  test_zlib_stream_c0_c5` banner (L56, the em-dash line), the `MEMDIO_PARITY_REQUIRE=1; native wheel
  absent; expected pytest setup error + NativeExtensionRequired` line, between two rules.
- **L59–L60** — the `E … [100%]` progress line and the `ERRORS` rule; the per-test error
  underline is L61 and lies outside the window.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :12` (criterion 8) | run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result | ✅ the window carries the isolation that makes the leg meaningful: scratch venv interpreter (L27, L36–L37, L43), no repo `.venv` or target-wheels on `sys.path` (L44), `find_spec` and `find_extension` both `None` (L49–L50) and `load_native()` raising `NativeExtensionRequired` (L51). The exit code and the RED LEG A verdict lines are later in the file, outside this window |
| `INDEX :18` (row 8) | `c8-red-leg-scratch-venv.txt`, **PRESENT**; native-import failure AND exit ≠ 0; paired with c3; proper evidence header | ✅ the native-import failure half is visible here (L51); the exit code, the c3 pairing and the rest of the header are outside L20–L60 and are not re-scored |
| `manifest` | snapshot membership | ✅ entry present: 35,134 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| scratch paths quoted at L16, L27, L36–L37, L43, L47 | the scratch copy/venv/home | not resolved here — quoted as recorded; creating or inspecting such a scratch tree is outside this read-only task |
| `decisions.md` | any C8 ruling | ✅ case-insensitive scans for `criterion 8`, the word `c8` and `red leg` all return 0 hits; no C8 decision is recorded under those terms (bounded keyword claim) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c8-red-l20-60-*.md` (32 files excluding this one) finds
**31 exact byte-identical reproductions** of the 2,619-byte block, **0 display-prefixed**
reproductions and **1** file with no whole-window fenced block (`work-p5-c8-red-l20-60-mv-s26.md`). All
31 exact copies agree with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c8-red-l20-60-sm-s26.md`. No file other than this report was created,
edited or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`). No
cargo, maturin, pytest, scratch-venv or benchmark command was executed; the recorded probe was quoted,
not repeated. The only side effect is a best-effort `memdio encode` attempt for session memory (reported
in the task summary, not treated as evidence).
