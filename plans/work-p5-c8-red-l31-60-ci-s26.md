# P5-C8-RED-L31-60-CI-S26 — L31–60 of `c8-red-leg-scratch-venv.txt`, verbatim

**Task:** quote lines 31–60 verbatim of `c8-red-leg-scratch-venv.txt`.
**Answer:** the window is **30 lines**, **1,678 bytes** at byte offsets **3,086–4,763**; it is the whole
**ISOLATION / LOCATOR PROBE** block (L31–L53) plus the opening of **RED LEG A** (L54–L60), and it begins with an
**empty line** (L31), so the byte-exact block starts with a newline and the first visible character is the `=` of L32.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence or fixture file was
edited; no Git-mutating command; no build, no test, **no pytest, no venv creation**, no benchmark; no network call.
**Capture:** **2026-12-17T19:41Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

`c8-red-leg-scratch-venv.txt` resolves to exactly one live path, **`phase5-results/c8-red-leg-scratch-venv.txt`**.
No other live file carries that name; the many `plans/work-p5-c8-red-*` and `plans/review-work-p5-c8-*` files are
reports *about* this artifact. The same bytes exist at **three** snapshot copies, all verified with `cmp` and
`sha256sum` at **35,134 B / `c2c29cfb…`**:

- `phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`;
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt`.

Both manifests list the path at 35,134 B / `c2c29cfb…` (stable-s24 captured `04:34:00Z`, 691 entries; final-s24
captured `07:51:12Z`, 1,542 entries, which also lists the nested stable copy). The file's mtime is
`2026-12-17 03:45:28Z`, **before** both captures, so unlike post-freeze records it is fully covered by them.
No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | **35,134 bytes** |
| Lines | **634** (`wc -l` = 634; 634 LF; the file ends with an **empty L634**, so its last bytes are `\n\n`) |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git | tracked, clean (`git status --porcelain` empty); HEAD blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`; last commit touching the path `dfdef82` (`2026-12-17T08:28:07Z`) |
| birth / mtime / mode | `2026-12-16 18:48:21.578136201Z` / `2026-12-17 03:45:28.117095023Z` / `644` |
| Tabs / CR | 0 / 0 (plain LF) |
| Non-ASCII | **9** code points in **2** distinct characters on **7** lines: `—` U+2014 on L2, **L56**, L111, L425, L440 and twice on L451 (7 total); `·` U+00B7 twice on L19 |
| Non-ASCII inside L31–L60 | exactly **1** code point: the em dash on **L56** (so the window is **1,647 characters but 1,649 bytes**) |
| Empty lines | **68** file-wide, including **L31** and **L54** inside the window and the final empty L634 |
| Trailing whitespace | **49** lines file-wide, and **exactly one inside the window: L39** (`  [0] ` ends with one space) |
| Longest line | **597 B**, L478 (outside the window) |
| Role | criterion-8 red-leg evidence: header and source hashes, the isolation/locator probe, then red, negative and green legs; `# ` prefixes mark the record's own annotations |

The capture was a rerun in a throwaway environment: L35–L37 inside this window name
`/tmp/opencode/p5-c8-rerun-repo`, `/tmp/opencode/p5-c8-rerun-venv/bin/python` and `/tmp/opencode/p5-c8-rerun-venv`.
**All three scratch paths are gone** (`ls -d` returns “No such file or directory” for the venv, the repo copy and the
`HOME` at `/tmp/opencode/p5-c8-rerun-home`), so the window records a run whose environment was deliberately discarded;
the file is the surviving evidence.

## 2. L31–60, verbatim (byte-exact block)

Line numbers are **31 through 60**. The block begins with an **empty line** (L31) exactly as the file does; the first
visible character is the `=` of the L32 rule.

```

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

- **L31** empty line — the probe block's opening separator (the line above it, L30, is `reedsolo : 1.7.0`).
- **L32** 80-`=` rule; **L33** `ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)`
  (87 B); **L34** 80-`=` rule.
- **L35–L38** unpadded `label: value` lines: `cwd: /tmp/opencode/p5-c8-rerun-repo` (colon at column 3),
  `sys.executable: …/p5-c8-rerun-venv/bin/python` (14), `sys.prefix: …/p5-c8-rerun-venv` (10), `sys.path:` (8).
- **L39–L43** the five `sys.path` entries, 2-space indented: `  [0] ` (**empty entry — the interpreter's cwd**, hence
  the trailing space), then `/usr/lib/python311.zip`, `/usr/lib/python3.11`, `/usr/lib/python3.11/lib-dynload`,
  `/tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages`.
- **L44** `repo-.venv/target-wheels entries on sys.path: []`.
- **L45–L48** `PYTHONPATH: None`, `VIRTUAL_ENV: None`, `HOME: /tmp/opencode/p5-c8-rerun-home`, `PYTHONNOUSERSITE: 1`.
- **L49** `importlib.util.find_spec('memdio_rs_native') -> None`.
- **L50** `tests._parity_native.find_extension() -> None`.
- **L51** `load_native() raised NativeExtensionRequired: ` followed by the exact 132-character exception sentence
  (the window's longest line, 178 B).
- **L52** `locator-probe assertions: PASS`.
- **L53** a `# ` record annotation: `# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path;
  importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)` (169 B).
- **L54** empty line; **L55** 80-`=` rule.
- **L56** `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5` — the window's only non-ASCII line
  (68 characters / 70 bytes).
- **L57** `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired` (99 B).
- **L58** 80-`=` rule.
- **L59** pytest's progress line: `E` + 72 spaces + `[100%]` = **79** characters (one short of the 80-`=` rules).
- **L60** pytest's own `==================================== ERRORS ====================================` rule — 72 `=` plus
  the 8-character ` ERRORS ` label = **80** characters.

Counts: 1 blank (L31) + 3 title/rule lines (L32–L34) + 4 locator-context lines (L35–L38) + 5 `sys.path` entries
(L39–L43) + 5 environment/state lines (L44–L48) + 3 locator-result lines (L49–L51) + 2 verdict lines (L52–L53) +
1 blank (L54) + 4 red-leg head lines (L55–L58) + 2 progress/rule lines (L59–L60) = **30 lines**.

The window **stops at the ERRORS rule**: L61 is the heading
`___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________`, and the run's outcome is recorded
outside the window at L107 (`# exit: 1 (red_single_rc=1; nonzero as required)`).

## 4. Per-line measurements (L31–L60)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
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

Span **bytes 3,086–4,763 = 1,678 bytes**. Because **L31 is empty**, the span's first byte is L31's own terminator
(LF at 3,086) and the first content byte is 3,087; L30 ends at 3,084 with its LF at 3,085. The content of the 30 lines
is **1,649 bytes / 1,647 characters** (the only difference is the L56 em dash, +2 bytes), and the **29** terminators of
L31–L59 give a fenced block of content + 29 newlines = **1,678 bytes / 1,676 characters**, which
equals the span. L60 is non-empty, so its LF at byte **4,764** is outside both, and L61 starts at byte **4,765**.
Indentation is 0 on 25 lines and exactly 2 spaces on 5 lines (L39–L43); there are no tabs and no trailing whitespace
anywhere in the range except L39's single trailing space.

## 5. What the window records, and what reproduces read-only

| Claim in the window | Live read-only check |
|---|---|
| Four 80-`=` rules (L32, L34, L55, L58) and the 80-character ` ERRORS ` rule (L60) | ✅ measured: each of L32/L34/L55/L58 is exactly 80 `=`, and L60 is 72 `=` + ` ERRORS ` = 80 |
| `E … [100%]` progress line (L59) | ✅ measured: 79 characters = `E` + 72 spaces + `[100%]` |
| Probe runs in `/tmp/opencode/p5-c8-rerun-repo` / `…-venv` (L35–L37) | 🔒 record-only: all three scratch paths are **deleted** (`/tmp/opencode/p5-c8-rerun-{repo,venv,home}` → “No such file or directory”), so the environment cannot be re-entered |
| `sys.path[0]` is the empty entry (L39) | ✅ semantics confirmed on the same interpreter family: `python -c 'import sys; print(repr(sys.path[0]))'` prints `''`, which is the cwd entry the `  [0] ` label with nothing after it denotes |
| `repo-.venv/target-wheels entries on sys.path: []` (L44) | 🔒 record-only as a state: in the *repository* `.venv` the wheel's site-packages directory **is** on `sys.path` (it is the interpreter's own environment), so the empty list belongs to the scratch venv |
| `PYTHONPATH: None`, `VIRTUAL_ENV: None`, `PYTHONNOUSERSITE: 1`, `HOME: …-home` (L45–L48) | 🔒 record-only: printed Python environment values of the deleted scratch venv; `None` is a printed value, not JSON `null` |
| `find_spec('memdio_rs_native') -> None` (L49) | 🔒 record-only: in the repository `.venv` the same call returns `.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py`, i.e. the extension **is** installed today; the `None` is the historical scratch state |
| `find_extension() -> None` (L50) | 🔒 record-only: the locator lives in `tests/_parity_native.py`; with the scratch tree gone and the wheel present in the repo venv this result cannot be re-created without rebuilding the throwaway environment |
| `load_native() raised NativeExtensionRequired: …` (L51) | ✅ the 132 characters after the prefix are exactly the concatenation of the two string literals at `tests/_parity_native.py:193–194` (`"compiled memdio_rs_native extension not found (run 'maturin build' in "` + `"memdio-rs or pip install the wheel); parity cannot be verified"`), compared programmatically |
| `locator-probe assertions: PASS`, `# locator_probe_rc=0 …` (L52–L53) | 🔒 record-only: no file under `scripts/`, `tests/` or `memdio/` contains the string `locator_probe_rc` (`grep -rn` finds nothing), so the probe was inline to the capture rather than a saved script |
| `RED LEG A … test_zlib_stream_c0_c5` (L56) | ✅ the test exists at `tests/test_native_python_byte_parity.py:247` (`def test_zlib_stream_c0_c5(rust):`), and the `rust` fixture is `@pytest.fixture(scope="module")` at L128–129 — a module-scoped fixture is exactly why pytest reports an **error at setup**, as L57 expects |
| `MEMDIO_PARITY_REQUIRE=1` gate (L57) | ✅ the gate is implemented in `tests/_parity_native.py` (`PARITY_REQUIRE_ENV` at L67, also referenced at L81), so the env var turns the missing extension into a hard failure |
| Criterion 8 fit (`plans/phase5-exit-criteria.md:12`) | 📄 record-level: criterion 8 requires a scratch-venv run without the wheel and a nonzero exit; the window shows the missing-extension failure and the run's exit is recorded at L107 as `1`. **No pytest was run for this task** |

So the rules, the progress line, the `sys.path[0]` semantics, the exception sentence, the test identity and the gate
implementation reproduce from live files; the scratch environment's own state (paths, env values, `None` results,
probe verdict) is necessarily record-only.

## 6. Byte-exactness traps

- **The window starts on an empty line.** L31 contributes no content, only its LF; the fenced block therefore begins
  with a newline, and the span's nominal start (3,086) *is* that terminator. A “trim leading blank lines” pass deletes
  the first line and shifts the whole block.
- **L39 ends with a space.** `  [0] ` is 6 bytes (2 spaces, `[0]`, 1 space) because the empty `sys.path` entry prints as
  nothing after the label. It is the window's only trailing-whitespace line (49 file-wide) and a trailing-space cleanup
  would silently change it.
- **L56 is not ASCII.** The em dash (U+2014, 3 bytes) makes L56 68 characters but 70 bytes, the window 1,647
  characters but 1,649 bytes, and the block 1,676 characters but 1,678 bytes. A `len()`-based check under-counts by 2.
- **Two blanks sit inside the window** (L31, L54) and they separate the probe block (L32–L53) from the red-leg heading
  (L55–L58); stripping them merges blocks the record keeps apart.
- **Five rule-like lines, two different widths.** L32/L34/L55/L58 are 80 `=`; L60 is pytest's 80-character ` ERRORS `
  rule (72 `=` + 8); L59 is deliberately **79** (`E` + 72 spaces + `[100%]`). Padding L59 to 80 or trimming L60's label
  breaks the record.
- **Unpadded `label: value` style throughout this window.** L35–L38 put the colon at columns 3/14/10/8, L44 at 44, L51
  at 44. The `# `-prefixed header above (L18–L20, L26–L30) pads labels to column 24; “aligning” the probe block would
  change nine lines.
- **L39–L43 carry a 2-space indent and bracketed indices.** The index (`[0]`…`[4]`) is part of the text; so is the
  trailing space that encodes the empty entry.
- **`None`, `[]` and `1` are printed Python values.** `PYTHONPATH: None`, `find_spec(...) -> None` and
  `sys.path: []` must not be re-rendered as `null`, `false` or `{}`.
- **L53 is the record's own annotation, inside non-`#` output.** It begins `# ` while L52 above it does not; dropping
  or extending the `# ` changes both bytes and meaning.
- **L51 is a long sentence with load-bearing punctuation.** ASCII single quotes around `maturin build`, a semicolon
  before `parity cannot be verified`, and parentheses all belong to the text (178 B).
- **The window starts mid-record and ends mid-run.** L30 (above) is the last version line, L31 is the probe's opening
  blank; L61 (below) is the pytest error heading, not the outcome. Quoting “the probe block” or “the red leg” instead
  of exactly L31–L60 changes the range at one or both ends.
- **The file ends with an empty line.** 634 LF for 634 lines, last line empty (`\n\n` tail): `wc -l` = 634 and
  `splitlines()` = 634 agree, but a trailing-newline “fix” would drop L634's terminator.
- **The record is a rerun whose environment is gone.** The paths on L35–L37 no longer exist; reproducing the probe
  would require creating a new throwaway venv, which this read-only task must not do.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c8-red-l20-60-bt-s26.md` (273 L) | L20–L60 as one block; “L31 empty line”, “L54 empty”; non-ASCII “9 code points on 6 lines” | ✅ block byte-identical (2,617 chars / 2,619 B); ✅ both blank claims; ⚠️ the 9 code points sit on **7** lines (L2, L19, L56, L111, L425, L440, L451), not 6 |
| `work-p5-c8-red-l20-60-cb-s26.md` (71 L) | L20–L60 block; “L31 and L54 are empty” | ✅ block identical; ✅ blank claims |
| `work-p5-c8-red-l20-60-cf-s26.md` (277 L) | L20–L60 block; 7 non-ASCII lines; L39 the only trailing space in the window; 2,577 chars / 2,579 B | ✅ all figures reproduce; its 7-line count is the correct one and it already flags the `bt` slip |
| `work-p5-c8-red-l1-40-bc-s26.md` | L1–L40 block (overlaps this window at L31–L40) | ✅ block byte-identical to live L1–L40 (3,515 B), so the overlap agrees on every byte |
| `work-p5-c8-red-l40-80-be-s26.md` | a block titled L40–L80; “L54, L62, L68 and L75 are empty”; “L55 and L58-61 are 80-char `=` rules” | ⚠️ the block is only **37 lines / 1,870 B = live L40–L76**, not L40–L80 (41 lines / 2,005 chars / 2,007 B); its blank-line list fits that shorter range, and the rule claim is inaccurate (L59 is 79 chars; L61 is an underscore heading) |
| `phase5-results/INDEX.md:18` (row 8) | “Red leg without wheel … `c8-red-leg-scratch-venv.txt` … **PRESENT**; Native-import failure AND exit ≠ 0; paired with c3 …” | ✅ observation only, no edit: the file exists, this window shows the `None` locator results and the `E` line, and the exit is recorded at L107 (`# exit: 1 … nonzero as required`) |
| `plans/phase5-exit-criteria.md:12` | criterion 8: scratch venv without the wheel, require nonzero exit, retain beside the green run | ✅ the window is that scratch run; its L57 states the expected setup error, and L448–L449 (outside) record the paired green leg |
| Snapshot copies and manifests | 35,134 B / `c2c29cfb…` in both manifests and all three tree copies | ✅ `cmp`-identical and hash-identical |

No record gives a different span or byte count for L31–L60; the only defects found are the `bt` line count (6 vs 7)
and the `be` range/quote mismatch (L40–L80 vs L40–L76), neither of which touches this window's bytes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `ls -d`, `find`, `cmp`, `diff`, `sed -n`,
  `grep -rn`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`, plus a `.venv/bin/python` pass that
  byte-split the file (`split(b"\n")` → 635 parts, last empty), computed per-line chars/bytes/offsets, leading and
  trailing spaces, blank lines, non-ASCII code points and the rule widths, re-extracted the fenced blocks of the
  overlapping reports, compared the L51 sentence against the two source literals, and parsed both manifests.
- The quoted block was extracted from the file's own bytes and compared for exact equality with live L31–L60 (30 lines,
  1,678 bytes, including the leading empty L31, the L39 trailing space, the L54 blank and the L56 em dash);
  it was not retyped.
- No pytest, venv, wheel build, benchmark or gate was run; the scratch environment is gone and was not re-created. The
  `sys.path[0] == ''` semantics and the repository-venv `find_spec` contrast were checked with one-line
  `python -c` prints, which run no project test code.

Only `plans/work-p5-c8-red-l31-60-ci-s26.md` was written. No source, plan, review, decision, evidence or fixture file
was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l31-60-ci-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T19:41Z; sizes, hashes, offsets and Git states are capture-time.*