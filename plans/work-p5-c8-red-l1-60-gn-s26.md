# P5-C8-RED-L1-60-GN-S26 — Lines 1–60 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** Quote lines 1–60 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **634 lines / 35,134 bytes**, SHA-256 `c2c29cfb…97a46`, tracked and clean (HEAD blob
`5e45c44f…`). Lines 1–60 (60 lines) are the **head** of this criterion-8 red-leg evidence record. It is a
`#`-comment header (lines 1–7) stating the UTC timestamps, the criterion-8 red-leg identifier, the evidence
file path, and the four commands (red-leg positive, whole-file, negative control, paired green control);
followed by a scratch-venv setup block (lines 8–16), a host/source/tool-versions block (lines 17–30) with
the source SHA-256 hashes (lines 22–25), a blank line (line 31), an `=` rule (line 32), the isolation/locator
probe section header (line 33) and a second `=` rule (line 34), the locator-probe output (lines 35–52)
showing `sys.path` entries and the `NativeExtensionRequired` failure, a blank line (line 54), an `=` rule
(line 55), the "RED LEG A" section header (line 56, carrying an em dash), the expected-outcome line (line 57),
a third `=` rule (line 58), and the start of the pytest failure output — the `E` summary line (line 59) and
the `==== ERRORS ====` header (line 60). The window is **not pure ASCII**: it carries em dashes (U+2014) on
lines 2 and 56, and two middle dots (U+00B7) on line 19. Line 39 carries a trailing space.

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

## Lines 1–60 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)` |
| 2 | `# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)` |
| 3 | `# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt` |
| 4 | `# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` |
| 5 | `# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 6 | `# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` |
| 7 | `# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| 8 | `# --- scratch venv setup ---` |
| 9 | `scratch repo            : /tmp/opencode/p5-c8-rerun-repo` |
| 10 | `scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)` |
| 11 | `scratch venv            : /tmp/opencode/p5-c8-rerun-venv` |
| 12 | `scratch HOME            : /tmp/opencode/p5-c8-rerun-home` |
| 13 | `setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo` |
| 14 | `setup exit              : 0 (venv rc=0, pip rc=0)` |
| 15 | `isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)` |
| 16 | `working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)` |
| 17 | `# --- host / source / tool versions ---` |
| 18 | `Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64` |
| 19 | `Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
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
| 31 | `` |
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
| 54 | `` |
| 55 | `================================================================================` |
| 56 | `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5` |
| 57 | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired` |
| 58 | `================================================================================` |
| 59 | `E                                                                        [100%]` |
| 60 | `==================================== ERRORS ====================================` |

Raw verbatim (no prefix):

```
#UTC 2026-12-17T03:44:22Z (controlled run start 2026-12-17T03:39:13Z; setup+execution finished 03:44:23Z)
# CRITERION 8 RED-LEG EVIDENCE — P5-C8-RERUN (current source/locator)
# Evidence file: phase5-results/c8-red-leg-scratch-venv.txt
# CMD (red leg, identified native-dependent test): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (red leg, whole file, verbatim criterion-8 test file): MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# CMD (negative control, flag unset): /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5
# CMD (paired green control / c3): MEMDIO_PARITY_REQUIRE=1 /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
# --- scratch venv setup ---
scratch repo            : /tmp/opencode/p5-c8-rerun-repo
scratch repo contents   : memdio memdio_rs pyproject.toml tests (no .venv, no memdio-rs/target, no *.so, no memdio_rs_native package)
scratch venv            : /tmp/opencode/p5-c8-rerun-venv
scratch HOME            : /tmp/opencode/p5-c8-rerun-home
setup command           : python3 -m venv --clear /tmp/opencode/p5-c8-rerun-venv && /tmp/opencode/p5-c8-rerun-venv/bin/pip install -q pytest numpy reedsolo
setup exit              : 0 (venv rc=0, pip rc=0)
isolation environment   : env -u PYTHONPATH -u VIRTUAL_ENV -u CONDA_PREFIX -u PYTHONHOME -u MEMDIO_PARITY_REQUIRE HOME=/tmp/opencode/p5-c8-rerun-home PYTHONNOUSERSITE=1 (MEMDIO_PARITY_REQUIRE=1 added for red/green legs; unset for negative control)
working directory       : /tmp/opencode/p5-c8-rerun-repo (copy; repository .venv and memdio-rs/target/wheels are not in this tree and are not on sys.path)
# --- host / source / tool versions ---
Host OS                 : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64
Repository              : /home/node/work/memdio · branch phase5-parity · HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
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
