# P5-C8-RED-L20-60-SE-S26 — L20-60 of `c8-red-leg-scratch-venv.txt`

**Task:** quote lines 20-60 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).  **Capture time:** 2026-12-18T05:11:20Z UTC. The same L20–60 window was quoted verbatim earlier as tasks
`-bm/bt/cb/cf/mv/pd/pz/qf/qv/ra/re/rg/rj/rl/rm/rn/rr/rs/rt/sa/sb/sc/sd/sf`; the live source file is unchanged and the quoted bytes match theirs.

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size / lines | 35,134 B / 634 lines |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

## L20-60 (verbatim)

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

Empty lines: L31, L54. All lines end with a single LF.

## Result

L20-60 quoted above: the metadata block of the scratch-venv RED leg (repo/branch/HEAD, command, cwd, env, UTC window, Python and pytest versions, platform, host) and the start of the first test run (collection and RED LEG A header with the first test slots). Whole file: 35,134 B, 634 lines, SHA-256 `c2c29cfb…7a46`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l20-60-se-s26.md` | created (this report) |
