# P5-C8-RED-L1-40-BC-S26 Verification Report

**Task:** Quote lines 1-40 verbatim of `c8-red-leg-scratch-venv.txt` with SHA-256, size, and line count.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Evidence Identity Verification
The properties of the C8 red-leg evidence file were measured live.

| Property | Live Value |
| :--- | :--- |
| **Path** | `phase5-results/c8-red-leg-scratch-venv.txt` |
| **Size** | 35,134 bytes |
| **Line Count** | 634 lines |
| **SHA-256** | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

## Verbatim Content (Lines 1-40)
The first 40 lines of the evidence file are as follows:

```text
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
```

## Conclusion
The first 40 lines and the identity markers of `phase5-results/c8-red-leg-scratch-venv.txt` have been recorded verbatim.
