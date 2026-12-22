# P5-C8-L20-60-BW-S26 — Lines 20–60 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** Quote lines 20–60 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers), a
Python UTF-8 scan for non-ASCII code points and a leading-whitespace scan, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **634 lines / 35,134 bytes**, SHA-256 `c2c29cfb…97a46`, tracked and clean (HEAD blob
`5e45c44f…`). Lines 20–60 (41 lines) are two sections of the criterion-8 red-leg rerun evidence: the
tail of the **source-hash** block and the full **ISOLATION / LOCATOR PROBE** block, ending with the
header of the **RED LEG A** section. Lines 20–21 are a note that the rerun copied the current working
tree (three modified files: `scripts/phase5_verify.sh`, `tests/_parity_native.py`,
`tests/test_native_python_byte_parity.py`) followed by the `Source hashes (repo == scratch copy):`
header. Lines 22–25 are four source-file hashes (`tests/_parity_native.py`,
`tests/test_native_python_byte_parity.py`, `memdio/core/ecc.py`, `pyproject.toml`). Lines 26–30 are
runtime metadata (`Python`, `Interpreter`, `pytest`, `numpy`, `reedsolo`); line 31 is blank. Lines 32–34
are the isolation-probe banner; lines 35–53 are the probe output (`cwd`, `sys.executable`, `sys.prefix`,
`sys.path` with its five indexed entries, `repo-.venv/target-wheels`, `PYTHONPATH`, `VIRTUAL_ENV`, `HOME`,
`PYTHONNOUSERSITE`, the `find_spec` / `find_extension` / `load_native` results, the `PASS` assertions, and
the `# locator_probe_rc=0` line). Line 54 is blank; lines 55–58 reopen the `RED LEG A` banner with the
`—` (em dash) in the title (line 56); and lines 59–60 open the pytest failure output (`E … [100%]`,
`===== ERRORS =====`). The window contains **one non-ASCII character**: an em dash (—, U+2014) on line
56.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size (bytes) | 35,134 |
| Lines (`wc -l`) | 634 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c8-red-leg-scratch-venv.txt` | 634 |
| Bytes | `wc -c c8-red-leg-scratch-venv.txt` | 35,134 |
| SHA-256 | `sha256sum c8-red-leg-scratch-venv.txt` | `c2c29cfb…97a46` |

## Lines 20–60 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 20 | `Working tree at capture : M scripts/phase5_verify.sh; M tests/_parity_native.py; M tests/test_native_python_byte_parity.py (pre-existing uncommitted state; this rerun copied the current working-tree source)` |
| 21 | `Source hashes (repo == scratch copy):` |
| 22 | `  tests/_parity_native.py                 sha256 01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` |
| 23 | `  tests/test_native_python_byte_parity.py sha256 1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` |
| 24 | `  memdio/core/ecc.py                      sha256 a13ee10e4420dee1574505d7ffc2ea91ee698a92ef3fabc3e553cdf0f07bcddf` |
| 25 | `  pyproject.toml                          sha256 67d66590680aac0066e66882839460d1cb48f7de6976305a66ab6fac41887b4a` |
| 26 | `Python                  : 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` |
| 27 | `Interpreter             : /tmp/opencode/p5-c8-rerun-venv/bin/python` |
| 28 | `pytest                  : 9.2.0` |
| 29 | `numpy                   : 2.4.6` |
| 30 | `reedsolo                : 1.7.0` |
| 31 | *(blank)* |
| 32 | `================================================================================` |
| 33 | `ISOLATION / LOCATOR PROBE (falling back to the actual locator; no native wheel present)` |
| 34 | `================================================================================` |
| 35 | `cwd: /tmp/opencode/p5-c8-rerun-repo` |
| 36 | `sys.executable: /tmp/opencode/p5-c8-rerun-venv/bin/python` |
| 37 | `sys.prefix: /tmp/opencode/p5-c8-rerun-venv` |
| 38 | `sys.path:` |
| 39 | `  [0] ` |
| 40 | `  [1] /usr/lib/python311.zip` |
| 41 | `  [2] /usr/lib/python3.11` |
| 42 | `  [3] /usr/lib/python3.11/lib-dynload` |
| 43 | `  [4] /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages` |
| 44 | `repo-.venv/target-wheels entries on sys.path: []` |
| 45 | `PYTHONPATH: None` |
| 46 | `VIRTUAL_ENV: None` |
| 47 | `HOME: /tmp/opencode/p5-c8-rerun-home` |
| 48 | `PYTHONNOUSERSITE: 1` |
| 49 | `importlib.util.find_spec('memdio_rs_native') -> None` |
| 50 | `tests._parity_native.find_extension() -> None` |
| 51 | `load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| 52 | `locator-probe assertions: PASS` |
| 53 | `# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)` |
| 54 | *(blank)* |
| 55 | `================================================================================` |
| 56 | `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5` |
| 57 | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired` |
| 58 | `================================================================================` |
| 59 | `E                                                                        [100%]` |
| 60 | `==================================== ERRORS ====================================` |

Raw verbatim (no prefix):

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

## Notes on the window

- **Lines 20–21** — a note that the rerun copied the current working tree (three modified tracked files:
  `scripts/phase5_verify.sh`, `tests/_parity_native.py`, `tests/test_native_python_byte_parity.py`), then
  the `Source hashes (repo == scratch copy):` header.
- **Lines 22–25** — four `sha256` hashes, each indented two spaces: `tests/_parity_native.py`,
  `tests/test_native_python_byte_parity.py`, `memdio/core/ecc.py`, `pyproject.toml`.
- **Lines 26–30** — runtime metadata: Python 3.11.2 (build date `Oct  7 2026`, note the double space in
  the date), interpreter path, pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0.
- **Line 31** — blank.
- **Lines 32–34** — the `ISOLATION / LOCATOR PROBE` banner (two `=` rule lines around the title).
- **Lines 35–38** — `cwd`, `sys.executable`, `sys.prefix`, and the `sys.path:` header.
- **Lines 39–43** — the five indexed `sys.path` entries (`[0]` … `[4]`); line 39 (`  [0] `) carries a
  trailing space.
- **Lines 44–48** — `repo-.venv/target-wheels entries on sys.path: []`, `PYTHONPATH: None`,
  `VIRTUAL_ENV: None`, `HOME: /tmp/opencode/p5-c8-rerun-home`, `PYTHONNOUSERSITE: 1`.
- **Lines 49–52** — the locator results: `find_spec('memdio_rs_native') -> None`,
  `find_extension() -> None`, the raised `NativeExtensionRequired` (line 51), and `locator-probe
  assertions: PASS`.
- **Line 53** — the `# locator_probe_rc=0` annotation summarising the four assertions.
- **Line 54** — blank.
- **Lines 55–58** — the `RED LEG A` banner; line 56 carries the em dash (—, U+2014) between `RED LEG A`
  and `IDENTIFIED`; line 57 notes the expected setup error.
- **Lines 59–60** — the opening of the pytest failure output: the single `E` with filler to `[100%]`
  (line 59) and the `===== ERRORS =====` rule (line 60).

## Non-ASCII check

Only line 56 contains a non-ASCII code point: `—` (EM DASH, U+2014). All other lines in the window are
pure ASCII (verified with a Python UTF-8 scan over lines 20–60 and with `cat -A`, which shows no `M-`
escape sequences). Note line 39 (`  [0] `) has a trailing space but no non-ASCII character.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 20–60 of `c8-red-leg-scratch-venv.txt` (35,134 B / 634 L, tracked and clean, blob `5e45c44f…`) are
quoted verbatim above. This 41-line window spans the tail of the source-hash block (three-file note +
four `sha256` lines + Python/pytest/numpy/reedsolo metadata), the full `ISOLATION / LOCATOR PROBE` block
(cwd, sys paths, `find_spec`/`find_extension`/`load_native` results, `PASS`), and the opening of the
`RED LEG A` section (banner with em dash, expected-setup-error note, and the first two lines of pytest
failure output). The only non-ASCII character in the window is the em dash (U+2014) on line 56.
