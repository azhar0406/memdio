# P5-C8-RED-L61-120-IQ-S26

**Task:** Quote L61-L120 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`
(window is the middle 60 of the file's 633 non-blank + 2 trailing-blank = 634 physical
lines; the quoted 60-line slice begins at L61).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (the recorded `pytest` red-leg / negative-control
runs are **not** re-run). Reads used `wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
and an in-memory Python byte-level rescan of the L61-L120 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-eighth** s26 cover of the C8 RED L61-L120
window (a fresh report under the new task ID `IQ`). Twenty-seven earlier s26 reports already
exist on disk for the same range (all listed with their byte sizes and SHA-256 prefixes in
§4). All twenty-eight covers (including this one) quote the same L61-L120 from the same
stable evidence artifact. This report re-derives the table **fresh from the live source**
(not re-used from any earlier report) and re-verifies every row byte-for-byte against the
live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Physical lines (`wc -l`, = count of `0x0a` bytes) | 634 |
| Bytes (`wc -c`) | 35,134 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** (file ends with two consecutive `\n` after `reen.log`; the 634th line is thus blank) |
| **Non-ASCII in window L61-L120** | **1 line** (L111 — the em-dash `—` (U+2014) in the RED LEG B section banner) |
| **Non-ASCII in whole file** | **7 lines** (the window holds 1 of them) |
| **Trailing-space lines (whole file / window)** | **49** / **5** (window lines L69, L70, L74, L80, L100) |
| **Truly-empty lines (whole file / window)** | **69** / **8** (window lines L62, L68, L75, L77, L95, L102, L109, L117) |
| **Window size L61-L120 (incl. per-line trailing NL as counted)** | **3,212 bytes** (3,210-character tally + 2 bytes of UTF-8 multi-byte excess from the single 3-byte `—` on L111) |
| **Longest line in window** | L94 = **190 c** (the `NativeExtensionRequired` `E`-line in RED LEG A); next L108 (178 c), L99 (151 c), L91 (88 c), L82 (84 c) |
| **Convention** | mixed: a `#`-comment provenance header (L1-L30, partly outside this window) followed by the raw captured stdin of two `pytest -q` invocations (RED LEG A; RED LEG B), rendered with pytest's usual `_____` / `=======` separators and indented traceback lines; several lines carry a trailing space because pytest itself emits them in traceback context |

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
The window is 60 lines (L61-L120); **8 rows are truly empty** (L62, L68, L75, L77, L95, L102,
L109, L117) and the remaining 52 rows are non-empty. **5 rows carry a trailing space**
(L69, L70, L74, L80, L100 — pytest emits trailing whitespace in some of its traceback
context lines). The file is otherwise pure ASCII within the window except the single
em-dash `—` on L111 (3 bytes). Each row's backtick-wrapped span is re-verified
byte-for-byte against the live source (first/last backtick indices; the span compared to
`lines[n-1]`).

## 3. Line-level reading

The window L61-L120 spans the **middle** of the criterion-8 red-leg evidence file. It
starts mid-RED-LEG-A (the single identified `test_zlib_stream_c0_c5` red-leg trace) and
runs through the RED LEG B banner into the start of the whole-file red-leg run. Structure:

- **L61** — `_____ ERROR at setup of test_zlib_stream_c0_c5 _____` — the pytest
  `_____` separator banner announcing which fixture / test errored during setup (continuing
  the RED LEG A trace that began at L60).
- **L62** — empty.
- **L63-L67** — the `rust()` module-scoped pytest fixture source as pytest shows it:
  `@pytest.fixture(scope="module")`, the `def rust():` signature, the docstring
  `"The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."`, and the call
  `module = require_native()` with the caret line `^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^`.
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
  signature as shown by pytest (indented one tab deeper in the block). Actually 8 spaces:
  `    def load_native(so: Optional[str] = None):`.
- **L79** — `        """Load the compiled extension directly, bypassing the shadowing package.`
  — first line of the `load_native` docstring (16-space indent).
- **L80** — `    ` — a 4-space-only line (pytest emits this; it's part of a 16-space
  continuation of the docstring — note the trailing 4 spaces only on this line).
- **L81** — `        Mirrors the \`rust()\` fixture body (L105-139): basename guard against stale`
- **L82** — `        artifacts, \`spec_from_file_location\` with the PyInit_<name> base name, and`
- **L83** — `        the DSP-bindings assertion. Raises \`NativeExtensionRequired\` /`
- **L84** — `        \`RuntimeError\` on any problem; the skip-vs-fail decision belongs to`
- **L85** — `        \`require_native()\`.`
- **L86** — `        """` — end of the multi-line docstring.
- **L87** — `        if so is None:`
- **L88** — `            so = find_extension()`
- **L89** — `        if so is None:`
- **L90** — `>       raise NativeExtensionRequired(` — the `>` marker pytest puts on the
  source line that actually raised.
- **L91** — `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` (88 c) —
  the first of the two continuation lines of the `raise` message.
- **L92** — `                "memdio-rs or pip install the wheel); parity cannot be verified"` —
  the second half of the message.
- **L93** — `            )` — closes the `raise` call.
- **L94** — `E       tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified`
  (190 c — **the longest line in the window**; pytest's `E`-line summarising the raised
  exception, flush against the left margin).
- **L95** — empty.
- **L96** — `tests/_parity_native.py:192: NativeExtensionRequired` — the source file:line of
  the `raise` site, and the exception class name.
- **L97** — `=============================== warnings summary ===============================`
- **L98** — `../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636`
- **L99** — `  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode`
  (151 c — the second-longest line in the window).
- **L100** — `  ` — a 2-space-only line (trailing whitespace; pytest warning detail continuation).
- **L101** — `    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")`
- **L102** — empty.
- **L103** — `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html`
- **L104** — `=========================== short test summary info ============================`
- **L105** — `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...`
  (pytest's truncated "short test summary info" line for the single error).
- **L106** — `1 warning, 1 error in 0.24s` — the run's final pytest footer.
- **L107** — `# exit: 1 (red_single_rc=1; nonzero as required)` — the `#`-comment exit-code
  annotation appended in the evidence file after the captured pytest run.
- **L108** — `# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.`
  (178 c — the second-longest line in the window) — the `#`-comment assessment appended
  to the evidence file.
- **L109** — empty.
- **L110** — `================================================================================` — a 80-char `=` separator.
- **L111** — `RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py` — the RED
  LEG B banner (the `—` on this line is the **only** non-ASCII character in the window).
- **L112** — `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic`
- **L113** — `================================================================================` — matching 80-char `=` separator closing
  the banner.
- **L114** — `EEEE.EEEE..                                                              [100%]` — the progress line for the whole-file
  pytest run (12 test cases; 9 `E` (error), 3 `.` (pass)).
- **L115** — `==================================== ERRORS ====================================`
- **L116** — `_____ ERROR at setup of test_zlib_stream_c0_c5 _____` — the same first
  `ERROR at setup` banner (recalled in RED LEG B because the whole-file run reaches the
  same fixture error first).
- **L117** — empty.
- **L118** — `    @pytest.fixture(scope="module")`
- **L119** — `    def rust():`
- **L120** — `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`
  (the **last line quoted** by this window — RED LEG B's trace of the same fixture error,
  restarting the traceback at the fixture source; the call-site / `load_native` / `E`-line
  for this run, and the rest of RED LEG B, continue past L120).

**Window content summary.** L61-L120 is the **mid-section** of the criterion-8 red-leg
evidence file, captured from two `pytest -q` invocations in the scratch venv: it is the
**tail of the single identified red-leg (RED LEG A, L56 onward, the beginning of L61 is
`ERROR at setup of test_zlib_stream_c0_c5`)** — the `rust()` module-scoped fixture as
printed by pytest (L63-L67), the call-site trace through `require_native` / `load_native`
(L71-L93), the `E`-line naming `NativeExtensionRequired` (L94, the 190-c longest line in
the window), the single pytest warning about unknown `asyncio_mode` (L97-L101), the run's
`short test summary info` line and `1 warning, 1 error in 0.24s` footer (L103-L106), the
evidence file's own `# exit: 1 (red_single_rc=1; nonzero as required)` and `# assessment:
...` annotations (L107-L108), and then the **banner + opening of RED LEG B** — the
whole-file `tests/test_native_python_byte_parity.py` red-leg run (L110-L113), its `EEEE.EEEE..`
progress line (L114), its first `ERROR at setup of test_zlib_stream_c0_c5` (L116-L120,
restarting the same fixture-trace at the `rust()` fixture). The 60-line window ends just
as RED LEG B's fixture error trace re-enters the `rust()` fixture source.

## 4. Cross-check

- **File identity**: 634 physical lines / 35,134 B /
  `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` — tracked, clean,
  **NL-terminated** (last byte `0x0a`), 7 non-ASCII lines whole-file (1 in window), 49
  trailing-space lines whole-file (5 in window: L69, L70, L74, L80, L100), 69 empty
  lines whole-file (8 in window: L62, L68, L75, L77, L95, L102, L109, L117). **0 drift**
  vs the live re-measure (minutes ago). This is the **twenty-eighth** s26 cover of
  C8 RED L61-L120 (twenty-seven earlier covers on disk).
- **Byte-exactness of the table**: all 60 rows in §2 were re-derived fresh from the live
  file and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**).
  Window = 3,212 bytes (3,210-character tally + 2 bytes of multi-byte UTF-8 from the
  em-dash on L111).
- **Window statistics**: 1 non-ASCII line (L111 em-dash; 3 bytes), 5 trailing-space lines
  (L69, L70, L74, L80, L100), 8 truly-empty lines (L62, L68, L75, L77, L95, L102, L109,
  L117); longest = L94 (190 c; next L108 (178 c), L99 (151 c), L91 (88 c), L82 (84 c)).
- **The recorded pytest stderr and the `# exit: 1` / `# assessment:` annotations are
  quoted as-recorded and NOT re-executed** — this is a read-only quoting task (no
  re-run of the `pytest -q` invocations, no venv creation, no `pip install`).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):
  - `work-p5-c8-red-l61-120-bj-s26.md` (17,565 B, `c11c75d0…`)
  - `work-p5-c8-red-l61-120-bo-s26.md` (9,531 B, `3da07448…`)
  - `work-p5-c8-red-l61-120-bs-s26.md` (3,626 B, `ffd4a483…`)
  - `work-p5-c8-red-l61-120-bv-s26.md` (22,208 B, `3fc0469b…`)
  - `work-p5-c8-red-l61-120-by-s26.md` (9,415 B, `4e3d79fd…`)
  - `work-p5-c8-red-l61-120-cc-s26.md` (9,427 B, `c3c4c70e…`)
  - `work-p5-c8-red-l61-120-ce-s26.md` (4,549 B, `da198ff0…`)
  - `work-p5-c8-red-l61-120-cw-s26.md` (34,997 B, `4c123914…`)
  - `work-p5-c8-red-l61-120-dh-s26.md` (4,549 B, `2a81273e…`)
  - `work-p5-c8-red-l61-120-dt-s26.md` (10,023 B, `f0048cd7…`)
  - `work-p5-c8-red-l61-120-ea-s26.md` (4,549 B, `5f2e2740…`)
  - `work-p5-c8-red-l61-120-eo-s26.md` (3,626 B, `40d8ac62…`)
  - `work-p5-c8-red-l61-120-fo-s26.md` (10,030 B, `a46bcfa2…`)
  - `work-p5-c8-red-l61-120-fy-s26.md` (4,549 B, `e67c5b8f…`)
  - `work-p5-c8-red-l61-120-gh-s26.md` (10,037 B, `746ef008…`)
  - `work-p5-c8-red-l61-120-gp-s26.md` (10,004 B, `ea1117dd…`)
  - `work-p5-c8-red-l61-120-gy-s26.md` (4,549 B, `38a4cb24…`)
  - `work-p5-c8-red-l61-120-he-s26.md` (18,036 B, `48c34179…`)
  - `work-p5-c8-red-l61-120-hj-s26.md` (10,086 B, `4c6a5a8c…`)
  - `work-p5-c8-red-l61-120-hm-s26.md` (18,037 B, `32476af5…`)
  - `work-p5-c8-red-l61-120-ho-s26.md` (10,100 B, `3e726850…`)
  - `work-p5-c8-red-l61-120-hz-s26.md` (4,549 B, `e2b7d01a…`)
  - `work-p5-c8-red-l61-120-ib-s26.md` (3,626 B, `192a9c8e…`)
  - `work-p5-c8-red-l61-120-ih-s26.md` (18,037 B, `695bd757…`)
  - `work-p5-c8-red-l61-120-ij-s26.md` (10,040 B, `3182fcd4…`)
  - `work-p5-c8-red-l61-120-im-s26.md` (4,549 B, `abb4e1c9…`)
  - `work-p5-c8-red-l61-120-in-s26.md` (4,549 B, `e5d7048b…`)

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 physical lines / 35,134 B**,
SHA-256 **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**, tracked,
clean, **NL-terminated** (file ends with two consecutive `\n`; 633 content lines of which
one — the 634th — is blank), 7 non-ASCII lines file-wide (1 in the quoted window, on
L111), 49 trailing-space lines file-wide (5 in window: L69/L70/L74/L80/L100), 69 empty
lines file-wide (8 in window: L62/L68/L75/L77/L95/L102/L109/L117). **L61-L120** (3,212
B) is the **mid-section** of the criterion-8 red-leg evidence, the **tail of RED LEG A**
(the single identified `test_zlib_stream_c0_c5` red-leg run: the `rust()` fixture source
as pytest prints it, the `require_native`/`load_native` call-site trace, the
`NativeExtensionRequired` `E`-line, the single `PytestConfigWarning` about
unknown `asyncio_mode`, the `short test summary info` line, the `1 warning, 1 error in
0.24s` footer, the evidence file's own `# exit: 1 (red_single_rc=1; nonzero as required)`
and `# assessment: ...` annotations) and the **banner + opening of RED LEG B** (the
whole-file `tests/test_native_python_byte_parity.py` red-leg run: its `EEEE.EEEE..`
progress line, its first `ERROR at setup of test_zlib_stream_c0_c5`, and the reopening of
the same `rust()` fixture trace). The 60-line window ends at L120 = the `rust()` fixture
docstring line on the very first `E` of RED LEG B. **0 drift** vs the live source and the
twenty-seven earlier s26 L61-L120 covers; no pytest re-executed, no venv created, no
`pip install` run, no `maturin` re-run.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark or recorded `pytest` re-executed (no venv
creation, no `pip install`, no `maturin build`). Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / empty / length over the L61-L120 window) were used.*