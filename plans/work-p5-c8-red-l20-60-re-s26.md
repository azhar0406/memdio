# P5-C8 Red L20–60 Quote RE (s26)

**Task:** Quote L20–60 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-18T03:44:12Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity (live)

35,134 B, 634 lines, SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`, Git blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`, tracked and unmodified. Non-ASCII in this range: UTF-8 em dash U+2014 (bytes E2 80 94). L39 has one trailing space.

## Lines 20–60 (verbatim, 41 lines)

Whitespace is preserved exactly; the one whitespace-sensitive line is also given explicitly in §2.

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

## 2. Whitespace-sensitive line (explicit encoding)

| Line | repr | Length |
|---:|---|---:|
| L39 | `b'  [0] '` | 6 |

## Verdict

Quoted all 41 lines exactly (programmatic check below: exact ordered match against the live file).
