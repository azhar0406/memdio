# P5-C8-RED-L20-60-MV-S26

**Task:** Quote L20-L60 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`
(window is the middle 41 lines of the file's 634 — the tail of the rerun provenance
block (working-tree state at capture, the four source-hash pins, the Python /
interpreter / package inventory), the blank, the **ISOLATION / LOCATOR PROBE** banner
and its full listing (cwd, sys.executable, sys.prefix, the five `sys.path` entries,
the `repo-.venv/target-wheels` check, PYTHONPATH / VIRTUAL_ENV / HOME /
PYTHONNOUSERSITE, the two `None` locators, the `NativeExtensionRequired` message,
`locator-probe assertions: PASS`, the `# locator_probe_rc=0` comment), the blank, and
the **RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5** banner
with its expected-outcome note, the progress bar, and the `ERRORS` header line).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded RED-leg scratch-venv run
stands as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the
L20-L60 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **fifth** s26 cover of the C8 RED L20-L60 window
(a fresh report under the new task ID `MV`). Four earlier s26 reports already exist on
disk for the same range (all listed with their byte sizes and SHA-256 prefixes in §4).
All five covers (including this one) quote the same L20-L60 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Logical lines (`wc -l`) | 634 |
| Bytes (`wc -c`) | 35,134 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in window L20-L60** | **1 line** (L56 — one em-dash `—` (U+2014) in the RED LEG A banner title) |
| **Non-ASCII in whole file** | **7 lines** |
| **Trailing-space lines (whole file / window)** | **49** / **1** (L39 — the `  [0] ` `sys.path` entry line, whose trailing space is the recorded content) |
| **Truly-empty lines (whole file / window)** | **68** / **2** (L31, L54 in the quoted window) |
| **Window size L20-L60 (incl. per-line trailing NL as counted)** | **2,620 bytes** = 2,618-character tally + 2 bytes of multi-byte excess (the single `—` in L56, 3 UTF-8 bytes vs 1 character) |
| **Longest line in window** | L20 = **206 c** (the `Working tree at capture` line); next L51 (178 c — the `NativeExtensionRequired` message), L53 (169 c — the `# locator_probe_rc=0` comment) |
| **Whole-file convention** | a raw captured RED-leg (scratch-venv, no native wheel) run transcript: provenance header (L1-L31), the ISOLATION / LOCATOR PROBE block (L32-L53), blank (L54), the RED LEG A banner and pytest capture (L55-L634); **not** a `key=value` file, **not** JSON, **not** Markdown |

| Line | Content (verbatim, byte-exact) |
|---|---|
| **L20** | `Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)` |
| **L21** | `Source hashes (repo == scratch copy):` |
| **L22** | `  tests/_parity_native.py                 sha256 01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` |
| **L23** | `  tests/test_native_python_byte_parity.py sha256 1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| **L24** | `  memdio/core/ecc.py                      sha256 a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf` |
| **L25** | `  pyproject.toml                          sha256 67d66590680aac0066e66882839460d1cb48f7de6976305a66ab6fac41887b4a` |
| **L26** | `Python                  : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` |
| **L27** | `Interpreter             : /tmp/opencode/p5-c8-rerun-venv/bin/python` |
| **L28** | `pytest                  : 9.2.0` |
| **L29** | `numpy                   : 2.4.6` |
| **L30** | `reedsolo                : 1.7.0` |
| **L31** | (empty line) |
| **L32** | `================================================================================` |
| **L33** | `ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)` |
| **L34** | `================================================================================` |
| **L35** | `cwd: /tmp/opencode/p5-c8-rerun-repo` |
| **L36** | `sys.executable: /tmp/opencode/p5-c8-rerun-venv/bin/python` |
| **L37** | `sys.prefix: /tmp/opencode/p5-c8-rerun-venv` |
| **L38** | `sys.path:` |
| **L39** | `  [0] ` |
| **L40** | `  [1] /usr/lib/python311.zip` |
| **L41** | `  [2] /usr/lib/python3.11` |
| **L42** | `  [3] /usr/lib/python3.11/lib-dynload` |
| **L43** | `  [4] /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages` |
| **L44** | `repo-.venv/target-wheels entries on sys.path: []` |
| **L45** | `PYTHONPATH: None` |
| **L46** | `VIRTUAL_ENV: None` |
| **L47** | `HOME: /tmp/opencode/p5-c8-rerun-home` |
| **L48** | `PYTHONNOUSERSITE: 1` |
| **L49** | `importlib.util.find_spec('memdio_rs_native') -> None` |
| **L50** | `tests._parity_native.find_extension() -> None` |
| **L51** | `load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| **L52** | `locator-probe assertions: PASS` |
| **L53** | `# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)` |
| **L54** | (empty line) |
| **L55** | `================================================================================` |
| **L56** | `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5` |
| **L57** | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired` |
| **L58** | `================================================================================` |
| **L59** | `E                                                                        [100%]` |
| **L60** | `==================================== ERRORS ====================================` |


## 2. L20-L60, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 41 lines (L20-L60, lines 20 through 60 of the file's 634); **2 rows are
truly empty** (L31, L54) and the remaining 39 rows are non-empty. **1 row carries a
trailing space** (L39, the `  [0] ` `sys.path` entry — the space is the recorded
content, preserved byte-exact). **1 row contains non-ASCII punctuation** (L56 — the
em-dash `—`). Each row's backtick-wrapped span was re-verified byte-for-byte against
the live source (first/last backtick indices extracted; the span compared to
`lines[n-1]`).

## 3. Line-level reading

The window L20-L60 spans the **provenance tail** of the RED-leg rerun transcript, the
complete **ISOLATION / LOCATOR PROBE** block, and the opening of **RED LEG A**:

- **L20** — `Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)` (206 c — the longest line in the window; records the three modified files present at capture time).
- **L21** — `Source hashes (repo == scratch copy):` (the source-hash block heading).
- **L22-L25** — the four source-hash pins: `tests/_parity_native.py` (`01aacb2c…`), `tests/test_native_python_byte_parity.py` (`1b7c3a75…`), `memdio/core/ecc.py` (`a13ee10e…`), `pyproject.toml` (`67d66590…`); each line `  <path>  sha256 <64-hex>`.
- **L26** — `Python                  : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`.
- **L27** — `Interpreter             : /tmp/opencode/p5-c8-rerun-venv/bin/python` (the scratch venv interpreter).
- **L28-L30** — `pytest : 9.2.0`, `numpy : 2.4.6`, `reedsolo : 1.7.0` (the package inventory).
- **L31** — empty.
- **L32-L34** — the `====`/`ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)`/`====` banner (80-char `=` rules; L33 is 87 c).
- **L35** — `cwd: /tmp/opencode/p5-c8-rerun-repo`.
- **L36** — `sys.executable: /tmp/opencode/p5-c8-rerun-venv/bin/python`.
- **L37** — `sys.prefix: /tmp/opencode/p5-c8-rerun-venv`.
- **L38** — `sys.path:`.
- **L39** — `  [0] ` (6 c, **trailing space** — the `[0]` entry is empty: no site-packages entry registered before the standard-library entries; the space after `[0]` is part of the recorded line).
- **L40-L43** — `sys.path` entries `[1]` /usr/lib/python311.zip, `[2]` /usr/lib/python3.11, `[3]` /usr/lib/python3.11/lib-dynload, `[4]` /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages.
- **L44** — `repo-.venv/target-wheels entries on sys.path: []` (no repo wheel dir on the path).
- **L45-L48** — `PYTHONPATH: None`, `VIRTUAL_ENV: None`, `HOME: /tmp/opencode/p5-c8-rerun-home`, `PYTHONNOUSERSITE: 1` (the isolation environment).
- **L49** — `importlib.util.find_spec('memdio_rs_native') -> None` (the native extension is not importable).
- **L50** — `tests._parity_native.find_extension() -> None` (the test-side locator finds nothing).
- **L51** — `load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install …)` (178 c — the expected failure message).
- **L52** — `locator-probe assertions: PASS`.
- **L53** — `# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() …)` (169 c — the recorded exit code and assertion summary).
- **L54** — empty.
- **L55-L58** — the `====`/banner/`====` block for **RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5** (L56 carries the em-dash `—`, non-ASCII U+2014; L57 records the setup: `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired`).
- **L59** — `E    [100%]` (the pytest progress bar — the single test errored during setup, 100%).
- **L60** — `==================================== ERRORS ====================================` (the `ERRORS` section header; the window ends here — the traceback body continues past L60).

**Window content summary.** L20-L60 is the **provenance tail + locator probe + RED
LEG A opening** of the criterion-8 red-leg scratch-venv capture: the working-tree
state and four source-hash pins, the Python 3.11.2 / scratch-venv / package
inventory, the complete ISOLATION / LOCATOR PROBE (cwd, sys paths, the two `None`
locators, the `NativeExtensionRequired` raise, `locator-probe assertions: PASS`,
`# locator_probe_rc=0`), then the RED LEG A banner for
`test_zlib_stream_c0_c5` with the expected-failure note, the `E [100%]` bar, and the
`ERRORS` header. The window is NOT pure ASCII (1 line carries the em-dash `—`) and
the file is NL-terminated (last byte `0x0a`).

## 4. Cross-check

- **File identity**: 634 logical lines / 35,134 B /
  `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` — tracked,
  clean, **NL-terminated** (last byte `0x0a`), 7 non-ASCII lines file-wide (1 in the
  window), 49 trailing-space lines file-wide (1 in the window), 68 empty lines
  file-wide (2 in the window). **0 drift** vs the live re-measure (minutes ago).
  This is the **fifth** s26 cover of C8 RED L20-L60 (four earlier covers on disk).
- **Byte-exactness of the table**: all 41 rows in §2 were re-derived fresh from the
  live file and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). Window L20-L60 = 2,620 bytes (2,618-character tally + 2 bytes
  of UTF-8 multi-byte excess from the single `—` in L56).
- **Window statistics**: 1 non-ASCII line (L56), 1 trailing-space line (L39),
  2 truly-empty lines (L31, L54); longest = L20 (**206 c**); next L51 (178 c), L53
  (169 c).
- **The recorded RED-leg content (the locator probe, the assertions, the `E [100%]`
  result) is quoted as-recorded and NOT re-executed** — no scratch venv rebuild, no
  pytest re-run, no `importlib` probe re-run; read-only quoting task.
- **The provenance pins (L22-L25 source hashes, L26-L30 package versions, L35-L53
  probe values) are quoted as-recorded** — existence of `/tmp/opencode/p5-c8-rerun-*`
  paths is outside this task (not re-listed, not re-verified here).
- **Cross-referenced open defects (pre-existing, NOT corrected here, read-only)**:
  - The earlier **CHIMERA** record in `plans/review-p5-c12-approvals-s24.md` cites a
    non-existent `c12-raw-final-s24/`; the real directory is `c12-raw-final-s24-fix2/`.
    Not touched here.
  - The **INDEX staleness** (`phase5-results/INDEX.md` c9 rows at :19/:40/:51/:55)
    contradicts the live tracked file. Not touched here.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):

  - `work-p5-c8-red-l20-60-bm-s26.md` (3,030 B, `9f4647e2fcd9…`)
  - `work-p5-c8-red-l20-60-bt-s26.md` (19,541 B, `97c23285d7a5…`)
  - `work-p5-c8-red-l20-60-cb-s26.md` (3,931 B, `9af7682e63a6…`)
  - `work-p5-c8-red-l20-60-cf-s26.md` (21,809 B, `665185e14b77…`)

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 logical lines / 35,134 B**,
SHA-256 **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**,
tracked, clean, **NL-terminated** (last byte `0x0a`), 7 non-ASCII lines file-wide
(1 in the quoted window), 49 trailing-space lines file-wide (1 in the window), 68
empty lines file-wide (2 in the window). **L20-L60** (2,620 B, NOT pure ASCII — one
`—` in L56) is the **provenance tail + ISOLATION / LOCATOR PROBE + RED LEG A
opening** of the criterion-8 red-leg scratch-venv capture: the working-tree state at
capture (L20, 206 c), the four source-hash pins (L22-L25), the Python 3.11.2 /
scratch-venv / pytest 9.2.0 / numpy 2.4.6 / reedsolo 1.7.0 inventory (L26-L30), the
full locator probe (L32-L53: two `None` locators, the `NativeExtensionRequired`
raise, `locator-probe assertions: PASS`, `# locator_probe_rc=0`), the RED LEG A banner
for `test_zlib_stream_c0_c5` (L55-L58), the `E [100%]` bar (L59), and the `ERRORS`
header (L60). All 41 lines are quoted byte-exact above (regenerated fresh from the
live file, re-verified row-by-row, 0 mismatches). **0 drift** vs the live source and
the four earlier s26 L20-L60 covers; no scratch venv or pytest re-executed, no
benchmark. The two pre-existing open defects (the CHIMERA record and the INDEX c9
staleness) are cross-referenced and left untouched per the read-only mandate.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no scratch-venv rebuild, locator probe, or benchmark
re-executed. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / empty / length over the L20-L60 window) were used.*