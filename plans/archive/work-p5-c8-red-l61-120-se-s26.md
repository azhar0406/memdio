# P5-C8-RED-L61-120-SE-S26 — lines 61–120 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** quote lines 61–120 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim. This is
the third assignment of this window (suffix `se`); the same window was already reported as
`plans/work-p5-c8-red-l61-120-rm-s26.md` and `plans/work-p5-c8-red-l61-120-ry-s26.md`, and the bytes
below are unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded red-leg pytest run was **not** re-executed and no scratch venv
was created.
**Capture:** 2026-12-18T05:06Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c8 :N` = `phase5-results/c8-red-leg-scratch-venv.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 bytes**, tracked and clean (blob
`5e45c44f2c664b5afca1fd8f844e19792a9e8a16`), SHA-256
`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`. It is the criterion-8 red-leg record: a native-required pytest run in a scratch venv with no
native wheel, twice (a single identified test, then the whole file), each with captured output, exit
status and assessment.

Lines 61–120 are a **middle window** that spans the end of RED LEG A and the start of RED LEG B.
It opens at the `ERROR at setup of test_zlib_stream_c0_c5` underline of RED LEG A (the RED LEG A
banner at L55–L58 and its first output line at L59–L60 are **outside** the window), carries that
leg's traceback, warnings summary, short test summary, exit line and assessment (L105–L108), then
the full RED LEG B banner (L110–L113), its `EEEE.EEEE..` progress line (L114) and the first lines of
its setup error (L115–L120). It ends on the `rust()` fixture docstring inside that traceback, so the
window cuts a pytest report in the middle at both ends.

As a block the 60 lines are **3,211 bytes** at offsets **4,765–7,975**: **3,152 content bytes**
(3,150 characters plus **2** bytes of multi-byte excess from the single U+2014 em dash in the RED LEG B
banner at L111) plus **59** newlines. The newline after L120 (file offset 7,976) is outside the block.

Traps preserved: **eight empty lines** (L62, L68, L75, L77, L95, L102, L109, L117), **five lines with
trailing spaces** (L69, L70, L74, L80, L100 — pytest rule and source lines), **indents from 2 to 17
spaces** (deepest on L67's `^^^^^^^^^^^^^^^^^` caret line), **one non-ASCII character** (L111) and
**four long lines** (L94 190 B, L108 178 B, L99 151 B, L91 88 B). No tabs and no CR bytes.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | 35,134 B |
| Lines | 634 (`wc -l` = 634; final newline present; no CR) |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob at `HEAD` | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 03:45:28.117095023Z` |
| Snapshot | `manifest` entry: 35,134 B, same digest, origin `untracked` |
| Copies on disk | four, all byte-identical (`c2c29cfbe7b8…`, 35,134 B): worktree, `source-snapshot-final-s24/tree/`, `source-snapshot-s24/tree/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L61–L120 (middle window, 60 lines) |
| Byte offsets in file | 4,765–7,975 inclusive |
| Block bytes | **3,211** |
| Content bytes | 3,152 |
| Characters | 3,209 (3,150 content + 59 newlines) |
| Multi-byte excess | +2 (one U+2014 on L111) |
| Newlines inside block | 59 |
| Check | 3,150 + 2 + 59 = 3,211 ✅ |
| File bytes | 35,134, of which this window is 3,211 |

## 4. Per-line account (60 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L61 | 80 | 80 | 4,765–4,844 |  |
| L62 | 0 | 0 | 4,846–4,845 | empty |
| L63 | 35 | 35 | 4,847–4,881 | 4-space indent |
| L64 | 15 | 15 | 4,883–4,897 | 4-space indent |
| L65 | 79 | 79 | 4,899–4,977 | 8-space indent |
| L66 | 33 | 33 | 4,979–5,011 |  |
| L67 | 33 | 33 | 5,013–5,045 | 17-space indent |
| L68 | 0 | 0 | 5,047–5,046 | empty |
| L69 | 45 | 45 | 5,048–5,092 | trailing space |
| L70 | 80 | 80 | 5,094–5,173 | trailing space |
| L71 | 46 | 46 | 5,175–5,220 |  |
| L72 | 24 | 24 | 5,222–5,245 | 4-space indent |
| L73 | 24 | 24 | 5,247–5,270 | 11-space indent |
| L74 | 80 | 80 | 5,272–5,351 | trailing space |
| L75 | 0 | 0 | 5,353–5,352 | empty |
| L76 | 9 | 9 | 5,354–5,362 |  |
| L77 | 0 | 0 | 5,364–5,363 | empty |
| L78 | 46 | 46 | 5,365–5,410 | 4-space indent |
| L79 | 81 | 81 | 5,412–5,492 | 8-space indent |
| L80 | 4 | 4 | 5,494–5,497 | 4-space indent, trailing space |
| L81 | 84 | 84 | 5,499–5,582 | 8-space indent |
| L82 | 84 | 84 | 5,584–5,667 | 8-space indent |
| L83 | 72 | 72 | 5,669–5,740 | 8-space indent |
| L84 | 77 | 77 | 5,742–5,818 | 8-space indent |
| L85 | 29 | 29 | 5,820–5,848 | 8-space indent |
| L86 | 11 | 11 | 5,850–5,860 | 8-space indent |
| L87 | 22 | 22 | 5,862–5,883 | 8-space indent |
| L88 | 33 | 33 | 5,885–5,917 | 12-space indent |
| L89 | 22 | 22 | 5,919–5,940 | 8-space indent |
| L90 | 42 | 42 | 5,942–5,983 |  |
| L91 | 88 | 88 | 5,985–6,072 | 16-space indent |
| L92 | 80 | 80 | 6,074–6,153 | 16-space indent |
| L93 | 13 | 13 | 6,155–6,167 | 12-space indent |
| L94 | 190 | 190 | 6,169–6,358 | long line |
| L95 | 0 | 0 | 6,360–6,359 | empty |
| L96 | 52 | 52 | 6,361–6,412 |  |
| L97 | 80 | 80 | 6,414–6,493 |  |
| L98 | 80 | 80 | 6,495–6,574 |  |
| L99 | 151 | 151 | 6,576–6,726 | 2-space indent, long line |
| L100 | 2 | 2 | 6,728–6,729 | 2-space indent, trailing space |
| L101 | 67 | 67 | 6,731–6,797 | 4-space indent |
| L102 | 0 | 0 | 6,799–6,798 | empty |
| L103 | 71 | 71 | 6,800–6,870 |  |
| L104 | 80 | 80 | 6,872–6,951 |  |
| L105 | 80 | 80 | 6,953–7,032 |  |
| L106 | 27 | 27 | 7,034–7,060 |  |
| L107 | 48 | 48 | 7,062–7,109 |  |
| L108 | 178 | 178 | 7,111–7,288 | long line |
| L109 | 0 | 0 | 7,290–7,289 | empty |
| L110 | 80 | 80 | 7,291–7,370 |  |
| L111 | 63 | 65 | 7,372–7,436 | non-ASCII |
| L112 | 82 | 82 | 7,438–7,519 |  |
| L113 | 80 | 80 | 7,521–7,600 |  |
| L114 | 79 | 79 | 7,602–7,680 |  |
| L115 | 80 | 80 | 7,682–7,761 |  |
| L116 | 80 | 80 | 7,763–7,842 |  |
| L117 | 0 | 0 | 7,844–7,843 | empty |
| L118 | 35 | 35 | 7,845–7,879 | 4-space indent |
| L119 | 15 | 15 | 7,881–7,895 | 4-space indent |
| L120 | 79 | 79 | 7,897–7,975 | 8-space indent |

Offsets tile the block exactly; each empty line has an end offset one below its start.

## 5. Verbatim block (L61–L120, no prefixes)

```text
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

## 6. Content walkthrough

- **L61–L62** — the `ERROR at setup of test_zlib_stream_c0_c5` underline and a blank line, opening
  RED LEG A's error report.
- **L63–L74** — RED LEG A traceback: `@pytest.fixture(scope="module")`, `def rust():`, the
  docstring, `module = require_native()`, the caret line (L67, 17-space indent), the file:line frame
  `tests/test_native_python_byte_parity.py:131:` (L69, trailing space), the `_ _ _` rule lines
  (L70/L74, trailing spaces) and the `tests/_parity_native.py:237: in require_native` frame.
- **L75–L93** — the `load_native` source excerpt: a blank (L75), `so = None` (L76), a blank (L77),
  the signature (L78), the docstring L79–L86 (L80 is four spaces \u2014 a whitespace-only line with
  trailing spaces), `if so is None:` (L87), `so = find_extension()` (L88), `if so is None:` (L89),
  `>           raise NativeExtensionRequired(` (L90), the two indented message strings (L91, L92) and
  the closing `)` (L93).
- **L94–L96** — the raised exception line `E tests._parity_native.NativeExtensionRequired:
  compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the
  wheel); parity cannot be verified` (L94, 190 B \u2014 the window's longest line), a blank (L95) and
  the closing frame `tests/_parity_native.py:192: NativeExtensionRequired` (L96).
- **L97–L101** — the warnings summary: the `warnings summary` rule (L97), the
  `../p5-c8-rerun-venv/\u2026/_pytest/config/__init__.py:1636` path (L98), the
  `/tmp/opencode/p5-c8-rerun-venv/\u2026`-prefixed `PytestConfigWarning: Unknown config option`
  message (L99), a whitespace-only line of two spaces (L100, trailing spaces) and the
  `self._warn_or_fail_if_strict(...)` source line (L101, 151 B).
- **L102–L106** — a blank (L102), the `-- Docs:` line (L103), the `short test summary info` rule
  (L104), the `ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` entry (L105) and
  `1 warning, 1 error in 0.24s` (L106).
- **L107–L108** — RED LEG A's own verdict lines: `# exit: 1 (red_single_rc=1; nonzero as
  required)` and the `# assessment:` line naming the setup ERROR, `NativeExtensionRequired` and the
  missing-extension message (178 B).
- **L110–L113** — the full RED LEG B banner: the rule, `RED LEG B — WHOLE FILE:
  tests/test_native_python_byte_parity.py` (L111, the em-dash line), the
  `MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic` line and the
  closing rule.
- **L114–L120** — RED LEG B output start: `EEEE.EEEE..` progress (L114), the `ERRORS` rule (L115),
  the setup-error underline (L116), a blank, and the first three lines of the fixture block
  (`@pytest.fixture(scope="module")`, `def rust():`, the docstring at L120 where the window ends).

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :12` (criterion 8) | run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result | ✅ the window carries that command's diagnostics (L107 `# exit: 1 … nonzero as required`), the `NativeExtensionRequired` import failure (L94) and the `MEMDIO_PARITY_REQUIRE=1; native wheel absent` banner (L112); it is one of the two legs and does **not** quote the evidence header or the whole file, which lie outside L61–L120 |
| `INDEX :18` (row 8) | `c8-red-leg-scratch-venv.txt`, **PRESENT**; native-import failure AND exit ≠ 0; paired with c3 as the plan requires; proper evidence header | ✅ inside this window both requirements are visibly met (import failure at L94, exit 1 at L107); the c3 pairing and the evidence header are **not** in this window and are not re-scored here |
| `manifest` | snapshot membership | ✅ entry present: 35,134 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| `decisions.md` | any C8 ruling | ✅ case-insensitive scans for `criterion 8`, the word `c8` and `red leg` all return 0 hits; no C8 decision is recorded under those terms (bounded keyword claim) |
| scratch venv path `../p5-c8-rerun-venv/...` (L98) | the scratch venv used | not checked here — the venv path is quoted as recorded, not resolved; creating or inspecting such a venv is outside this read-only task |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c8-red-l61-120-*.md` (139 files, excluding this `se` report and the earlier `rm` and `ry` reports for the same window,
counted at 05:06Z) finds **121 exact byte-identical reproductions** of the 3,211-byte block, **8 display-prefixed**
reproductions at 3,412 B = 3,211 B + 201 B of **absolute** line labels (`61|` to `99|` are 3 bytes and
`100|` to `120|` are 4 bytes: 39×3 + 21×4 = 201), and **10** files with no whole-window fenced
block.

| Record | Live check |
|---|---|
| `work-p5-c8-red-l61-120-bo-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-by-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-cc-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-dt-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-fo-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-gh-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-hj-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |
| `work-p5-c8-red-l61-120-ho-s26.md` | ⚠️ absolute `N|` labels (L61–L120); 3412 B = 3,211 + 201 |

The 10 files without a whole-window fenced block are `bv`, `cw`, `iq`, `jk`, `jq`, `kg`, `lq`, `mz`,
`nr`, `pv` (all `work-p5-c8-red-l61-120-<suffix>-s26.md`). All 121 exact and 8 prefixed copies agree
with the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c8-red-l61-120-se-s26.md`. No file other than this report was created,
edited or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`). No
cargo, maturin, pytest, scratch-venv or benchmark command was executed; the recorded red-leg run was
quoted, not repeated. The only side effect is a best-effort `memdio encode` attempt for session memory
(reported in the task summary, not treated as evidence).
