# P5-C8-RED-L40-80-BE-S26 — L40-80 of `c8-red-leg-scratch-venv.txt`

**Task:** quote lines 40-80 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size / lines | 35,134 B / 634 lines |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

## L40-80 (verbatim)

```text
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
___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________

    @pytest.fixture(scope="module")
    def rust():
        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
>       module = require_native()
                 ^^^^^^^^^^^^^^^^

tests/test_native_python_byte_parity.py:131: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
tests/_parity_native.py:237: in require_native
    return load_native()
           ^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

so = None

    def load_native(so: Optional[str] = None):
        """Load the compiled extension directly, bypassing the shadowing package.
    
```

L40-43 begin with two spaces; L54, L62, L68 and L75 are empty; L55 and L58 are 80-char `=` rules; L59 is 79-char `E ... [100%]` progress line, L60 is mixed `= ERRORS =` header, L61 is underscore separator. The underscore separator lines are L70 and L74 (80 chars each). All lines end with a single LF.

## Result

L40-80 quoted above: the scratch-venv locator probe (sys.path entries, no repo `.venv`/target-wheels, `find_spec -> None`, `find_extension() -> None`, `load_native()` raising `NativeExtensionRequired`, assertions PASS, rc=0), then RED LEG A on `test_zlib_stream_c0_c5` under `MEMDIO_PARITY_REQUIRE=1` with no native wheel: the expected setup ERROR with the traceback through `require_native()` / `load_native()`. Whole file: 35,134 B, 634 lines, SHA-256 `c2c29cfb…7a46`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l40-80-be-fix-s26.md` | created (this report) |
