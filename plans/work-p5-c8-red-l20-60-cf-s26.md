# P5-C8-RED-L20-60-CF-S26 — L20–60 of `c8-red-leg-scratch-venv.txt`, verbatim

**Task:** quote lines 20–60 verbatim of `c8-red-leg-scratch-venv.txt`. The window covers the scratch-venv capture
metadata, the four source hashes, the interpreter/package versions, the whole **ISOLATION / LOCATOR PROBE** block,
and the opening of **RED LEG A** up to pytest's `ERRORS` rule.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command; no build, no test, **no pytest, no venv creation**, no benchmark; no network call.
**Capture:** **2026-12-17T19:28Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned basename resolves to exactly one live path, **`phase5-results/c8-red-leg-scratch-venv.txt`**. There is
no second file with a similar name; the many `plans/work-p5-c8-red-*` and `plans/review-work-p5-c8-*` files are
reports about this artifact. The same bytes exist at **three** snapshot copies, all verified with `cmp` and
`sha256sum` at **35,134 B / `c2c29cfb…`**:

- `phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`.

Both manifests list the path at 35,134 B / `c2c29cfb…` (stable-s24 captured `04:34:00Z`: 691 entries; final-s24
captured `07:51:12Z`: 1,542 entries, which also lists the nested stable copy). The file was last written
`2026-12-17 03:45:28Z`, i.e. **before** both captures, so unlike the post-snapshot `*-final-s24` records it is fully
covered by both. No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | **35,134 bytes** |
| Lines | **634** (`wc -l` = 634; 634 LF; the file ends with an **empty L634**, so its last bytes are `\n\n`) |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| birth / mtime / mode | `2026-12-16 18:48:21.578136201Z` / `2026-12-17 03:45:28.117095023Z` / `644` |
| Tabs / CR | 0 / 0 (plain LF) |
| Non-ASCII | **9** code points on **7** lines: `—` U+2014 on L2, **L56**, L111, L425, L440 and twice on L451 (7 total); `·` U+00B7 twice on **L19** |
| Non-ASCII inside L20–L60 | exactly **1** code point: the em dash on **L56** (so the window is 2,577 characters but 2,579 bytes) |
| Empty lines | **68**, including **L31** and **L54** inside the window and the final empty L634 |
| Trailing whitespace | **49** lines file-wide, and **exactly one inside the window: L39** (`  [0] ` + one space) |
| Longest line | **597 B**, L478 |
| Format | plain text evidence record for criterion 8: header fields, source hashes, versions, then separator-delimited probe and red/green/negative legs with a leading `# ` on the record's own annotations |

The capture is a *rerun* in a throwaway environment: L16 (just above the window) names the scratch repo copy
`/tmp/opencode/p5-c8-rerun-repo`, and L27/L36/L37 name the throwaway interpreter
`/tmp/opencode/p5-c8-rerun-venv/bin/python`. **None of those three scratch paths exists any more** (`ls -d` returns
“No such file or directory” for the venv, the repo copy and the `HOME`), so the window records a run whose
environment has since been discarded — the file is the surviving evidence.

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

## 3. Line map

- **L20** `Working tree at capture :` — names the three files that were dirty *at capture time*:
  `M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py`, flagged as
  “pre-existing uncommitted state”.
- **L21** `Source hashes (repo == scratch copy):` (its colon sits at column 36 — no padding).
- **L22–L25** four `  <name> sha256 <64 hex>` lines with the name column padded to **40** characters, so `sha256`
  starts at 0-based index 42 on all four: `tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`,
  `memdio/core/ecc.py`, `pyproject.toml`.
- **L26–L30** `Python` / `Interpreter` / `pytest` / `numpy` / `reedsolo`, each label padded so the colon is at column
  24: `3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`, the scratch interpreter path, `9.2.0`, `2.4.6`, `1.7.0`.
- **L31** empty line.
- **L32** 80-`=` rule; **L33** `ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel
  present)`; **L34** 80-`=` rule.
- **L35–L38** `cwd:` / `sys.executable:` / `sys.prefix:` / `sys.path:` — note these are **unpadded** `label: value`
  lines (colon at columns 3, 14, 10, 8), unlike L18–L20/L26–L30.
- **L39–L43** the five `sys.path` entries, 2-space indented: `  [0] ` (**empty entry = the interpreter's cwd**,
  hence the trailing space), then `/usr/lib/python311.zip`, `/usr/lib/python3.11`, `/usr/lib/python3.11/lib-dynload`,
  `/tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages`.
- **L44** `repo-.venv/target-wheels entries on sys.path: []` (unpadded; colon at column 44).
- **L45–L48** `PYTHONPATH: None`, `VIRTUAL_ENV: None`, `HOME: /tmp/opencode/p5-c8-rerun-home`,
  `PYTHONNOUSERSITE: 1`.
- **L49** `importlib.util.find_spec('memdio_rs_native') -> None`.
- **L50** `tests._parity_native.find_extension() -> None`.
- **L51** `load_native() raised NativeExtensionRequired: ` followed by the exact exception text (see §5).
- **L52** `locator-probe assertions: PASS`.
- **L53** a `# ` record annotation: `# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path;
  importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)`.
- **L54** empty line; **L55** 80-`=` rule.
- **L56** `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5` — the window's only non-ASCII line.
- **L57** `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired`.
- **L58** 80-`=` rule.
- **L59** pytest's progress line `E` + 72 spaces + `[100%]` = **79** characters (one short of 80).
- **L60** the 80-character `==================================== ERRORS ====================================` rule (72 `=`, 8
  for ` ERRORS `).

The window **stops at that rule**: L61 is the heading `___________________ ERROR at setup of test_zlib_stream_c0_c5
___________________`, and L62–L106 give the fixture traceback, ending `1 warning, 1 error in 0.24s` (L106) and
`# exit: 1 (red_single_rc=1; nonzero as required)` (L107) — all *outside* the quoted range.

## 4. Per-line measurements (L20–L60)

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

Span **bytes 2,145–4,763 = 2,619 bytes**. Its 2,579 content bytes are **2,577** characters with one
em dash (L56, +2 bytes); the 40 line terminators bring the total to 2,619. L60 is non-empty, so the fenced block
(41 lines joined by 40 newlines) is also **2,619 bytes / 2,617 characters**; L60's LF is byte **4,764** and L61
starts at byte **4,765**. Indentation is 0 on 32 lines and exactly 2 spaces on 9 lines (the four hash lines L22–L25
and the five `sys.path` entries L39–L43) — there are no tabs anywhere in the file.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| Four source hashes, “repo == scratch copy” (L22–L25) | ✅ all four reproduce **exactly** today: `tests/_parity_native.py` `01aacb2c…9baaa`, `tests/test_native_python_byte_parity.py` `1b7c3a75…e8205379`, `memdio/core/ecc.py` `a13ee10e…7bcddf`, `pyproject.toml` `67d66590…8787b4a` — the recorded bytes became the committed content (`dfdef82`, 2026-12-17T08:28:07Z), while at capture time (03:45Z) L20 records them as modified-but-uncommitted |
| Interpreter and package versions (L26–L30) | ✅ the repository `.venv` reports `Python 3.11.2`, `pytest 9.2.0`, `numpy 2.4.6`, `reedsolo 1.7.0` — identical to the scratch venv's recorded values |
| `repo-.venv/target-wheels entries on sys.path: []`, `find_spec(…) -> None`, `find_extension() -> None` (L39–L50) | 🔒 record-only: the scratch venv is deleted, and in the *repository* `.venv` the extension **is** installed, so this isolation state cannot be re-created without rebuilding the throwaway environment (which this read-only task must not do) |
| `load_native() raised NativeExtensionRequired: …` (L51) | ✅ the text after the prefix is the concatenation of the two source string literals at `tests/_parity_native.py:193–194` (`"compiled memdio_rs_native extension not found (run 'maturin build' in "` + `"memdio-rs or pip install the wheel); parity cannot be verified"`) — byte-for-byte the same sentence |
| `RED LEG A … test_zlib_stream_c0_c5` (L56) | ✅ the test exists: `tests/test_native_python_byte_parity.py:247` `def test_zlib_stream_c0_c5(rust):` — a module-scoped `rust` fixture is exactly why pytest reports an **error at setup**, not a collection error |
| `MEMDIO_PARITY_REQUIRE=1` gate (L57) | ✅ the gate is implemented in `tests/_parity_native.py` (`PARITY_REQUIRE_ENV = "MEMDIO_PARITY_REQUIRE"`, L67; skip-vs-fail documented at L15), so the env var makes the missing extension a hard failure |
| `locator-probe assertions: PASS`, `locator_probe_rc=0` (L52–L53) | 🔒 record-only (same deleted scratch environment); the assertions are internal to the probe script |
| The empty `sys.path[0]` at L39 | ✅ semantics verified on the same interpreter family: `python -c …` prints `sys.path[0] == ''`, the cwd entry, which is exactly what the `  [0] ` label with nothing after it means |
| Criterion 8 fit (`plans/phase5-exit-criteria.md:12`): nonzero exit in a scratch venv without the wheel, retained beside the successful run | ✅ record-level: L107 (`# exit: 1 … nonzero as required`), L421 and L449 document the red/green pairing; **no pytest was re-run** for this task |

So the source hashes, the versions, the exception sentence and the test identity all reproduce from the live tree;
only the throwaway environment's own state (isolation, locator probe) is necessarily record-only.

## 6. Byte-exactness traps

- **L39 ends with a space.** `  [0] ` is 6 bytes because the empty `sys.path` entry is printed as nothing after the
  label. Any trailing-whitespace cleanup (editor, `sed 's/ *$//'`, markdown renderer) silently changes the window;
  file-wide, 49 lines carry trailing whitespace, but only L39 is inside the range.
- **L56 is not ASCII.** The em dash (U+2014, 3 bytes) makes L56 **68 characters but 70 bytes**, and makes the whole
  window **2,577 characters but 2,579 content bytes**. A quote checked with `len(str)` under-counts the window by 2.
- **Two blanks sit inside the window** (L31, L54) and they separate three sub-blocks (versions → probe → red leg).
  Stripping blank lines merges blocks that the record keeps apart.
- **Four 80-character `=` rules and one `ERRORS` rule.** L32 and L34 bracket the probe title, L55 and L58 bracket the
  red-leg title, and L60 is pytest's own 80-character `==== ERRORS ====` rule (72 `=`, 8 for ` ERRORS `). Rendering
  any of them shorter breaks the record; L59 is deliberately **79** characters (`E` + 72 spaces + `[100%]`).
- **Two different field styles.** L18–L20 and L26–L30 pad labels so the colon lands on column 24; L21's label is 36
  characters with no padding; L35–L38 and L44–L52 use plain `label: value` (colon at columns 3–16, L44/L51 at 44).
  A quote that “aligns” the probe block changes bytes on nine lines.
- **Hash lines have a fixed 40-character name column** (`sha256` at index 42), including the long
  `tests/test_native_python_byte_parity.py` (33 characters) and the short `pyproject.toml` (14).
- **L53 is a `# ` annotation inside non-`#` content.** The record's own commentary lines start with `# `, but the
  surrounding probe/red-leg output does not; dropping or keeping the `# ` changes both bytes and meaning.
- **Literal `None`/`[]` are printed Python values, not JSON.** `PYTHONPATH: None`, `find_spec(...) -> None` and
  `sys.path: []` must not be re-rendered as `null` or `{}`.
- **The window starts mid-record and ends mid-run.** L19 (just above) is the `Repository … · branch … · HEAD …` line
  with the file's only two `·` middle dots; L61 (just below) is the pytest error heading. Quoting “the probe block”
  or “the red leg” instead of exactly L20–L60 changes the range on one or both ends.
- **The file ends with an empty line.** 634 LF for 634 lines, last line empty (bytes end `\n\n`): `wc -l` = 634 and
  `splitlines()` = 634 agree, but a trailing-newline “fix” would drop L634's terminator.
- **The record is a rerun, not the canonical c3/c8 run.** Its scratch-venv header block (L9–L16) names the scratch repo copy, and
  those paths no longer exist; the window describes an environment that was deliberately thrown away.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c8-red-l20-60-bm-s26.md`, `-bt-s26.md`, `-cb-s26.md` | the same 41 lines as one fenced block | ✅ all three blocks extracted and compared byte-for-byte with the live window: identical (2,617 characters / 2,619 bytes each) |
| `work-p5-c8-red-l20-60-bt-s26.md:18,25,33–36,95,101,111` | 35,134 B / `c2c29cfb…`; window at 2,145–4,763; one non-ASCII code point in the window (L56, 68 chars / 70 bytes); L39 empty entry; L54 blank | ✅ all of that reproduces; ⚠️ its prose says the file's 9 non-ASCII code points sit on “6 lines”, but they are on **7** lines (L2, L19, L56, L111, L425, L440, L451) |
| `work-p5-c8-red-l20-60-cb-s26.md:12,65` | 35,134 B / 634 lines / sha `c2c29cfb…7a46`; window = working-tree line, source hashes, versions, isolation probe, start of RED LEG A | ✅ identical identity and description |
| `work-p5-c8-red-l1-19-*.md`, `-l1-20-*.md` | the preceding window(s) end at L19 (`Repository … HEAD 64fae9b…`, with the two `·`) | ✅ L19 is exactly that line and L20 opens this window |
| `work-p5-c8-red-l61-120-*.md`, `-l40-80-*.md` | the following windows contain the traceback body and the `1 error in 0.24s` / `# exit: 1` lines | ✅ L61 is the `ERROR at setup …` heading, L106 the result line, L107 the exit annotation |
| `work-p5-c8-red-l120-160-*.md`, `-l200-250-*.md`, `-tail-lines-aw-s26.md` | later legs (red full, negative skip, green) in the same file | ✅ consistent with the file's 634-line extent and its later `# exit: 1` / `# exit: 0` annotations |
| `phase5-results/INDEX.md:18` (row 8) | “Red leg without wheel … `c8-red-leg-scratch-venv.txt` … **PRESENT**; Native-import failure AND exit ≠ 0; paired with c3 … Proper evidence header.” | ✅ observation only, no edit: the file exists, the window shows the failing `E` line, and the exit record (`# exit: 1`) sits at L107/L421 |
| `plans/phase5-exit-criteria.md:12` | criterion 8: run in a scratch venv without the wheel; require nonzero exit; retain beside the successful native run | ✅ the window is precisely that scratch-venv run, and L441/L448–L449 record the paired green leg |
| Snapshot copies and manifests | 35,134 B / `c2c29cfb…` in both manifests and in all three tree copies | ✅ `cmp`-identical and hash-identical |

No record states a different size, hash or span for this window; the one numeric slip found is the “6 lines” count
in §7's `bt` row, which does not affect any quoted byte.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `ls -d`, `find`, `cmp`, `sed -n`,
  `grep -rn`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, plus a `.venv/bin/python` pass that
  byte-split the file (`split(b"\n")` → 635 parts, last empty), computed per-line chars/bytes/offsets, counted
  leading/trailing spaces, blank lines and non-ASCII code points, checked the `=`-rule widths and the label-column
  positions, parsed both manifests, and re-extracted the fenced blocks of the three prior quotes.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live L20–L60
  (41 lines, 2,619 bytes, including the L39 trailing space, the L56 em dash, both interior blank lines and the
  four `=` rules); it was not retyped.
- No pytest, venv, wheel build, benchmark or gate was run; the scratch environment is gone and was not re-created.
  The `sys.path[0] == ''` semantics were confirmed with a one-line `python -c` print, which runs no project code.

Only `plans/work-p5-c8-red-l20-60-cf-s26.md` was written. No source, plan, review, decision, evidence or fixture
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l20-60-cf-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:28Z; sizes, hashes, offsets and Git states are capture-time.*