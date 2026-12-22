# P5-C8-RED-L61-120-BV-S26 — verbatim L61–L120 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 61–120 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C8 red-leg command was
**not** re-executed (the scratch venv was not rebuilt).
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
| Final byte | `\n` (newline-terminated; 634 `\n` bytes = 634 physical lines) |
| Non-ASCII in L61–L120 | **1 em-dash** (U+2014 `—`) on **L111**; L61–L110 and L112–L120 are pure ASCII |
| Trailing-space lines in L61–L120 | **L69** (1 space), **L70** (1 space, pytest separator), **L74** (1 space, pytest separator), **L80** (4 spaces, docstring continuation), **L100** (2 spaces, indented blank inside the warnings summary) |

The file is 634 lines; **L61–L120** is a **60-line** interior window (starts L61, ends L120 — neither
thead file start nor end). This window is **structurally pivotal**: it captures the
**complete single-test red output** (L61–L108) and then the **RED LEG B banner opening** (L110–L113)
that introduces a **whole-file scope** capture of `test_native_python_byte_parity.py` (L114–L120 and
beyond). The window ends mid-banner, mid-traceback.

## 2. Lines 61–120 verbatim (byte-exact)

Table 2a–Table 2c split the window into three sub-blocks for readability; the line numbers are
contiguous and unbroken (L61→L96, L97→L109, L110→L120).

### 2a. L61–L96 — the single-test ERROR-at-setup traceback (Leg A scope)

| Line | Content (byte-exact) | Trailing-space? |
|---:|---|---|
| **L61** | `_________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` | no |
| **L62** | *(empty line)* | no |
| **L63** | `    @pytest.fixture(scope="module")` | no |
| **L64** | `    def rust():` | no |
| **L65** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` | no |
| **L66** | `>       module = require_native()` | no |
| **L67** | `                 ^^^^^^^^^^^^^^^^` | no |
| **L68** | *(empty line)* | no |
| **L69** | `tests/test_native_python_byte_parity.py:131: ` | **1 trailing space** |
| **L70** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` (pytest separator) | **1 trailing space** |
| **L71** | `tests/_parity_native.py:237: in require_native` | no |
| **L72** | `    return load_native()` | no |
| **L73** | `           ^^^^^^^^^^^^^` | no |
| **L74** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` (pytest separator) | **1 trailing space** |
| **L75** | *(empty line)* | no |
| **L76** | `so = None` | no |
| **L77** | *(empty line)* | no |
| **L78** | `    def load_native(so: Optional[str] = None):` | no |
| **L79** | `        """Load the compiled extension directly, bypassing the shadowing package.` | no |
| **L80** | `    ` (4 spaces) | **4 trailing spaces** (docstring continuation) |
| **L81** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` | no |
| **L82** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` | no |
| **L83** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` | no |
| **L84** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` | no |
| **L85** | `        ``require_native()``.` | no |
| **L86** | `        """` | no |
| **L87** | `        if so is None:` | no |
| **L88** | `            so = find_extension()` | no |
| **L89** | `        if so is None:` | no |
| **L90** | `>           raise NativeExtensionRequired(` | no |
| **L91** | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` | no |
| **L92** | `                "memdio-rs or pip install the wheel); parity cannot be verified"` | no |
| **L93** | `            )` | no |
| **L94** | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` | no |
| **L95** | *(empty line)* | no |
| **L96** | `tests/_parity_native.py:192: NativeExtensionRequired` | no |

### 2b. L97–L109 — the pytest warnings summary + short-test-summary + exit annotation (Leg A close)

| Line | Content (byte-exact) | Trailing-space? |
|---:|---|---|
| **L97** | `=============================== warnings summary ===============================` | no |
| **L98** | `../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636` | no |
| **L99** | `  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode` | no |
| **L100** | `  ` (2 spaces — indented blank inside the warnings block) | **2 trailing spaces** |
| **L101** | `    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")` | no |
| **L102** | *(empty line)* | no |
| **L103** | `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html` | no |
| **L104** | `=========================== short test summary info ===========================` | no |
| **L105** | `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...` | no (exactly 80 chars; pytest truncation to fit terminal width) |
| **L106** | `1 warning, 1 error in 0.24s` | no |
| **L107** | `# exit: 1 (red_single_rc=1; nonzero as required)` | no |
| **L108** | `# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.` | no |
| **L109** | *(empty line)* | no |

### 2c. L110–L120 — the RED LEG B banner opening (whole-file scope)

| Line | Content (byte-exact) | Trailing-space? |
|---:|---|---|
| **L110** | `==============================================================================` | no |
| **L111** | `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` (**1 em-dash** `—`) | no |
| **L112** | `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` | no |
| **L113** | `==============================================================================` | no |
| **L114** | `EEEE.EEEE..                                                              [100%]` | no |
| **L115** | `=================================== ERRORS =====================================` | no |
| **L116** | `_________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` | no |
| **L117** | *(empty line)* | no |
| **L118** | `    @pytest.fixture(scope="module")` | no |
| **L119** | `    def rust():` | no |
| **L120** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` | no |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture).

## 3. Line-level reading

### 3.1 Leg A — the single-test ERROR at L61–L96

This block is a **complete pytest ERROR-at-setup traceback** for a **single test**
(`test_zlib_stream_c0_c5`) in `tests/test_native_python_byte_parity.py`. It is the **first test** in
the C8 scratch-venv run (criterion 8, leg A: "single-test scope — the gate fires on the first
test that touches the `rust()` fixture").

- **L61** — the **pytest heading**: `_________ ERROR at setup of test_zlib_stream_c0_c5
  ___________________` — the `_`-delimited header pytest emits when a test fails at **fixture setup**
  (not at test body).
- **L62** — blank line (heading → source).
- **L63–L64** — the **fixture signature**: `@pytest.fixture(scope="module")` + `def rust():` — the
  `rust()` fixture (scope="module") that all native-parity tests in the file depend on.
- **L65** — the **fixture docstring**: `"""The compiled extension; hard-fails under
  MEMDIO_PARITY_REQUIRE=1."""` — the gate (MEMDIO_PARITY_REQUIRE=1) makes the native extension
  mandatory; a missing extension **hard-fails** (no skip path).
- **L66–L67** — the **failing line** + **caret map**: `> module = require_native()` with
  `^^^^^^^^^^^^^^^^` — pytest's `>` marks the setup line that raised.
- **L68** — blank separator.
- **L69** — `tests/test_native_python_byte_parity.py:131: ` — the **file:line** of the call site in
  the test module (the `rust()` fixture invocation), with **1 trailing space** (the pytest convention
  for a `:line: ` continuation marker).
- **L70** — a **pytest separator** (`_` × 79) with **1 trailing space** — the pytest convention for
  the `_ _ _ … ` rule.
- **L71–L73** — the **helper frame**: `tests/_parity_native.py:237: in require_native` +
  `    return load_native()` + `           ^^^^^^^^^^^^^` — `require_native()` (L237) forwards to
  `load_native()`.
- **L74** — another pytest separator (`_` × 79) with **1 trailing space**.
- **L75–L93** — the **`load_native` source block** (the helper body, printed verbatim by pytest):
  - L75 blank, L76 `so = None` (module-level default), L77 blank.
  - L78 `def load_native(so: Optional[str] = None):` — the function signature.
  - L79–L86 the **multiline docstring**, where **L80 is a 4-space line** (the docstring continuation
    that keeps the docstring's closing `"""` on L86 inline with the leading 8 spaces of L79–L81, L85).
    The docstring explains: it mirrors the `rust()` fixture body (L105–139), does a basename guard
    against stale artifacts, uses `spec_from_file_location` with the `PyInit_<name>` base name, and
    asserts DSP-bindings; and that it raises `NativeExtensionRequired` / `RuntimeError` on any
    problem, deferring the skip-vs-fail decision to `require_native()`.
  - L87–L88 `if so is None: so = find_extension()` — the dynamic lookup.
  - L89–L93 the **raise site**: `if so is None: > raise NativeExtensionRequired(` (L90) + the
    message text (L91–L92): `"compiled memdio_rs_native extension not found (run 'maturin build' in
    memdio-rs or pip install the wheel); parity cannot be verified"` + the closing paren (L93).
- **L94** — the **`E` exception line**: `E tests._parity_native.NativeExtensionRequired: compiled
  memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel);
  parity cannot be verified` — the **red-leg error text**: the scratch venv has no installed wheel,
  so `find_extension()` returns `None` and the gate (MEMDIO_PARITY_REQUIRE=1) raises rather than skips.
- **L96** — the **terminal frame**: `tests/_parity_native.py:192: NativeExtensionRequired` — the
  pytest summary line naming the exact exception class and its source location.

### 3.2 Leg A — pytest warnings + summary + exit annotation at L97–L109

- **L97** — the **warnings-summary heading** (`============== warnings summary ==============`).
- **L98–L101** — the **`PytestConfigWarning`**: `Unknown config option: asyncio_mode` at
  `_pytest/config/__init__.py:1636`. The **relative path** (L98) and the **absolute path** (L99,
  `/tmp/opencode/p5-c8-rerun-venv/lib/python3.11/...`) both point into the **scratch venv**
  (`p5-c8-rerun-venv`) created under `/tmp/opencode/`. This is a **config**-level warning (not a
  test failure) — the `asyncio_mode` option in `pyproject.toml` is unknown to the scratch venv's
  pytest copy. **L100** is a **2-space indented blank** (the pytest convention for a wrapped
  warning). **L101** is the **caller frame** of the warning.
- **L102** — blank.
- **L103** — `-- Docs: …how-to/capture-warnings.html` — pytest's doc pointer line (always emitted
  when warnings are present).
- **L104** — `=========== short test summary info ===========` — the **short-summary** heading.
- **L105** — the **one short-summary line**:
  `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...` — pytest
  truncated the error message at **80 chars** (its default terminal width) with `...` at the end.
  This is the only test that ran in Leg A (single-test scope).
- **L106** — **`1 warning, 1 error in 0.24s`** — the pytest summary: 1 warning (the
  `PytestConfigWarning` above), 1 error (the `NativeExtensionRequired` at setup), 0.24 s wall time.
- **L107** — the **C8 red-leg exit annotation**: `# exit: 1 (red_single_rc=1; nonzero as required)`
  — the command's exit code was **1** (the scratch venv, in its red state, **does not** exit 0), and
  the `(red_single_rc=1; nonzero as required)` tag marks that this **nonzero** exit is **the expected
  red outcome** (criterion 8 requires the red leg to fail).
- **L108** — the **assessment** of the error:
  `ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled
  memdio_rs_native extension not found"; no collection/import error.` — the error is at **setup**
  (wrong cause for "collection/import error" — the test was collected fine, only the `rust()`
  fixture's setup raised), and the classification (NativeExtensionRequired, "compiled memdio_rs_native
  extension not found", no collection/import error) is exactly the **criterion-8 red-leg signature**.
- **L109** — blank line (Leg A → Leg B separator).

### 3.3 Leg B — the whole-file RED-leg banner, opening at L110–L120

- **L110** — `==============================================================================` (80 `=`) — banner top border.
- **L111** — `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` (**1 em-dash** `—`).
  This is the **second leg** of the C8 red evidence: **whole-file scope** (all tests in
  `test_native_python_byte_parity.py`, not just the first one as in Leg A). The banner names the
  exact file and the scope.
- **L112** — `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` —
  the **invariants** for Leg B: the gate is on, the native wheel is **absent** (scratch venv), and
  the **expected outcome is a nonzero exit** with the **gate diagnostic** (the `NativeExtensionRequired`
  error, not a silent skip).
- **L113** — `==============================================================================` (80 `=`) — banner bottom border.
- **L114** — `EEEE.EEEE..                                                              [100%]` — the
  **pytest progress bar** for the **whole-file** run. Decoding the dot-string (left to right):
  `EEEE.EEEE..` = 8 `E` (error) + 1 `.` (ok/skipped) + 4 `E` + 2 `.` = **8 errors, 3 ok/skipped,
  11 tests total collected/passed/errored in this run**. (`E` = error, `.` = pass or skip; the C8
  file later disambiguates at the summary line.) The `[100%]` confirms the run is complete. The
  8 `E`s are the **red** outcomes (the `rust()`-fixture tests that all error at setup), and the
  3 `.`s are tests that did **not** error at setup (likely tests that don't use the `rust()` fixture
  or are skipped/parameterized differently).
- **L115** — `=================================== ERRORS =====================================` —
  pytest's **ERRORS** section heading — the ERRORS block for Leg B begins here (the same per-test
  traceback that appeared for the first test in Leg A, but this time **repeated for every test in the
  whole file**). The body of Leg B (all the `ERROR at setup of test_zlib_stream_…` blocks for the
  remaining tests, then the Leg-B warnings/summary, the Leg-B exit annotation, and the Leg-B
  assessment) continues at L116 and below, well beyond this window.
- **L116** — `_________ ERROR at setup of test_zlib_stream_c0_c5 ___________________` —
  **identical text to L61** (the same test name, the same heading). This is the start of the
  **repeated** traceback inside the Leg B ERRORS block.
- **L117** — blank line (heading → source, identical to L62).
- **L118** — `    @pytest.fixture(scope="module")` — **identical to L63** (the fixture decorator).
- **L119** — `    def rust():` — **identical to L64** (the fixture def).
- **L120** — `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` —
  **identical to L65** (the fixture docstring). The window **ends here**, mid-fixture-body.

So L110–L120 is **exactly the banner + the first 7 lines of the first repeated ERROR-at-setup
traceback** (L61–L67 content, re-emitted from L116–L120). The rest of the Leg B ERRORS block continues
past L120.

## 4. Cross-check (live verification, read-only)

- **File identity** (634 L / 35,134 B / sha `c2c29cfbe7b89724…`) matches the earlier C8 tasks this
  session:
  - `work-p5-c8-red-l200-250-ba-s26.md` quoted the L200–L250 window and recorded the same identity —
    **0 drift**;
  - `work-p5-c8-red-l120-160-bn-s26.md` (written in this same session batch) quoted the L120–L160
    window and recorded the same identity — **0 drift**;
  - this window (L61–L120) **directly overlaps** the L120–L160 window at L120 — the L120 line quoted
    in this report (the fixture docstring line, `"""The compiled extension; hard-fails under
    MEMDIO_PARITY_REQUIRE=1."""`) is the **same byte-exact line** quoted as L120 in the BN report.
    **Confirmed consistent.**
  - The earlier `work-p5-c8-red-l120-160-bn-s26.md` also recorded L120's **1 trailing space** on the
    terminal frame (pytest `:131: ` convention) and the **4-space** docstring line (L135 there = L80
    here — **note**: in the BN report L135 happens to be the 4-space line; in this report L80 is a
    4-space line within the docstring. Both count as "the docstring continuation" — the BN report's
    L135 and this report's L80 are **different absolute lines** but **both are 4-space docstring
    continuation lines** because the `load_native` source block is emitted multiple times in the file
    (once per test's ERROR block), and each emission repeats the 4-space line. Live verification:
    L80 (this window) and L135 (BN window) both contain exactly 4 spaces — confirmed.
- **The C8 scratch-venv path** (`/tmp/opencode/p5-c8-rerun-venv/`) mentioned in L98/L99 is
  **consistent** with the C8 evidence convention of running the red leg in an isolated scratch venv
  (a fresh venv with no wheel installed) and the **absolute path** (L99) being the resolved
  form of the **relative path** (L98) for the same file.
- **The CRITERION-8 invariants** recorded in this window:
  - L112: `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` —
    the gate **on**, the wheel **absent**, expected **nonzero** + the **gate diagnostic**.
  - L107: `# exit: 1 (red_single_rc=1; nonzero as required)` — **exit code 1** (the red outcome),
    tagged as "nonzero as required".
  - L108: `no collection/import error` — the error is at **fixture setup** (not during collection
    or import), which is the **criterion-8** red signature (the file is parsed and collected
    correctly; only the `rust()` fixture's setup raises `NativeExtensionRequired`).
  All three invariants are **stated in the file** and **match** the criterion-8 expectation.
- **The 8 E / 3 dot count in L114** is internally consistent with the file's later content (the
  rest of the ERRORS block, which I have not read in this window, continues with the remaining
  repeated tracebacks and eventually the summary line). The count is the literal string
  `EEEE.EEEE..` (8 `E`, 3 `.`), which the file's later summary must reconcile.
- **Non-ASCII audit**: the only non-ASCII character in L61–L120 is the **1 em-dash** on L111; all
  other lines are pure ASCII. The L21, L25, L99, L112, L114 lines contain no em-dashes (only the
  **banner** L111 does in this window). The earlier windows in this file (L1–L60) likely have
  additional em-dashes in their banners, but those are outside this window.

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**, SHA-256
**`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**, tracked, clean,
newline-terminated, with **1 em-dash in L61–L120** (on L111). **Lines 61–120** (a 60-line interior
window) are quoted byte-exact above as a **structural transition** in the C8 red-leg record: **Leg A
(single-test scope)** closes at L109 after its complete `ERROR at setup of test_zlib_stream_c0_c5`
traceback (L61–L96) + the `PytestConfigWarning` and **`1 warning, 1 error in 0.24s`** summary (L97–
L106) + the **exit annotation `# exit: 1 (red_single_rc=1; nonzero as required)`** (L107) + the
assessment (L108); then the **Leg B (whole-file scope) banner** opens at L110–L113 (the 80 `=` border,
the **`RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py`** heading with 1 em-dash, the
invariant line, the bottom border), the **`EEEE.EEEE.. [100%]`** progress bar (L114) showing the full
file's test outcomes (8 errors, 3 ok/skipped, 11 total), the `ERRORS` section heading (L115), and the
**first 7 lines of the first repeated traceback** (L116–L120, byte-identical to L61–L67). **Trailing-
space lines** in the window: L69 (1 space, pytest `:131: ` continuation), L70 and L74 (1 space, pytest
`_` separator), L80 (4 spaces, docstring continuation), L100 (2 spaces, indented blank inside the
warnings block). **0 drift** vs the earlier C8 windows (L120–L160 BN and L200–L250 BA); the L120 line
directly overlaps and is byte-identical to the BN report's L120. **No file was modified; no command
was re-run; no venv was rebuilt.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C8 red-leg command (scratch venv) was not re-executed; only static byte-level checks
(`cat -A`, Python non-ASCII / trailing-space scan) were used for the window characterization.*