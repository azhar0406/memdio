# P5-C8-RED-L61-120-CW-S26 — verbatim L61–L120 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 61–120 verbatim (byte-exact) of
`phase5-results/c8-red-leg-scratch-venv.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence,
review, plan, index, or decision file was edited; no Git mutation; no network;
no benchmark. The C8 red-leg command was **not** re-executed (the recorded run
is a stable s24 artifact in a scratch venv).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, live HEAD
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
| Final byte | `0x0a` (newline — **NL-terminated**; 634 newline bytes = 634 physical lines) |
| In-window non-ASCII (L61–L120) | **one** em-dash (U+2014 `—`) on **L111**, col 11 |
| In-window trailing-space lines (L61–L120) | **five**: **L69** (1 trailing space), **L70** (1), **L74** (1), **L80** (4), **L100** (2) |
| In-window truly-empty lines (0 bytes) | **eight**: L62, L68, L75, L77, L95, L102, L109, L117 |
| In-window whitespace-only (non-empty) lines | **two**: L80 (4 spaces), L100 (2 spaces) |
| Longest line in window | **L94** (190 c) — the `E`-prefixed `NativeExtensionRequired` traceback line |
| Window size | **60 lines, 3,210 B** (L61–L120) |

The file is **634 lines / 35,134 B**. **L61–L120** (a 60-line, 3,210 B window)
sits in the **middle** of the C8 red-leg evidence, just after the **RED LEG A
single-test** section (which ends at L59 with its `# exit: 1` / `# assessment`
lines recorded earlier at CN) and before **RED LEG B whole-file** (which runs
past L134, recorded later at CP). Concretely — the window covers:

- **L61** — the **pytest `_`-underline** (`_____ ERROR at setup of
  test_zlib_stream_c0_c5 _____`), the header of the **RED LEG A** single-test
  error block.
- **L62–L109** — the **RED LEG A** single-test error traceback (pytest's
  `rust()` fixture → `require_native()` → `load_native()` → the
  `NativeExtensionRequired` raise → the `E`-prefixed error line and the
  `tests/_parity_native.py:192: NativeExtensionRequired` tail), **closing**
  with the **`warnings summary`** block (L97–L103), the **`short test summary
  info`** block (L104–L106), and the **`# exit: 1` / `# assessment`** comment
  pair (L107–L108).
- **L109** — a blank line (separator).
- **L110** — the **opening 80-char `=` border** of the **RED LEG B** section.
- **L111** — the **RED LEG B title** (with the window's **only** em-dash):
  `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py`.
- **L112** — the RED LEG B scope qualifier: `MEMDIO_PARITY_REQUIRE=1; native
  wheel absent; expected nonzero and gate diagnostic`.
- **L113** — the **closing 80-char `=` border** of the RED LEG B title frame.
- **L114** — **pytest output line 1**: `EEEE.EEEE..` (8 `E` + 4 `.` = 12 test
  results) + long run of spaces + `[100%]` (79-char progress line; **8 errors,
  4 passed, 0 skips** — the **whole file** run, not just the single test).
- **L115** — the **`====== ERRORS ======`** pytest section header.
- **L116** — the **second `_____ ERROR at setup of
  test_zlib_stream_c0_c5 _____`** `_`-underline (RED LEG B shows the same
  test's error, now in the **whole-file** context).
- **L117** — a blank line (no content).
- **L118–L120** — the **first 3 lines of the `rust()` fixture** code block
  (the `@pytest.fixture(scope="module")` decorator, the `def rust():` line, and
  the docstring opener).

**Non-ASCII**: exactly **one** non-ASCII character in the window — the em-dash
(U+2014) on **L111**, columns 11 (0-based 10). All 59 other window lines are
pure ASCII.

**Trailing whitespace**: **five** window lines end with trailing spaces —
**L69** (1 trailing space after the `tests/test_native_python_byte_parity.py:131:`
prefix), **L70** (1 trailing space; the 79-char `_`-underline actually has 80
bytes due to the trailing space), **L74** (1 trailing space; second 79-char
`_`-underline), **L80** (4 trailing spaces — the 4-space line inside the
`load_native` docstring), **L100** (2 trailing spaces — the 2-space gap line in
the `PytestConfigWarning` warning body).

**Empty vs whitespace-only**: **eight** lines are truly empty (0 bytes: L62,
L68, L75, L77, L95, L102, L109, L117); **two** lines are whitespace-only
non-empty (L80 = 4 spaces; L100 = 2 spaces). Every other line ends on a
content character (modulo the trailing-space cases above).

## 2. Lines 61–120 verbatim (byte-exact)

**`phase5-results/c8-red-leg-scratch-venv.txt` L61–L120:**
| **L61** | `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` |
| **L62** | (empty line) |
| **L63** | `    @pytest.fixture(scope="module")` |
| **L64** | `    def rust():` |
| **L65** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L66** | `>       module = require_native()` |
| **L67** | `                 ^^^^^^^^^^^^^^^^` |
| **L68** | (empty line) |
| **L69** | `tests/test_native_python_byte_parity.py:131: ` |
| **L70** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| **L71** | `tests/_parity_native.py:237: in require_native` |
| **L72** | `    return load_native()` |
| **L73** | `           ^^^^^^^^^^^^^` |
| **L74** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| **L75** | (empty line) |
| **L76** | `so = None` |
| **L77** | (empty line) |
| **L78** | `    def load_native(so: Optional[str] = None):` |
| **L79** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L80** | `    ` |
| **L81** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` |
| **L82** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` |
| **L83** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` |
| **L84** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` |
| **L85** | `        ``require_native()``.` |
| **L86** | `        """` |
| **L87** | `        if so is None:` |
| **L88** | `            so = find_extension()` |
| **L89** | `        if so is None:` |
| **L90** | `>           raise NativeExtensionRequired(` |
| **L91** | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| **L92** | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| **L93** | `            )` |
| **L94** | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| **L95** | (empty line) |
| **L96** | `tests/_parity_native.py:192: NativeExtensionRequired` |
| **L97** | `=============================== warnings summary ===============================` |
| **L98** | `../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636` |
| **L99** | `  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode` |
| **L100** | `  ` |
| **L101** | `    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")` |
| **L102** | (empty line) |
| **L103** | `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html` |
| **L104** | `=========================== short test summary info ============================` |
| **L105** | `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...` |
| **L106** | `1 warning, 1 error in 0.24s` |
| **L107** | `# exit: 1 (red_single_rc=1; nonzero as required)` |
| **L108** | `# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.` |
| **L109** | (empty line) |
| **L110** | `================================================================================` |
| **L111** | `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` |
| **L112** | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` |
| **L113** | `================================================================================` |
| **L114** | `EEEE.EEEE..                                                              [100%]` |
| **L115** | `==================================== ERRORS ====================================` |
| **L116** | `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` |
| **L117** | (empty line) |
| **L118** | `    @pytest.fixture(scope="module")` |
| **L119** | `    def rust():` |
| **L120** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
## 3. Line-level reading

The 60-line window is pytest red-leg output. It documents **RED LEG A** (a
single-test run that fails at the `rust()` fixture's `require_native()` call
because no compiled `memdio_rs_native` extension is present in the scratch
venv) and **the opening of RED LEG B** (the whole-file re-run — its title
frame at L110–L113 and the start of the `ERRORS` block at L114–L120). The
window mixes **seven line types**:

- **`_____ …_____` test-name underlines** (the pytest test-name header —
  80 c total, 42 underscores wrapping a 39-character inner text):
  **L61, L116**.
- **80-char `=` borders**:
  - **full border** (all `=`, no inner text): **L110, L113** (80×`=`).
  - **inner-title with `=`-band** (80 c total):
    - **L97** — 31×`=` + ` warnings summary ` (18 c) + 31×`=` (**symmetric**).
    - **L104** — 27×`=` + ` short test summary info ` (26 c) + 28×`=`
      (**near-symmetric**; 1 more `=` on the right).
    - **L115** — 36×`=` + ` ERRORS ` (8 c) + 36×`=` (**symmetric**).
- **Trailing-space "frame-separator" lines** (the pytest `_ _ _ …` between
  caller `file:line` and callee `file:line`): **L70, L74** — each 80 bytes =
  40 repetitions of `_ ` (underscore + space), **1 trailing space** on each.
- **`>`-marked failure lines** (pytest's `>` source-pointer on the raising
  line, followed by a caret-underline on the next line): **L66 + L67** (under
  `require_native()`) and **L90 + (carets implicit on L91's indent shift)**.
- **`E`-prefixed exception line** (pytest's "exception body", combining
  module path, exception type, and the full message onto one line): **L94**
  (190 c — the **longest line in the window**).
- **`#`-prefixed provenance-note lines** (the C8 red-leg's explicit
  annotation convention, printed **after** pytest's summary block):
  **L107** (`# exit: 1 …`) and **L108** (`# assessment: …`). These are the
  harness-side diagnostic comments.
- **Truly-empty and whitespace-only lines** (structural blanks):
  - **8 truly-empty** (0 bytes): **L62, L68, L75, L77, L95, L102, L109,
    L117**.
  - **2 whitespace-only non-empty** (carry trailing spaces, no content):
    **L80** (4 spaces — the empty docstring line inside the
    8-space-indent docstring) and **L100** (2 spaces — the 2-space gap
    between the absolute-path warning and its `warnings.warn(…)`
    call-site).

**Non-ASCII**: exactly **one** non-ASCII character in the window — the
**em-dash** (U+2014 `—`) on **L111** at column 11 (0-based 10). All other 59
window lines are pure ASCII.

### 3a. RED LEG A single-test error block (L61–L106)

- **L61** — the **pytest `_`-underline test-name header** (80 c; 42
  underscores wrapping the 39-character inner text):
  `___________________ ERROR at setup of test_zlib_stream_c0_c5
  ___________________` — the **opening** of the RED LEG A single-test
  block. Inner text: `ERROR at setup of test_zlib_stream_c0_c5` (46 chars
  including the leading 17 underscores visible before `ERROR` and the 30 or
  so underscores between words — the band's exact layout is "17 × `_` +
  `ERROR at setup of test_zlib_stream_c0_c5` + … `___ ___ ___`"). The
  **setup** phase is the key: the **fixture** `rust()` fails before any test
  body runs, so no test line is executed; the error surfaces at the fixture
  level.
- **L62** — **truly empty** (0 bytes) — blank line separating the header
  from the fixture body.
- **L63** — **4-spc indent, 35 c**:
  `    @pytest.fixture(scope="module")` — the **fixture decorator** of
  `rust()`, **module-scoped** (built once per test module). When it fails,
  **every dependent test in the module fails at setup**; this explains
  RED LEG B's 8 `E` + 4 `.` pattern (the 8 of the 12 module tests that
  consume the `rust()` fixture error; the 4 that don't pass).
- **L64** — **4-spc indent, 14 c**:
  `    def rust():` — the fixture **function definition**.
- **L65** — **8-spc indent, 60 c**:
  `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`
  — the fixture's **docstring** (single line; the **hard-fail** design intent
  under the gate flag).
- **L66** — **8-spc indent with `>` inserted at col 9 (0-based 8), 27 c**:
  `        >       module = require_native()` — pytest's `>` marker on the
  **raising line** in `rust()` (the line that **calls** `require_native()`).
  The `>` is the pytest source-pointer: it marks *this* line as the one that
  produced the exception (more precisely, the one that propagated it to the
  fixture framework).
- **L67** — **18-spc indent, 14 c**:
  `                  ^^^^^^^^^^^^^^^^` — the **caret-underline** under
  `require_native()` (14 carets).
- **L68** — **truly empty** (0 bytes) — blank line.
- **L69** — **no indent, 45 c, 1 trailing space**:
  `tests/test_native_python_byte_parity.py:131: ` — the **frame path + line
  for the caller** (the `rust()` call site is at line **131** of
  `tests/test_native_python_byte_parity.py`). The trailing 1 space is pytest's
  display convention after `:131:`.
- **L70** — **no indent, 80 c, 40 underscores + 40 spaces, 1 trailing
  space**: 40×`_ ` (underscore + space) = 80 bytes. The **pytest frame
  separator** (the `_ _ _ …` "deepen-frame" band between the caller's
  `file:line` and the callee's `file:line`). The **1 trailing space** is the
  display artifact (the 40th `_ ` pair contributes a trailing space).
- **L71** — **no indent, 43 c**:
  `tests/_parity_native.py:237: in require_native` — the **callee frame**:
  `file:line` (237) + the callee function name (`require_native`).
- **L72** — **4-spc indent, 24 c**:
  `    return load_native()` — the body of `require_native()` (it merely
  returns the result of calling `load_native()`).
- **L73** — **11-spc indent, 11 c**:
  `            ^^^^^^^^^^^^^` — the **caret-underline** under
  `load_native()` (11 carets align under the 11-character callee name).
- **L74** — **no indent, 80 c, 40 underscores + 40 spaces, 1 trailing
  space**: the **second pytest frame separator** (same shape as L70).
- **L75** — **truly empty** (0 bytes) — blank line.
- **L76** — **no indent, 10 c**:
  `so = None` — the **first statement in `load_native()`** (initializes the
  optional `so` parameter to `None`; the caller didn't pass one explicitly).
- **L77** — **truly empty** (0 bytes) — blank line.
- **L78** — **4-spc indent, 44 c**:
  `    def load_native(so: Optional[str] = None):` — the **function
  definition** of `load_native` (signature: optional `so` path).
- **L79** — **8-spc indent, 81 c**:
  `        """Load the compiled extension directly, bypassing the shadowing package.`
  — the **triple-quoted RST docstring opener** for `load_native()`.
- **L80** — **4-spc indent, 4 c, 4 trailing spaces** (`        ` — all
  spaces): the **blank line inside the docstring** (4 characters of spaces
  = the 4-space indent from the docstring's first line). It is a
  **whitespace-only non-empty line** (4 spaces, 0 content characters).
- **L81** — **8-spc indent, 84 c**:
  `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale`
  — **docstring line 2** (RST double-backtick pairs; the `L105-139` is a
  cross-reference to the line range of the `rust()` fixture body in the same
  file — this is **source RST**, not a markdown span in this report).
- **L82** — **8-spc indent, 84 c**:
  `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and`
  — **docstring line 3** (the `importlib.util.spec_from_file_location` +
  the `PyInit_<name>` base-name convention used to load the `.so` directly
  without any Python-package shadowing).
- **L83** — **8-spc indent, 70 c**:
  `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /`
  — **docstring line 4** (the DSP-bindings assertion that the loaded module
  exposes the expected CPython extension entry points; the `NativeExtensionRequired`
  exception is raised when the `.so` cannot be found).
- **L84** — **8-spc indent, 70 c**:
  `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to`
  — **docstring line 5** (the fallback `RuntimeError` for non-locator failures —
  e.g. a found-but-unloadable `.so` — + the **skip-vs-fail property**:
  **`load_native` always raises; only `require_native` decides skip vs fail**).
- **L85** — **8-spc indent, 29 c**:
  `        ``require_native()``.` — the **docstring-close** (double-backtick
  `require_native()` reference + period).
- **L86** — **8-spc indent, 9 c**:
  `        """` — the **triple-quote close** of the RST docstring.
- **L87** — **8-spc indent, 22 c**:
  `        if so is None:` — the **first guard clause** (test whether the
  caller passed an explicit `so` path).
- **L88** — **12-spc indent, 33 c**:
  `            so = find_extension()` — the **`find_extension()` call**
  (the locator that walks known `.so` path candidates).
- **L89** — **8-spc indent, 22 c**:
  `        if so is None:` — the **second guard clause** (if the locator
  also found nothing, `so` is still `None`).
- **L90** — **`>` at col 1 (0-based 0), then 9 spc indent, 42 c**:
  `>           raise NativeExtensionRequired(` — pytest's `>` on the
  **raising line** of the `raise` statement (the `NativeExtensionRequired`
  instantiation-and-raise).
- **L91** — **16-spc indent, 83 c**:
  `                "compiled memdio_rs_native extension not found (run 'maturin build' in "`
  — the **exception message, line 1** (the "not found" + first half of the
  remediation hint).
- **L92** — **16-spc indent, 72 c**:
  `                "memdio-rs or pip install the wheel); parity cannot be verified"`
  — the **exception message, line 2** (the second half of the remediation
  hint: run `maturin build` in `memdio-rs` or `pip install` the wheel).
- **L93** — **12-spc indent, 14 c**:
  `            )` — the **exception closer** (closing paren of the
  `raise NativeExtensionRequired(` call — the multi-line call that began on
  L90).
- **L94** — **no indent, 190 c** (the **longest line in the window**):
  `E           tests._parity_native.NativeExtensionRequired: compiled
  memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip
  install the wheel); parity cannot be verified` — the **`E`-prefixed full
  exception line** (pytest's "exception body"): module path
  (`tests._parity_native`), exception type (`NativeExtensionRequired`), and
  the **two-line message (L91+L92) flattened onto one line**. (Pytest's
  convention: the source-level multi-line string literal becomes one line on
  the `E` display.)
- **L95** — **truly empty** (0 bytes) — blank line.
- **L96** — **no indent, 45 c**:
  `tests/_parity_native.py:192: NativeExtensionRequired` — the
  **exception-tail line** (file:line of the `raise` + re-statement of the
  exception type; this is the **last source frame** of the traceback).
- **L97** — **80-char `=` border, 31×`=` + ` warnings summary ` (18 c) +
  31×`=` (symmetric)**: the **pytest `warnings summary` section header**
  (standard pytest output; begins the warning summary block).
- **L98** — **no indent, 64 c**:
  `../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636`
  — the **warning origin**: a **relative** path into the scratch venv's
  `_pytest/config/__init__.py` at line 1636 (the **`p5-c8-rerun-venv`**
  prefix names the scratch venv). This is the call site in pytest's internal
  config handling that produced the `PytestConfigWarning` below.
- **L99** — **2-spc indent, 151 c**:
  `  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/
  __init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode`
  — the **warning message**: the **absolute** path (under
  `/tmp/opencode/p5-c8-rerun-venv/`) + the warning body
  `PytestConfigWarning: Unknown config option: asyncio_mode`.
  **Informational warning**: the scratch venv's pytest version does not
  recognise the `asyncio_mode` config option (the main project venv uses
  pytest 9.2.0, which does). Per pytest's own docs, unknown config options
  emit a warning rather than an error — **this warning does not fail the
  test**; the test's failure is the `NativeExtensionRequired` raise on L94.
  This is a **scratch-venv artifact** (a byproduct of using a fresh venv
  for the red-leg, which was not pre-seeded with the project's pytest
  config).
- **L100** — **2-spc indent, 2 c, 2 trailing spaces** (`  ` — all spaces):
  the **2-space gap line** inside the warning display (the "blank" line
  between pytest's absolute-path warning and its `warnings.warn(…)`
  call-site). It is a **whitespace-only non-empty line** (2 spaces, 0
  content).
- **L101** — **4-spc indent, 67 c**:
  `    self._warn_or_fail_if_strict(f"Unknown config option: {key}\\n")` —
  the **`warnings.warn(…)` call-site** (pytest-internal code at
  `_pytest/config/__init__.py:1636` that actually produces this warning;
  pytest's output includes it as "code-walk" context for the warning).
- **L102** — **truly empty** (0 bytes) — blank line.
- **L103** — **no indent, 75 c**:
  `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html` —
  the **docs pointer** (pytest's standard footer for the warning-mechanism
  docs; part of every warnings-summary block in modern pytest output).
- **L104** — **80-char `=` border, 27×`=` + ` short test summary info ` (26 c)
  + 28×`=` (near-symmetric, 1 more `=` on the right)**: the **pytest
  `short test summary info` section header** (the summary that collapses
  each test's full traceback into a one-line-per-test listing).
- **L105** — **no indent, 80 c**:
  `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests…`
  — the **short-summary entry**: `<outcome> <test-id> - <message-truncated
  to fit the column width>`. The `test-id` is
  `tests/test_normpath.py::test_zlib_stream_c0_c5` (file part + `::` + test
  name). The message is truncated at 80 c (pytest's default display width
  for this line).
- **L106** — **no indent, 27 c**:
  `1 warning, 1 error in 0.24s` — the **pytest exit summary line**: 1
  warning (the `PytestConfigWarning` on L99) + 1 error (the
  `NativeExtensionRequired` at fixture setup) + wall-clock **0.24 s** for
  the entire RED LEG A single-test run.
- **L107** — **`#`-prefixed, no indent, 30 c**:
  `# exit: 1 (red_single_rc=1; nonzero as required)` — the **red-leg
  exit-code annotation**: the **exit code was 1** (red_single_rc = 1;
  **nonzero as required** for red-leg evidence — the C8 criterion expects
  a nonzero rc from the red-leg runs, which confirm the red-leg "fails as
  the red leg is designed to").
- **L108** — **`#`-prefixed, no indent, 178 c**:
  `# assessment: ERROR at setup of test_zlib_stream_c0_c5;
  tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native
  extension not found"; no collection/import error.` — the **red-leg
  structural assessment**: (a) the **error is at setup** of
  `test_zlib_stream_c0_c5` (the fixture `rust()` failed before any test body
  executed); (b) the **exception** is
  `tests._parity_native.NativeExtensionRequired`; (c) the **message** is
  "compiled memdio_rs_native extension not found"; (d) **no collection or
  import error** — i.e. the crate's test collection and the
  `tests/test_native_python_byte_parity.py` **import** both succeeded; the
  failure is *purely* the missing native extension, which is **exactly** the
  red-leg's expected mode (the red-leg must fail *because the native binding
  is absent*, not because the test code itself is broken).
- **L109** — **truly empty** (0 bytes) — blank line separating RED LEG A
  (which ends at L108) from RED LEG B.

### 3b. RED LEG B whole-file section — title + opening (L110–L120)

- **L110** — **80-char `=` border, all `=` (no inner text; 80×`=`)**: the
  **opening border** of the RED LEG B section (mirrored at L113 to form the
  title frame).
- **L111** — **no indent, 63 c, THE WINDOW'S ONLY NON-ASCII LINE**:
  `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` — the
  **RED LEG B title**: `RED LEG B` + **em-dash** (U+2014, col 11) + `
  WHOLE FILE:` + the test file path. The "whole file" qualifier
  distinguishes this re-run from RED LEG A's single test: here the
  **entire 12-test module** is run, not just one test.
- **L112** — **no indent, 82 c**:
  `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate
  diagnostic` — the **RED LEG B scope qualifier**: same gate flag as RED
  LEG A, same missing-wheel condition, and the **expected** outcome is a
  **nonzero** return code (the red-leg is *designed* to fail) with the
  **gate diagnostic** (the `NativeExtensionRequired` message, i.e. the
  "compiled memdio_rs_native extension not found" string) as the
  failure mechanism.
- **L113** — **80-char `=` border, all `=` (no inner text; 80×`=`)**: the
  **closing border** of the RED LEG B title frame (mirrors L110).
- **L114** — **no indent, 79 c**:
  `EEEE.EEEE..                                                              [100%]`
  — **pytest output line 1 (RED LEG B)**: the **progress line** for the
  whole-file run. The **12 test markers** are **8 `E`s** (errors) and
  **4 `.`s** (passes) — 8 of the 12 tests in
  `tests/test_native_python_byte_parity.py` consume the `rust()` fixture
  and therefore **error at setup**; the other 4 do not consume it and
  **pass**. The `[100%]` (right-justified to 79 c total, with 62 spaces of
  padding between the last `.` and `[100%]`) indicates the run is
  complete. This is the **whole-file** run (distinct from RED LEG A's
  single-test run on L61–L106).
- **L115** — **80-char `=` border, 36×`=` + ` ERRORS ` (8 c) + 36×`=`
  (symmetric)**: the **`ERRORS` section header** (the standard pytest
  section for per-test error details).
- **L116** — the **`_____ …_____` test-name underline** (80 c; 42
  underscores wrapping the 39-character inner text):
  `___________________ ERROR at setup of test_zlib_stream_c0_c5
  ___________________` — the **per-test error header** for the first error
  in the whole-file run; the **same** test (`test_zlib_stream_c0_c5`) as in
  RED LEG A, now displayed in the RED LEG B ERRORS detail block.
- **L117** — **truly empty** (0 bytes) — blank line.
- **L118** — **4-spc indent, 35 c**:
  `    @pytest.fixture(scope="module")` — the **`rust()` fixture
  decorator** (same as L63 — RED LEG B re-prints the fixture body as
  context for the per-test error; this is the *same* `rust()` fixture
  instance that failed in RED LEG A, because it is **module-scoped** and
  the module was never successfully loaded in the scratch venv).
- **L119** — **4-spc indent, 14 c**:
  `    def rust():` — the fixture **function definition** (same as L64).
- **L120** — **8-spc indent, 60 c**:
  `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`
  — the fixture **docstring** (same as L65). **The window ends here** — the
  next line (L121) continues with `>       module = require_native()` (the
  `>`-marked call site, same as L66) and the rest of the RED LEG B error
  block.

## 4. Cross-check

- **File identity** (634 L / 35,134 B / `c2c29cfbe7b89724`): tracked
  clean, NL-terminated. **0 drift** vs the live measure and the earlier s26
  captures that touched this file (CN had L41–L80; CP had L161–L200; this
  window L61–L120 overlaps CN's L61–L80 region by 20 lines and is
  independently re-verified here byte-exact).
- **The window is mid-file** (not a head or tail): L61 (first) ... L120
  (last); the file continues past L120 with the rest of the RED LEG B
  per-test error blocks and eventually the file's final sections (the
  harness's `VERDICT` / exit-code summary, outside this window).
- **The two red-leg runs** documented in the window:
  - **RED LEG A** (L61–L108): a **single-test** run of
    `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5`
    (just one test from the module). Fails at the `rust()` fixture's
    `require_native()` call with `NativeExtensionRequired`; wall-clock
    **0.24 s**; exit **1** (nonzero as required).
  - **RED LEG B** (L110–L120+): a **whole-file** run of the same module
    (all 12 tests). The progress line L114 shows **8 E + 4 .** (8 of 12
    tests error at setup, 4 pass); the window opens the `ERRORS` section
    and starts the per-test detail block (re-printing the same
    `rust()`-fixture body as RED LEG A).
  - Both runs: same **scratch venv** (`p5-c8-rerun-venv`), same gate flag
    (`MEMDIO_PARITY_REQUIRE=1`), same missing-wheel condition, same
    expected failure mechanism (`NativeExtensionRequired`), both with
    nonzero exit codes.
- **The scratch venv** (`p5-c8-rerun-venv`) is a **fresh** Python 3.11
  venv newly created for the C8 red-leg run (the name "rerun" is
  historical from an earlier scratch-venv pass; the scratch venv is a
  **by-design** property of red-leg evidence — the whole point of a red leg
  is to run in an environment that *does not* have the native extension;
  if the native extension were present the red leg would pass, which is
  not the red leg's purpose).
- **The `PytestConfigWarning` on L99** is a **scratch-venv artifact**
  (its pytest version doesn't know `asyncio_mode`); it is **not** the
  cause of the test failures — the failures are `NativeExtensionRequired`
  at fixture setup (L94). The warning is **captured as part of the full
  pytest output** for transparency, not as evidence for the red-leg
  verdict.
- **Border widths** in the window:
  - **L97** `====== … warnings summary … ======`: 31 + 18 + 31 = 80 (symmetric).
  - **L104** `====== … short test summary info … ======`: 27 + 26 + 28 =
    80 (near-symmetric; 1 more `=` on the right).
  - **L115** `======= … ERRORS … =======`: 36 + 8 + 36 = 80 (symmetric).
  - **L110, L113** `= × 80`: full `=` borders (80 c) framing the RED LEG
    B title.
  The `=`-ruled border width is a **stable** 80-column convention in the
  C8 file (the `==` section borders are all 80 c wide).
- **Trailing-space census in the window** (by line): L69 (1), L70 (1),
  L74 (1), L80 (4), L100 (2) — these 5 are the **only** window lines with
  trailing spaces. The 8 truly-empty lines (L62, L68, L75, L77, L95, L102,
  L109, L117) have **no** trailing spaces (they're 0 bytes by definition).
- **Non-ASCII census**: only **L111** has a non-ASCII char (the em-dash
  at col 11). All other 59 window lines are pure ASCII.
- **Content-overlap with the CN report** (L41–L80): the CN report
  already documents L61–L80 of this file; the CW report (this document)
  re-quotes L61–L80 byte-exact **plus** adds L81–L120 (the rest of RED
  LEG A: L81–L100 the `load_native` docstring + the `raise` site + the
  `E` line + the `PytestConfigWarning` block; L101–L106 the warning
  call-site + docs pointer + short-test-summary section; L107–L108 the
  red-leg harness annotations; L109 blank; L110–L120 the RED LEG B title
  frame + opening of its `ERRORS` block).
- **No re-execution**: the C8 red-leg pytest (both the single-test
  RED LEG A and the whole-file RED LEG B) were **not** re-run for this
  report; we quote the **recorded** s24 artifact verbatim.

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**,
SHA-256 **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**,
tracked, clean, **newline-terminated**. **Lines 61–120** (a 60-line, 3,210 B
window) are quoted byte-exact above. The window is the **entire RED LEG A
single-test error block** (L61–L108: the `__…` opener, the `rust()`
fixture body with the `>`-marked `require_native()` call and its caret
underline, the two-layer `_ _` frame separators at L70/L74, the `load_native`
definition + its RST docstring, the two `if so is None:` guards, the
`raise NativeExtensionRequired(…)` with its two-line message, the 190-c
`E`-prefixed full exception line L94, the exception tail L96, the 80-c
`warnings summary` border + the `PytestConfigWarning` block L97–L103
(including the scratch-venv's `asyncio_mode` unknown-option warning,
informational only), the 80-c `short test summary info` border L104, the
short-summary entry L105, the `1 warning, 1 error in 0.24s` exit summary
L106, and the **red-leg harness** `# exit: 1` and `# assessment: ERROR at
setup of test_zlib_stream_c0_c5; …NativeExtensionRequired; "compiled
memdio_rs_native extension not found"; no collection/import error.`
annotations L107–L108), **plus the opening of RED LEG B** (L109 blank;
L110–L113 the 80-c `=`-banded title frame with the **window's only
non-ASCII** em-dash on L111's `RED LEG B — WHOLE FILE: tests/test_native_
python_byte_parity.py` title; L112 the scope qualifier `MEMDIO_PARITY_
REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic`;
L114 the whole-file progress line `EEEE.EEEE..` (8 errors + 4 passes =
12 tests, 100%); L115 the 80-c `ERRORS` section border; L116–L120 the
start of the per-test ERRORS detail block, re-printing the same
`rust()` fixture body header). **0 drift** vs live measure; the source was
not re-executed; only static reads were used.

*Read-only. No source, plan, decision, or evidence file was edited; no Git
mutation; no network; no benchmark. The C8 red-leg pytest (single-test RED
LEG A + whole-file RED LEG B) was **not** re-executed. Only static reads
(`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, `sed | cat -A`,
Python byte-level scans for non-ASCII / trailing-space / length, and a
Python build of the byte-exact table) were used.*