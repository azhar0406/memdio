# P5-C8-RED-L61-120-RP-S26 — Lines 61–120 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** Quote lines 61–120 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18T04:21:18Z (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`. At verify time the tracked changes were ` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing; this read-only task touched only the report file). The same L61–L120 window was quoted verbatim earlier as tasks `-bj/bo/bs/bv/by/cc/ce/cw/dh/dt/ea/eo/fo/fy/gh/gp/gy/he/hj/hm/ho/hz/ib/ih/ij/im/in/iq/it/iv/ja/je/jf/jk/jo/jq/ju/ka/kd/kg/kh/ki/kj/kl/kn/ks/kx/le/lg/lj/ll/lo/lq/lr/lt/lw/lz/md/mg/mi/mm/mq/ms/mt/mv/mx/mz/nc/ne/nf/ng/nh/nj/nk/nm/nn/nq/nr/nw/nz/os/ot/ow/pb/pc/pd/pf/pg/pj/pk/pn/po/pr/pv/pw/py/pz/qb/qc/qd/qf/qg/qh/qi/qj/qk/ql/qo/qq/qr/qs/qt/qv/qw/qy/ra/rb/re/rf/rg/ri/rj/rk/rl/rn/ro/rq`; the live source file is unchanged and the quoted bytes match theirs.

## Verdict

The file is **634 lines / 35,134 bytes**, SHA-256 `c2c29cfb…97a46`, tracked and clean (HEAD blob
`5e45c44f…`). Lines 61–120 (60 lines) are the **failure-output body** of the criterion-8 red-leg run. It
opens with the pytest setup-error block for `test_zlib_stream_c0_c5` (lines 61–69): the
`___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` banner (61), a blank
line (62), the `rust()` fixture source (lines 63–66, `@pytest.fixture(scope="module")` / `def rust():` /
the docstring on 65, and the `>       module = require_native()` line 66 with its caret span 67), a blank
line (68), and the location line `tests/test_native_python_byte_parity.py:131:` (69) with trailing spaces.
Lines 70–96 are the traceback through `tests/_parity_native.py` (the `_____` rule 70, `in require_native`
71, `return load_native()` 72 with caret span 73, `_____` rule 74, blank 75, `so = None` 76, blank 77, the
`def load_native(so: Optional[str] = None):` definition 78, a docstring 79–86 — line 80 carries trailing
spaces, the body 81–85 describing the basename guard / `spec_from_file_location` / DSP-bindings assertion,
and the closing """ 86 — then the `if so is None:` branch 87–90 with the `raise NativeExtensionRequired(`
line 90 and its two-line message 91–92, and the `E`-prefixed
`tests._parity_native.NativeExtensionRequired: … parity cannot be verified` exception line 94, blank 95,
and the `tests/_parity_native.py:192:` location 96). The `warnings summary` section (97–103) shows a
`PytestConfigWarning: Unknown config option: asyncio_mode` (99), a trailing-space line 100, the
`self._warn_or_fail_if_strict(...)` source (101), blank 102, and the `-- Docs:` footer (103). The
`short test summary info` block (104–106) reports the `ERROR …::test_zlib_stream_c0_c5` line and
`1 warning, 1 error in 0.24s`. Lines 107–108 are the red-leg comment block (`exit: 1` and the assessment
naming `NativeExtensionRequired`). Line 109 is blank; lines 110–113 are `=` rules and the "RED LEG B —
WHOLE FILE" section header (111, carrying an em dash — U+2014), the
`MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` line (112), and the
closing `=` rule (113). Lines 114–120 reopen the pytest output for the whole-file run: the
`EEEE.EEEE..` progress line (114), the `==== ERRORS ====` rule (115), and the start of the second
setup-error block for `test_zlib_stream_c0_c5` (banner 116, blank 117, `rust()` fixture 118–120). The
window is **not pure ASCII**: it carries an em dash (U+2014, shown `M-bM-^@M-^T` under `cat -A`) on line
111. Trailing spaces appear on lines 69, 70, 74, 80, and 100.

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

## Lines 61–120 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 61 | `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` |
| 62 | `` |
| 63 | `    @pytest.fixture(scope="module")` |
| 64 | `    def rust():` |
| 65 | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| 66 | `>       module = require_native()` |
| 67 | `                 ^^^^^^^^^^^^^^^^` |
| 68 | `` |
| 69 | `tests/test_native_python_byte_parity.py:131: ` |
| 70 | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| 71 | `tests/_parity_native.py:237: in require_native` |
| 72 | `    return load_native()` |
| 73 | `           ^^^^^^^^^^^^^` |
| 74 | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| 75 | `` |
| 76 | `so = None` |
| 77 | `` |
| 78 | `    def load_native(so: Optional[str] = None):` |
| 79 | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| 80 | `    ` |
| 81 | `        Mirrors the \`\`rust()\`\` fixture body (L105-139): basename guard against stale` |
| 82 | `        artifacts, \`\`spec_from_file_location\`\` with the PyInit_<name> base name, and` |
| 83 | `        the DSP-bindings assertion. Raises \`\`NativeExtensionRequired\`\` /` |
| 84 | `        \`\`RuntimeError\`\` on any problem; the skip-vs-fail decision belongs to` |
| 85 | `        \`\`require_native()\`\`.` |
| 86 | `        """` |
| 87 | `        if so is None:` |
| 88 | `            so = find_extension()` |
| 89 | `        if so is None:` |
| 90 | `>           raise NativeExtensionRequired(` |
| 91 | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| 92 | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| 93 | `            )` |
| 94 | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| 95 | `` |
| 96 | `tests/_parity_native.py:192: NativeExtensionRequired` |
| 97 | `=============================== warnings summary ===============================` |
| 98 | `../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636` |
| 99 | `  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode` |
| 100 | `  ` |
| 101 | `    self._warn_or_fail_if_strict(f"Unknown config option: {key}\\n")` |
| 102 | `` |
| 103 | `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html` |
| 104 | `=========================== short test summary info ============================` |
| 105 | `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...` |
| 106 | `1 warning, 1 error in 0.24s` |
| 107 | `# exit: 1 (red_single_rc=1; nonzero as required)` |
| 108 | `# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.` |
| 109 | `` |
| 110 | `================================================================================` |
| 111 | `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` |
| 112 | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` |
| 113 | `================================================================================` |
| 114 | `EEEE.EEEE..                                                              [100%]` |
| 115 | `==================================== ERRORS ====================================` |
| 116 | `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` |
| 117 | `` |
| 118 | `    @pytest.fixture(scope="module")` |
| 119 | `    def rust():` |
| 120 | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |

Raw verbatim (no prefix):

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


## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l61-120-rp-s26.md` | created (this report) |

No other workspace file was created or changed by this task.
