# P5-C8-RED-L1-60-DE-S26 — L1-60 of `c8-red-leg-scratch-venv.txt`

**Task:** quote lines 1-60 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size / lines | 35,134 B / 634 lines |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

## L1-60 (verbatim)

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

Empty lines: L31, L54. All lines end with a single LF.

## Result

L1-60 quoted above: the run timestamp, the four CMD lines (identified native-dependent test, whole file, negative control, paired green control), the scratch-venv setup block (repo copy, contents, venv, HOME, setup command, exit 0, isolation environment, working directory), the host/source/tool version header, the working-tree line, the source hashes, and the start of RED LEG A's output up to the 60th line. Whole file: 35,134 B, 634 lines, SHA-256 `c2c29cfb…7a46`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l1-60-de-s26.md` | created (this report) |
