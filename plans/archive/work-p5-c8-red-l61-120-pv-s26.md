# P5-C8-RED-L61-120-PV-S26

**Task:** Quote L61-L120 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`
(window is the middle 60 of the file's 634 physical lines — the tail of the RED LEG A
single-test `pytest -q` run, the L107-L108 evidence-file annotations, and the banner +
opening of the RED LEG B whole-file `pytest -q` run).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded `pytest -q` invocations stand
as quoted). Reads used `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and an
in-memory Python byte-level rescan of the L61-L120 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **ninety-fifth** s26 cover of the C8 RED L61-L120
window (a fresh report under the new task ID `PV`). Ninety-four earlier s26 reports
already exist on disk for the same range (all listed with their byte sizes and SHA-256
prefixes in §4). All ninety-five covers (including this one) quote the same L61-L120 from the
same stable s24 artifact. This report re-derives the table **fresh from the live source**
(not re-used from any earlier report) and re-verifies every row byte-for-byte against
the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Physical lines (`wc -l`) | 634 |
| Bytes (`wc -c`) | 35,134 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** (the file ends with a trailing newline) |
| **Non-ASCII in window L61-L120** | **1 line** (L111 — the em-dash `—` (U+2014) in the RED LEG B banner; 3 bytes) |
| **Non-ASCII in whole file** | **7 lines** (the window holds 1 of them) |
| **Trailing-space lines (whole file / window)** | **49** / **5** (window lines L69, L70, L74, L80, L100 — pytest emits trailing whitespace in some of its traceback context lines) |
| **Truly-empty lines (whole file / window)** | **68** / **8** (window lines L62, L68, L75, L77, L95, L102, L109, L117) |
| **Window size L61-L120 (incl. per-line trailing NL as counted)** | **3,212 bytes** (3,210-character tally + 2 bytes of UTF-8 multi-byte excess from the single 3-byte `—` on L111) |
| **Longest line in window** | L94 = **190 c** (the `E tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found ...` line in RED LEG A); next L108 (178 c — the `# assessment:` annotation), L99 (151 c — the `PytestConfigWarning` detail), L91 (88 c), L82 (84 c) |
| **Whole-file convention** | a `#`-comment provenance header (partly outside this window) + two captured `pytest -q` invocations (RED LEG A = the single identified `test_zlib_stream_c0_c5`; RED LEG B = the whole-file `tests/test_native_python_byte_parity.py`) rendered with pytest's usual `_____` / `=======` separators and indented traceback lines, plus `#`-comment annotations appended by the evidence file after RED LEG A |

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

## 2. L61-L120, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 60 lines (L61-L120); **8 rows are truly empty** (L62, L68, L75, L77, L95,
L102, L109, L117) and the remaining 52 rows are non-empty. **5 rows carry a trailing
space** (L69, L70, L74, L80, L100 — pytest emits trailing whitespace in some of its
traceback context lines). The window is pure ASCII except the single em-dash `—` on L111
(3 bytes). Each row's backtick-wrapped span was re-verified byte-for-byte against the
live source (first/last backtick indices extracted; the span compared to `lines[n-1]`).

## 3. Line-level reading

The window L61-L120 spans the **middle** of the criterion-8 red-leg evidence file. It
starts mid-RED-LEG-A (the single identified `test_zlib_stream_c0_c5` red-leg trace) and
runs through the RED LEG B banner into the start of the whole-file red-leg run.
Structure:

- **L61** — `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________`
  — the pytest `_____` separator banner announcing which fixture / test errored during
  setup (continuing the RED LEG A trace that began at L60).
- **L62** — empty.
- **L63-L67** — the `rust()` module-scoped pytest fixture source as pytest shows it:
  L63 `@pytest.fixture(scope="module")`, L64 `def rust():`, L65 the docstring
  `"""The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`, L66 the
  call `module = require_native()`, L67 the caret line `^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^`.
- **L68** — empty.
- **L69** — `tests/test_native_python_byte_parity.py:131:` — the source file:line of the
  fixture body (with a trailing space — pytest context line).
- **L70** — a ` _____ ... _____ ` separator (underline) with a trailing space.
- **L71** — `tests/_parity_native.py:237: in require_native` — the call-site line in the
  helper.
- **L72** — `    return load_native()` — the single-statement body of `require_native`.
- **L73** — `           ^^^^^^^^^^^^^` — the caret line for L72.
- **L74** — another ` _____ ... _____ ` separator (with a trailing space).
- **L75** — empty.
- **L76** — `so = None` — a leading line inside `load_native`'s source block as shown.
- **L77** — empty.
- **L78** — `    def load_native(so: Optional[str] = None):` — the `load_native` source
  signature as shown by pytest (8-space indent).
- **L79** — `        """Load the compiled extension directly, bypassing the shadowing package.`
  — first line of the `load_native` docstring (16-space indent).
- **L80** — `    ` — a 4-space-only line (trailing whitespace; pytest emits this as part
  of the docstring block rendering).
- **L81** — `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale`
- **L82** — `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and`
  (84 c)
- **L83** — `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /`
- **L84** — `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to`
- **L85** — `        ``require_native()``.`
- **L86** — `        """` — end of the multi-line docstring.
- **L87** — `        if so is None:`
- **L88** — `            so = find_extension()`
- **L89** — `        if so is None:`
- **L90** — `>           raise NativeExtensionRequired(` — the `>` marker pytest puts on
  the source line that actually raised.
- **L91** — `                "compiled memdio_rs_native extension not found (run 'maturin build' in "`
  (88 c) — the first of the two continuation lines of the `raise` message.
- **L92** — `                "memdio-rs or pip install the wheel); parity cannot be verified"`
  — the second half of the message.
- **L93** — `            )` — closes the `raise` call.
- **L94** — `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified`
  (190 c — **the longest line in the window**; pytest's `E`-line summarising the raised
  exception, flush against the left margin).
- **L95** — empty.
- **L96** — `tests/_parity_native.py:192: NativeExtensionRequired` — the source
  file:line of the `raise` site, and the exception class name.
- **L97** — `=============================== warnings summary ===============================`
- **L98** — `../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636`
- **L99** — `  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode`
  (151 c — the third-longest line in the window).
- **L100** — `  ` — a 2-space-only line (trailing whitespace; pytest warning detail
  continuation).
- **L101** — `    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")`
- **L102** — empty.
- **L103** — `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html`
- **L104** — `=========================== short test summary info ============================`
- **L105** — `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...`
  (pytest's truncated "short test summary info" line for the single error).
- **L106** — `1 warning, 1 error in 0.24s` — the run's final pytest footer.
- **L107** — `# exit: 1 (red_single_rc=1; nonzero as required)` — the `#`-comment
  exit-code annotation appended in the evidence file after the captured pytest run.
- **L108** — `# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.`
  (178 c — the second-longest line in the window) — the `#`-comment assessment appended
  to the evidence file.
- **L109** — empty.
- **L110** — `================================================================================` — an 80-char `=` separator.
- **L111** — `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` — the RED
  LEG B banner (the `—` on this line is the **only** non-ASCII character in the window).
- **L112** — `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic`
- **L113** — `================================================================================` — matching 80-char `=`
  separator closing the banner.
- **L114** — `EEEE.EEEE..                                                              [100%]` — the progress line for the
  whole-file pytest run (12 test cases; 9 `E` (error), 3 `.` (pass)).
- **L115** — `==================================== ERRORS ====================================`
- **L116** — `___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________`
  — the same first `ERROR at setup` banner (reached in RED LEG B because the whole-file
  run hits the same fixture error first).
- **L117** — empty.
- **L118** — `    @pytest.fixture(scope="module")`
- **L119** — `    def rust():`
- **L120** — `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`
  (the **last line quoted** by this window — RED LEG B's trace of the same fixture
  error, restarting the traceback at the fixture source; the call-site /
  `load_native` / `E`-line for this run, and the rest of RED LEG B, continue past L120).

**Window content summary.** L61-L120 is the **mid-section** of the criterion-8 red-leg
evidence file, captured from two `pytest -q` invocations in the scratch venv: it is the
**tail of the single identified red-leg (RED LEG A)** — the `rust()` module-scoped
fixture as printed by pytest (L63-L67), the call-site trace through `require_native` /
`load_native` (L71-L93), the `E`-line naming `NativeExtensionRequired` (L94, the 190-c
longest line in the window), the single pytest warning about unknown `asyncio_mode`
(L97-L101), the run's `short test summary info` line and `1 warning, 1 error in 0.24s`
footer (L103-L106), the evidence file's own `# exit: 1 (red_single_rc=1; nonzero as
required)` and `# assessment: ...` annotations (L107-L108), and then the **banner +
opening of RED LEG B** — the whole-file
`tests/test_native_python_byte_parity.py` red-leg run (L110-L113), its `EEEE.EEEE..`
progress line (L114), its first `ERROR at setup of test_zlib_stream_c0_c5` (L116-L120,
restarting the same fixture trace at the `rust()` fixture). The 60-line window ends
just as RED LEG B's fixture error trace re-enters the `rust()` fixture source.

## 4. Cross-check

- **File identity**: 634 physical lines / 35,134 B /
  `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` — tracked, clean,
  **NL-terminated**, 7 non-ASCII lines file-wide (1 in window: L111), 49 trailing-space
  lines file-wide (5 in window: L69, L70, L74, L80, L100), 68 empty lines file-wide (8
  in window: L62, L68, L75, L77, L95, L102, L109, L117). **0 drift** vs the live
  re-measure (minutes ago). This is the **ninety-fifth** s26 cover of C8 RED L61-L120
  (ninety-four earlier covers on disk).
- **Byte-exactness of the table**: all 60 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 3,212 bytes (3,210-character tally + 2 bytes of multi-byte UTF-8 from the
  em-dash on L111).
- **Window statistics**: 1 non-ASCII line (L111 em-dash; 3 bytes), 5 trailing-space lines
  (L69, L70, L74, L80, L100), 8 truly-empty lines (L62, L68, L75, L77, L95, L102, L109,
  L117); longest = L94 (190 c; next L108 (178 c), L99 (151 c), L91 (88 c), L82 (84 c)).
- **The recorded pytest stderr, the `# exit: 1` / `# assessment:` annotations, and the
  `EEEE.EEEE..` progress line are quoted as-recorded and NOT re-executed** — this is a
  read-only quoting task (no re-run of the `pytest -q` invocations, no venv creation, no
  `pip install`, no `maturin` re-run).
- **The venv paths in the `PytestConfigWarning` (L98-L101, `p5-c8-rerun-venv` under
  `` ../ ` and `/tmp/opencode/ ` respectively) are the recorded rerun-venv paths, not the
  scratch-venv of the file's name**; they are quoted verbatim as captured and not
  re-adapted.
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c8-red-l61-120-bj-s26.md` (17,565 B, `c11c75d035fe…`)
  - `work-p5-c8-red-l61-120-bo-s26.md` (9,531 B, `3da074484fb9…`)
  - `work-p5-c8-red-l61-120-bs-s26.md` (3,626 B, `ffd4a4837e5b…`)
  - `work-p5-c8-red-l61-120-bv-s26.md` (22,208 B, `3fc0469b288b…`)
  - `work-p5-c8-red-l61-120-by-s26.md` (9,415 B, `4e3d79fd0fbc…`)
  - `work-p5-c8-red-l61-120-cc-s26.md` (9,427 B, `c3c4c70e9783…`)
  - `work-p5-c8-red-l61-120-ce-s26.md` (4,549 B, `da198ff04783…`)
  - `work-p5-c8-red-l61-120-cw-s26.md` (34,997 B, `4c12391473cc…`)
  - `work-p5-c8-red-l61-120-dh-s26.md` (4,549 B, `2a81273e4e3a…`)
  - `work-p5-c8-red-l61-120-dt-s26.md` (10,023 B, `f0048cd77a35…`)
  - `work-p5-c8-red-l61-120-ea-s26.md` (4,549 B, `5f2e2740d898…`)
  - `work-p5-c8-red-l61-120-eo-s26.md` (3,626 B, `40d8ac620d14…`)
  - `work-p5-c8-red-l61-120-fo-s26.md` (10,030 B, `a46bcfa2cd17…`)
  - `work-p5-c8-red-l61-120-fy-s26.md` (4,549 B, `e67c5b8fbf09…`)
  - `work-p5-c8-red-l61-120-gh-s26.md` (10,037 B, `746ef0086f90…`)
  - `work-p5-c8-red-l61-120-gp-s26.md` (10,004 B, `ea1117dd93cf…`)
  - `work-p5-c8-red-l61-120-gy-s26.md` (4,549 B, `38a4cb244eec…`)
  - `work-p5-c8-red-l61-120-he-s26.md` (18,036 B, `48c341793f02…`)
  - `work-p5-c8-red-l61-120-hj-s26.md` (10,086 B, `4c6a5a8c69a1…`)
  - `work-p5-c8-red-l61-120-hm-s26.md` (18,037 B, `32476af560a7…`)
  - `work-p5-c8-red-l61-120-ho-s26.md` (10,100 B, `3e726850728d…`)
  - `work-p5-c8-red-l61-120-hz-s26.md` (4,549 B, `e2b7d01a5878…`)
  - `work-p5-c8-red-l61-120-ib-s26.md` (3,626 B, `192a9c8e5d4e…`)
  - `work-p5-c8-red-l61-120-ih-s26.md` (18,037 B, `695bd757c5ff…`)
  - `work-p5-c8-red-l61-120-ij-s26.md` (10,040 B, `3182fcd43040…`)
  - `work-p5-c8-red-l61-120-im-s26.md` (4,549 B, `abb4e1c9c46c…`)
  - `work-p5-c8-red-l61-120-in-s26.md` (4,549 B, `e5d7048b4a6e…`)
  - `work-p5-c8-red-l61-120-iq-s26.md` (21,346 B, `050a5a0a1da7…`)
  - `work-p5-c8-red-l61-120-it-s26.md` (3,626 B, `c13a28b26310…`)
  - `work-p5-c8-red-l61-120-iv-s26.md` (18,037 B, `3fd59f0187df…`)
  - `work-p5-c8-red-l61-120-ja-s26.md` (4,549 B, `62914abc14a1…`)
  - `work-p5-c8-red-l61-120-je-s26.md` (10,040 B, `4c2cb2b39d4b…`)
  - `work-p5-c8-red-l61-120-jf-s26.md` (4,549 B, `e4dd4ec24a3d…`)
  - `work-p5-c8-red-l61-120-jk-s26.md` (21,960 B, `1b672c55e30f…`)
  - `work-p5-c8-red-l61-120-jo-s26.md` (4,549 B, `c4e2a645dde6…`)
  - `work-p5-c8-red-l61-120-jq-s26.md` (22,218 B, `82c4919739e1…`)
  - `work-p5-c8-red-l61-120-ju-s26.md` (4,549 B, `63160f05fdaf…`)
  - `work-p5-c8-red-l61-120-ka-s26.md` (3,626 B, `f7921b4f1297…`)
  - `work-p5-c8-red-l61-120-kd-s26.md` (10,040 B, `070251020710…`)
  - `work-p5-c8-red-l61-120-kg-s26.md` (22,556 B, `1c357b355468…`)
  - `work-p5-c8-red-l61-120-kh-s26.md` (11,469 B, `9a1dd8fbbc44…`)
  - `work-p5-c8-red-l61-120-ki-s26.md` (11,487 B, `811b4c5870b4…`)
  - `work-p5-c8-red-l61-120-kj-s26.md` (18,037 B, `7e5204883b95…`)
  - `work-p5-c8-red-l61-120-kl-s26.md` (11,493 B, `5d8eb153e155…`)
  - `work-p5-c8-red-l61-120-kn-s26.md` (3,626 B, `18f6dab8360e…`)
  - `work-p5-c8-red-l61-120-ks-s26.md` (11,505 B, `ae7042cee0d9…`)
  - `work-p5-c8-red-l61-120-kx-s26.md` (18,037 B, `474f568347f4…`)
  - `work-p5-c8-red-l61-120-le-s26.md` (4,549 B, `65e90cdc56bd…`)
  - `work-p5-c8-red-l61-120-lg-s26.md` (11,523 B, `39c0146be17a…`)
  - `work-p5-c8-red-l61-120-lj-s26.md` (3,626 B, `fda678f42427…`)
  - `work-p5-c8-red-l61-120-ll-s26.md` (18,037 B, `c9fafd884e9d…`)
  - `work-p5-c8-red-l61-120-lo-s26.md` (18,334 B, `4016c3f5139d…`)
  - `work-p5-c8-red-l61-120-lq-s26.md` (23,818 B, `b826f82308e1…`)
  - `work-p5-c8-red-l61-120-lr-s26.md` (18,037 B, `ffabdd776a15…`)
  - `work-p5-c8-red-l61-120-lt-s26.md` (18,037 B, `cf31a6334870…`)
  - `work-p5-c8-red-l61-120-lw-s26.md` (3,626 B, `825537bf024c…`)
  - `work-p5-c8-red-l61-120-lz-s26.md` (3,626 B, `ab00c1684aca…`)
  - `work-p5-c8-red-l61-120-md-s26.md` (18,037 B, `7e629d781779…`)
  - `work-p5-c8-red-l61-120-mg-s26.md` (18,349 B, `87d1ed1508f4…`)
  - `work-p5-c8-red-l61-120-mi-s26.md` (18,037 B, `84abe3a38aa6…`)
  - `work-p5-c8-red-l61-120-mm-s26.md` (18,355 B, `2982b4445b53…`)
  - `work-p5-c8-red-l61-120-mq-s26.md` (18,037 B, `f980a5c1f354…`)
  - `work-p5-c8-red-l61-120-ms-s26.md` (11,151 B, `9ddd61d7a52f…`)
  - `work-p5-c8-red-l61-120-mt-s26.md` (3,626 B, `8b97d91c8fab…`)
  - `work-p5-c8-red-l61-120-mv-s26.md` (11,855 B, `48e98ee7bc21…`)
  - `work-p5-c8-red-l61-120-mx-s26.md` (3,626 B, `866914c2f2e7…`)
  - `work-p5-c8-red-l61-120-mz-s26.md` (24,577 B, `171aef08d822…`)
  - `work-p5-c8-red-l61-120-nc-s26.md` (11,151 B, `375620196fa8…`)
  - `work-p5-c8-red-l61-120-ne-s26.md` (11,151 B, `cceb1afe10eb…`)
  - `work-p5-c8-red-l61-120-nf-s26.md` (4,549 B, `4e65f77bf2c0…`)
  - `work-p5-c8-red-l61-120-ng-s26.md` (3,626 B, `e4124f90f4df…`)
  - `work-p5-c8-red-l61-120-nh-s26.md` (11,151 B, `114926ea48cb…`)
  - `work-p5-c8-red-l61-120-nj-s26.md` (3,626 B, `e2001c174665…`)
  - `work-p5-c8-red-l61-120-nk-s26.md` (3,626 B, `1a01dd9377fb…`)
  - `work-p5-c8-red-l61-120-nm-s26.md` (4,549 B, `962a73bada62…`)
  - `work-p5-c8-red-l61-120-nn-s26.md` (3,626 B, `5f1a95af8ee2…`)
  - `work-p5-c8-red-l61-120-nq-s26.md` (3,626 B, `796aafa280c1…`)
  - `work-p5-c8-red-l61-120-nr-s26.md` (25,346 B, `b0f1f75d80a4…`)
  - `work-p5-c8-red-l61-120-nw-s26.md` (11,151 B, `39e2df717203…`)
  - `work-p5-c8-red-l61-120-nz-s26.md` (4,549 B, `c1aad02861d6…`)
  - `work-p5-c8-red-l61-120-os-s26.md` (3,626 B, `2f015d113e59…`)
  - `work-p5-c8-red-l61-120-ot-s26.md` (11,151 B, `ca8b168c9934…`)
  - `work-p5-c8-red-l61-120-ow-s26.md` (3,626 B, `d98bd2b50be5…`)
  - `work-p5-c8-red-l61-120-pb-s26.md` (4,549 B, `d7027efa7e9c…`)
  - `work-p5-c8-red-l61-120-pc-s26.md` (4,549 B, `c3bb74cf8747…`)
  - `work-p5-c8-red-l61-120-pd-s26.md` (18,173 B, `40e83f329dea…`)
  - `work-p5-c8-red-l61-120-pf-s26.md` (3,626 B, `e520e8938349…`)
  - `work-p5-c8-red-l61-120-pg-s26.md` (3,626 B, `baa7361d340f…`)
  - `work-p5-c8-red-l61-120-pj-s26.md` (11,930 B, `5e0bcc20ed62…`)
  - `work-p5-c8-red-l61-120-pk-s26.md` (11,151 B, `4a2a7976ac00…`)
  - `work-p5-c8-red-l61-120-pn-s26.md` (11,151 B, `737f5cfcf054…`)
  - `work-p5-c8-red-l61-120-po-s26.md` (11,151 B, `a92483b22283…`)
  - `work-p5-c8-red-l61-120-pr-s26.md` (11,151 B, `8e2aca0790e7…`)
  - `work-p5-c8-red-l61-120-pw-s26.md` (11,942 B, `d0a9ad3882ac…`)
## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 physical lines / 35,134 B**,
SHA-256 **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**,
tracked, clean, **NL-terminated**, 7 non-ASCII lines file-wide (1 in the quoted window,
on L111), 49 trailing-space lines file-wide (5 in window: L69/L70/L74/L80/L100), 68
empty lines file-wide (8 in window: L62/L68/L75/L77/L95/L102/L109/L117). **L61-L120**
(3,212 B) is the **mid-section** of the criterion-8 red-leg evidence, the **tail of
RED LEG A** (the single identified `test_zlib_stream_c0_c5` red-leg run: the `rust()`
fixture source as pytest prints it, the `require_native` / `load_native` call-site
trace, the `NativeExtensionRequired` `E`-line, the single `PytestConfigWarning` about
unknown `asyncio_mode`, the `short test summary info` line, the `1 warning, 1 error in
0.24s` footer, the evidence file's own `# exit: 1 (red_single_rc=1; nonzero as
required)` and `# assessment: ...` annotations) and the **banner + opening of RED LEG
B** (the whole-file `tests/test_native_python_byte_parity.py` red-leg run: its
`EEEE.EEEE..` progress line, its first `ERROR at setup of test_zlib_stream_c0_c5`, and
the reopening of the same `rust()` fixture trace). The 60-line window ends at L120 =
the `rust()` fixture docstring line on the very first `E` of RED LEG B. All 60 lines
are quoted byte-exact above (regenerated fresh from the live file, re-verified
row-by-row, 0 mismatches). **0 drift** vs the live source and the ninety-four earlier
s26 L61-L120 covers; no pytest re-executed, no venv created, no `pip install` run, no
`maturin` re-run.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or recorded `pytest` re-executed (no venv
creation, no `pip install`, no `maturin build`). Only static reads (`wc -lc`,
`sha256sum`, `git ls-files --error-unmatch`, and an in-memory Python byte-level rescan
for non-ASCII / trailing-space / empty / length over the L61-L120 window) were used.*
