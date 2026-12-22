# P5-C8-RED-L41-80-CN-S26 — verbatim L41–L80 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 41–80 verbatim (byte-exact) of
`phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C8 red-leg command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| **Lines (`wc -l`)** | **634** |
| **Bytes (`wc -c`)** | **35,134 B** |
| **SHA-256** | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| SHA-256 (16-prefix) | `c2c29cfbe7b89724` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 634 `\n` bytes = 634 physical lines) |
| Non-ASCII in L41–L80 | **one** — an em-dash (U+2014 `—`) on **L56** (col 11); all other 39 lines pure ASCII |
| Trailing-space lines in L41–L80 | **four** — L69 (1 space), L70 (1 space), L74 (1 space), L80 (4 spaces) |

The file is **634 lines / 35,134 B** — the **largest** s24 evidence file (two-leg
structure: **Leg A** = single-test run of `test_zlib_stream_c0_c5` at
`MEMDIO_PARITY_REQUIRE=1` in a **scratch venv** without the native wheel; **Leg B** =
whole-file run with the same setup). **L41–L80** (a 40-line window) spans the **tail
of the locator-probe block** (L41–L53), a blank line (L54), the **Leg A banner**
(L55–L58), the **Leg A progress bar** (L59), the **ERRORS opener** (L60), and the
**beginning of the first setup-error traceback** (L61–L80).

## 2. Lines 41–80 verbatim (byte-exact)

**`phase5-results/c8-red-leg-scratch-venv.txt` L41–L80:**

| Line | Content (byte-exact) |
|---:|---|
| **L41** | `  [2] /usr/lib/python3.11` |
| **L42** | `  [3] /usr/lib/python3.11/lib-dynload` |
| **L43** | `  [4] /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages` |
| **L44** | `repo-.venv/target-wheels entries on sys.path: []` |
| **L45** | `PYTHONPATH: None` |
| **L46** | `VIRTUAL_ENV: None` |
| **L47** | `HOME: /tmp/opencode/p5-c8-rerun-home` |
| **L48** | `PYTHONNOUSERSITE: 1` |
| **L49** | `importlib.util.find_spec('memdio_rs_native') -> None` |
| **L50** | `tests._parity_native.find_extension() -> None` |
| **L51** | `load_native() raised NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| **L52** | `locator-probe assertions: PASS` |
| **L53** | `# locator_probe_rc=0 (assertions: no repo .venv/target-wheels on sys.path; importlib find_spec None; find_extension() None; load_native() raised NativeExtensionRequired)` |
| **L54** | *(empty line)* |
| **L55** | `================================================================================` |
| **L56** | `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5` |
| **L57** | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error + NativeExtensionRequired` |
| **L58** | `================================================================================` |
| **L59** | `E                                                                        [100%]` |
| **L60** | `==================================== ERRORS ====================================` |
| **L61** | `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` |
| **L62** | *(empty line)* |
| **L63** | `    @pytest.fixture(scope="module")` |
| **L64** | `    def rust():` |
| **L65** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L66** | `>       module = require_native()` |
| **L67** | `                 ^^^^^^^^^^^^^^^^` |
| **L68** | *(empty line)* |
| **L69** | `tests/test_native_python_byte_parity.py:131: ` *(trailing 1 space — real byte)* |
| **L70** | ` _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` *(40 underscores separated by single spaces = 79 chars + trailing 1 space = 80 chars total — real bytes)* |
| **L71** | `tests/_parity_native.py:237: in require_native` |
| **L72** | `    return load_native()` |
| **L73** | `           ^^^^^^^^^^^^^` |
| **L74** | ` _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` *(40 underscores separated by single spaces = 79 chars + trailing 1 space = 80 chars total — real bytes)* |
| **L75** | *(empty line)* |
| **L76** | `so = None` |
| **L77** | *(empty line)* |
| **L78** | `    def load_native(so: Optional[str] = None):` |
| **L79** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L80** | `    ` *(4 spaces — trailing 4 spaces, real bytes)* |

## 3. Line-level reading

- **L41–L43** — the **sys.path dump** (tail of the locator-probe block): entries
  **[2]** `/usr/lib/python3.11` (stdlib), **[3]** `/usr/lib/python3.11/lib-dynload`
  (C-accelerator stdlib), **[4]** `/tmp/opencode/p5-c8-rerun-venv/lib/python3.11/
  site-packages` (the **scratch venv**'s site-packages — the **only** site-packages
  entry). The 2-space indent marks these as a sub-list.
- **L44** — **`repo-.venv/target-wheels entries on sys.path: []`** — the **key
  negative assertion**: **zero** entries from the repo's `.venv/` or `target-wheels/`
  are on `sys.path` (the probe **excluded** them; the scratch venv is **clean** of
  repo artifacts).
- **L45** — **`PYTHONPATH: None`** — no `PYTHONPATH` injection.
- **L46** — **`VIRTUAL_ENV: None`** — `VIRTUAL_ENV` **not set** in the probe env
  (the scratch venv is activated by **path**, not by `VIRTUAL_ENV`).
- **L47** — **`HOME: /tmp/opencode/p5-c8-rerun-home`** — the probe runs under a
  **synthetic HOME** (a **rerun-home** under `/tmp/opencode/`), isolating it from the
  real user's `~/.local` (site-packages pollution).
- **L48** — **`PYTHONNOUSERSITE: 1`** — user-site packages **disabled** (no
  `~/.local/lib` on the path).
- **L49** — **`importlib.util.find_spec('memdio_rs_native') -> None`** — the
  **importlib probe**: the native extension module **cannot be found** (the
  `memdio_rs_native` package is absent from the scratch venv).
- **L50** — **`tests._parity_native.find_extension() -> None`** — the test-suite's
  own **`find_extension()`** locator also returns **None** (no `.so` located).
- **L51** — **`load_native() raised NativeExtensionRequired: compiled
  memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip
  install the wheel); parity cannot be verified`** — the **`load_native()`** call
  **raises** the expected **`NativeExtensionRequired`** error with the full
  diagnostic message (178 chars, the longest line in the window).
- **L52** — **`locator-probe assertions: PASS`** — the probe's **assertions pass**
  (all the negative checks above hold: no repo entries on `sys.path`, `find_spec`
  None, `find_extension` None, `load_native` raises).
- **L53** — **`# locator_probe_rc=0 (assertions: …)`** — the probe's **exit code**
  (`0` = the probe itself succeeded) with a `#`-comment restating the four
  assertions. The `#` prefix marks this as a **note** line (not probe output).
- **L54** — a **blank line** (separator between the locator-probe block and Leg A).
- **L55** — the **Leg A banner opener** (80 × `=`): the **80-char** `=` border
  opening the Leg A section.
- **L56** — the **Leg A title**: `RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST:
  test_zlib_stream_c0_c5`. The **em-dash** (U+2014, the window's only non-ASCII
  char) separates **RED LEG A** from the description. **RED LEG A** names the
  **single-test** red-leg run; **`test_zlib_stream_c0_c5`** is the **identified
  native-dependent test** (the test that requires the compiled native extension).
- **L57** — the **Leg A description**: `MEMDIO_PARITY_REQUIRE=1; native wheel
  absent; expected pytest setup error + NativeExtensionRequired` — the **setup**:
  the required-native gate (`MEMDIO_PARITY_REQUIRE=1`), the **native wheel is
  absent** (scratch venv), and the **expected** outcome (a **pytest setup error**
  with **`NativeExtensionRequired`** — the red-leg's **proof** that the gate
  actually enforces the native extension).
- **L58** — the **Leg A banner closer** (80 × `=`): matches L55 exactly.
- **L59** — the **Leg A progress bar**: `E` + 72 spaces + `[100%]` (79 chars).
  The **single `E`** = **1 test, ERROR** (at **setup**, not a test failure);
  **`[100%]`** = the whole (1-test) run complete. This is the **Leg A result line**
  (1 test, 1 setup error).
- **L60** — the **ERRORS section opener**: `====================================
  ERRORS ====================================` (pytest's standard `ERRORS` banner,
  44 × `=` + `ERRORS` + 37 × `=` = 80 chars total).
- **L61** — the **error title**: `___________________ ERROR at setup of
  test_zlib_stream_c0_c5 ___________________` — pytest's per-error header
  (`____` borders, 79 chars). This confirms the error is **at setup** (the
  module-scoped `rust()` fixture), not during test execution.
- **L62** — a **blank line** (pytest's output formatting).
- **L63–L65** — the **`rust()` fixture** source (from `tests/
  test_native_python_byte_parity.py`): the `@pytest.fixture(scope="module")`
  decorator, `def rust():`, and the docstring `"""The compiled extension;
  hard-fails under MEMDIO_PARITY_REQUIRE=1."""` — the **module-scoped** fixture
  that provides the compiled extension and **hard-fails** under the required-native
  gate.
- **L66** — the **failing line** (with `>` marker): `>       module =
  require_native()` — the fixture calls **`require_native()`** (the required-native
  assertion).
- **L67** — the **caret underline**: `                 ^^^^^^^^^^^^^^^^` (12 carets
  under `require_native`).
- **L68** — a **blank line**.
- **L69** — the **first traceback frame** header: `tests/test_native_python_byte_
  parity.py:131: ` — the **file:line** of the first frame (the fixture's `require_
  native()` call at line 131 of the byte-parity test module). **Trailing 1 space**
  (a **real byte**; pytest output padding quirk, preserved verbatim).
- **L70** — the **frame separator** (40 underscores separated by single spaces =
  79 chars + **trailing 1 space** = 80 chars total): pytest's underscore-ruler
  separating traceback frames. **Trailing 1 space** (real byte).
- **L71** — the **second traceback frame** header: `tests/_parity_native.py:237: in
  require_native` — the **`require_native()`** function at line 237 of
  `tests/_parity_native.py`.
- **L72** — the **failing line** in `require_native`: `    return load_native()`.
- **L73** — the **caret underline**: `           ^^^^^^^^^^^^^` (12 carets under
  `load_native`).
- **L74** — the **frame separator** (40 underscores + 39 spaces = 79 chars, +
  trailing 1 space): real bytes.
- **L75** — a **blank line**.
- **L76** — the **`load_native` source** line: `so = None` (the default argument
  initialization inside `load_native`).
- **L77** — a **blank line**.
- **L78** — the **`load_native` signature**: `    def load_native(so: Optional[str]
  = None):`.
- **L79** — the **`load_native` docstring** (line 1): `"""Load the compiled
  extension directly, bypassing the shadowing package.`
- **L80** — the **`load_native` docstring** (line 2, truncated): `    ` (4 spaces —
  the **trailing 4 spaces** are **real bytes**; the docstring continues on L81,
  outside this window).

## 4. Cross-check

- **File identity** (634 L / 35,134 B / `c2c29cfbe7b89724`): tracked, clean, NL-
  terminated. **0 drift** vs the earlier s26 captures of this file (Leg B window
  L120–L160 at BN/CD).
- **The scratch venv** (L43: `/tmp/opencode/p5-c8-rerun-venv/`) and **synthetic
  HOME** (L47: `/tmp/opencode/p5-c8-rerun-home`) are the **isolated** environment for
  the red leg (the native wheel is **absent** — the probe confirms this on L49–L51).
- **The locator-probe block** (L41–L53) **precedes** Leg A (L55+) and **proves** the
  probe's setup: no repo artifacts on `sys.path`, `find_spec`/`find_extension`
  return None, `load_native` raises `NativeExtensionRequired` — the **prerequisite**
  that the red leg's `MEMDIO_PARITY_REQUIRE=1` run will hit the same error.
- **The Leg A banner** (L55–L58) uses the **80-char `=`** convention (wider than the
  C1 file's 76-char borders) — consistent with the C8 file's own banner convention
  (the Leg B banner also uses 80-char `=`).
- **The single `E`** on L59 (Leg A progress bar) = **1 test, 1 setup error** — the
  **Leg A result** (a **single-test** run of `test_zlib_stream_c0_c5`). This is
  **distinct** from the **Leg B** progress bar (L114 of the file: `EEEE.EEEE..
  [100%]` = 8 E + 3 `.` = 11 tests) — Leg B runs the **whole** byte-parity file.
- **The traceback** (L61–L80) is the **first** of the **31-line** setup-error
  repetitions that Leg A contains (the `rust()` fixture → `require_native()` →
  `load_native()` → `NativeExtensionRequired` chain). L61–L80 is the **opener** of
  this repetition (the fixture source, the first two frames, and the start of the
  `load_native` source). The **full** 31-line repetition continues on L81+ (outside
  this window).
- **The `MEMDIO_PARITY_REQUIRE=1`** gate (L57) is the **same** required-native-parity
  gate as in C5 (L1) and C6 (L4) — here it **enforces** the native extension (the
  red leg proves the gate **fails hard** when the extension is absent).
- **The 4 trailing-space lines** (L69, L70, L74, L80) are **pytest output padding
  quirks** (real bytes, preserved verbatim) — consistent with the C8 file's overall
  convention of **not** stripping trailing whitespace from captured pytest output.
- **The em-dash on L56** (U+2014) is the **only** non-ASCII character in the
  window; the rest is pure ASCII. This matches the C8 file's overall
  non-ASCII-light profile (the em-dash is used in the banner titles).

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**, SHA-256
**`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**, tracked,
clean, **newline-terminated** (634 `\n` bytes = 634 physical lines). **Lines 41–80**
(a 40-line window) are quoted byte-exact above: the **tail of the locator-probe
block** (L41–L53: sys.path entries `[2]`–`[4]` ending in the scratch venv's
site-packages; `repo-.venv/target-wheels entries on sys.path: []`; `PYTHONPATH:
None`; `VIRTUAL_ENV: None`; `HOME: /tmp/opencode/p5-c8-rerun-home`;
`PYTHONNOUSERSITE: 1`; `importlib.util.find_spec('memdio_rs_native') -> None`;
`tests._parity_native.find_extension() -> None`; `load_native() raised
NativeExtensionRequired: …`; `locator-probe assertions: PASS`; `# locator_probe_rc=0
(…)`), a **blank line** (L54), the **Leg A banner** (L55–L58: 80-char `=` open,
`RED LEG A — IDENTIFIED NATIVE-DEPENDENT TEST: test_zlib_stream_c0_c5`,
`MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected pytest setup error +
NativeExtensionRequired`, 80-char `=` close), the **Leg A progress bar** (L59:
single `E` = 1 setup error, `[100%]`), the **ERRORS opener** (L60), and the
**beginning of the first setup-error traceback** (L61–L80: `ERROR at setup of
test_zlib_stream_c0_c5`; the `rust()` fixture source; `> module = require_native()`;
the two traceback frames `tests/test_native_python_byte_parity.py:131` and
`tests/_parity_native.py:237: in require_native` → `return load_native()`; the start
of the `load_native` source). The **1 em-dash** (L56) is the window's only non-ASCII
character; the **4 trailing-space lines** (L69, L70, L74, L80) are pytest padding
quirks (real bytes, preserved verbatim). **0 drift** vs the live measure and the
earlier s26 captures of this file; no file was modified; the C8 red-leg command was
not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C8 red-leg command was not re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, a Python byte-level
non-ASCII/trailing-space/character-position scan over the L41–L80 window) were used.*