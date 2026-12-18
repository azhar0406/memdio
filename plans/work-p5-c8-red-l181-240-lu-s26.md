# P5-C8-RED-L181-240-LU-S26 — Lines 181–240 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** Quote lines 181–240 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **634 lines / 35,134 bytes**, SHA-256 `c2c29cfb…97a46`, tracked and clean (HEAD blob
`5e45c44f…`). Lines 181–240 (60 lines) are the **mid-body** of the criterion-8 red-leg run — the tail of
the first setup-error traceback and the start of the next two. The window opens with the tail of the
`test_zlib_stream_c0_c5` traceback (lines 181–187): the `raise NativeExtensionRequired(` source line
(181) with its two-line message (182–183) and closing paren (184), the `E`-prefixed exception line
(185, `tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run
'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified`), a blank line (186),
and the `tests/_parity_native.py:192: NativeExtensionRequired` location (187). Line 188 opens the second
setup-error block —
`______________________ ERROR at setup of test_crc32_c0_c6 ______________________`; lines 190–194 the
`rust()` fixture source (module scope, "hard-fails under MEMDIO_PARITY_REQUIRE=1") with the
`module = require_native()` line (193) and caret span (194). Lines 196–201 are the traceback through
`tests/test_native_python_byte_parity.py:131` (196), the `_____` rule (197), `tests/_parity_native.py:237:
in require_native` (198), `return load_native()` (199) with its caret span (200), and the next `_____`
rule (201). Lines 203–213 are the `load_native()` source: `so = None` (203), the function definition
(205), a docstring (206–213) describing the bypass of the shadowing package, the basename guard,
`spec_from_file_location`, and the DSP-bindings assertion. Lines 214–221 are the `if so is None:` branch
(214–216), the `raise NativeExtensionRequired(` (217) with its two-line message (218–219) and closing
paren (220), and the `E` exception line (221). Line 223 is the `tests/_parity_native.py:192:` location;
line 224 opens the third setup-error block —
`__________________ ERROR at setup of test_rs_blocks_three_way ______________________`. Lines 226–230 the
`rust()` fixture again (hard-fails under MEMDIO_PARITY_REQUIRE=1) with `module = require_native()` (229)
and caret span (230). Lines 232–237 are the traceback through `tests/test_native_python_byte_parity.py:131`
(232), the `_____` rule (233), `tests/_parity_native.py:237: in require_native` (234), `return load_native()`
(235) with caret span (236), and the next `_____` rule (237). The window closes with `so = None` (239) and
a blank line (240). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`) with
trailing spaces on lines 196, 197, 201, 207, 232, 233, and 237.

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

## Lines 181–240 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 181 | `>           raise NativeExtensionRequired(` |
| 182 | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| 183 | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| 184 | `            )` |
| 185 | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| 186 | `` |
| 187 | `tests/_parity_native.py:192: NativeExtensionRequired` |
| 188 | `______________________ ERROR at setup of test_crc32_c0_c6 ______________________` |
| 189 | `` |
| 190 | `    @pytest.fixture(scope="module")` |
| 191 | `    def rust():` |
| 192 | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| 193 | `>       module = require_native()` |
| 194 | `                 ^^^^^^^^^^^^^^^^` |
| 195 | `` |
| 196 | `tests/test_native_python_byte_parity.py:131: ` |
| 197 | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| 198 | `tests/_parity_native.py:237: in require_native` |
| 199 | `    return load_native()` |
| 200 | `           ^^^^^^^^^^^^^` |
| 201 | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| 202 | `` |
| 203 | `so = None` |
| 204 | `` |
| 205 | `    def load_native(so: Optional[str] = None):` |
| 206 | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| 207 | `    ` |
| 208 | `        Mirrors the \`\`rust()\`\` fixture body (L105-139): basename guard against stale` |
| 209 | `        artifacts, \`\`spec_from_file_location\`\` with the PyInit_<name> base name, and` |
| 210 | `        the DSP-bindings assertion. Raises \`\`NativeExtensionRequired\`\` /` |
| 211 | `        \`\`RuntimeError\`\` on any problem; the skip-vs-fail decision belongs to` |
| 212 | `        \`\`require_native()\`\`.` |
| 213 | `        """` |
| 214 | `        if so is None:` |
| 215 | `            so = find_extension()` |
| 216 | `        if so is None:` |
| 217 | `>           raise NativeExtensionRequired(` |
| 218 | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| 219 | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| 220 | `            )` |
| 221 | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| 222 | `` |
| 223 | `tests/_parity_native.py:192: NativeExtensionRequired` |
| 224 | `__________________ ERROR at setup of test_rs_blocks_three_way __________________` |
| 225 | `` |
| 226 | `    @pytest.fixture(scope="module")` |
| 227 | `    def rust():` |
| 228 | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| 229 | `>       module = require_native()` |
| 230 | `                 ^^^^^^^^^^^^^^^^` |
| 231 | `` |
| 232 | `tests/test_native_python_byte_parity.py:131: ` |
| 233 | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| 234 | `tests/_parity_native.py:237: in require_native` |
| 235 | `    return load_native()` |
| 236 | `           ^^^^^^^^^^^^^` |
| 237 | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| 238 | `` |
| 239 | `so = None` |
| 240 | `` |

Raw verbatim (no prefix):

```
>           raise NativeExtensionRequired(
                "compiled memdio_rs_native extension not found (run 'maturin build' in "
                "memdio-rs or pip install the wheel); parity cannot be verified"
            )
E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified

tests/_parity_native.py:192: NativeExtensionRequired
______________________ ERROR at setup of test_crc32_c0_c6 ______________________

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
__________________ ERROR at setup of test_rs_blocks_three_way __________________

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

```
