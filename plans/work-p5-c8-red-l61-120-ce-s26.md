# P5-C8-RED-L61-120-CE-S26 — L61-120 of `c8-red-leg-scratch-venv.txt`

**Task:** quote lines 61-120 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size / lines | 35,134 B / 634 lines |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

## L61-120 (verbatim)

```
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
    
        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale
        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and
        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /
        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to
        ``require_native()``.
        """
        if so is None:
            so = find_extension()
        if so is None:
>           raise NativeExtensionRequired(
                "compiled memdio_rs_native extension not found (run 'maturin build' in "
                "memdio-rs or pip install the wheel); parity cannot be verified"
            )
E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified

tests/_parity_native.py:192: NativeExtensionRequired
=============================== warnings summary ===============================
../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636
  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...
1 warning, 1 error in 0.24s
# exit: 1 (red_single_rc=1; nonzero as required)
# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.

================================================================================
RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py
MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic
================================================================================
EEEE.EEEE..                                                              [100%]
==================================== ERRORS ====================================
___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________

    @pytest.fixture(scope="module")
    def rust():
        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
```

Empty lines: L62, L68, L75, L77, L95, L102, L109, L117. All lines end with a single LF.

## Result

L61-120 quoted above: RED LEG A's setup ERROR for `test_zlib_stream_c0_c5` (require_native -> load_native -> NativeExtensionRequired traceback), the warnings summary, `1 warning, 1 error in 0.24s`, `# exit: 1 (red_single_rc=1; nonzero as required)` with its assessment line, and the start of RED LEG B (whole file; 12 test slots, E/E/E/E./E/E/E/E../ pattern, first error block). Whole file: 35,134 B, 634 lines, SHA-256 `c2c29cfb…7a46`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l61-120-ce-s26.md` | created (this report) |
