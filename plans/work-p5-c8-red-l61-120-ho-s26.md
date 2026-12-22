# WORK — L61–120 verbatim of c8-red-leg-scratch-venv.txt (s26-HO)

**Task:** quote lines 61–120 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no pytest, build,
benchmark or network run (the pytest output quoted below is evidence text, not checks executed here).

**Capture:** 2026-12-17T22:44:06Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks
`-bj/-bo/-bs/-bv/-by/-cc/-ce/-cw/-dh/-dt/-ea/-eo/-fo/-fy/-gh/-gp/-gy/-he/-hj/-hm`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **35,134 B** |
| Lines | **634 lines** (`wc -l` = 634 = `splitlines()`; newline-terminated) — L61–120 is a 60-line middle slice |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git blob / commit / mtime / mode | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` / 2026-12-17T03:45:28Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 25 non-ASCII bytes in the whole file, of which 3 bytes (one em dash U+2014 on L111) are in this slice |
| Copies | 4 byte-identical copies: the live file plus three snapshot-tree copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L61–120 — verbatim (line number + `|` prefix added only for display)

```
61|___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________
62|
63|    @pytest.fixture(scope="module")
64|    def rust():
65|        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
66|>       module = require_native()
67|                 ^^^^^^^^^^^^^^^^
68|
69|tests/test_native_python_byte_parity.py:131: 
70|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
71|tests/_parity_native.py:237: in require_native
72|    return load_native()
73|           ^^^^^^^^^^^^^
74|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
75|
76|so = None
77|
78|    def load_native(so: Optional[str] = None):
79|        """Load the compiled extension directly, bypassing the shadowing package.
80|    
81|        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale
82|        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and
83|        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /
84|        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to
85|        ``require_native()``.
86|        """
87|        if so is None:
88|            so = find_extension()
89|        if so is None:
90|>           raise NativeExtensionRequired(
91|                "compiled memdio_rs_native extension not found (run 'maturin build' in "
92|                "memdio-rs or pip install the wheel); parity cannot be verified"
93|            )
94|E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
95|
96|tests/_parity_native.py:192: NativeExtensionRequired
97|=============================== warnings summary ===============================
98|../p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636
99|  /tmp/opencode/p5-c8-rerun-venv/lib/python3.11/site-packages/_pytest/config/__init__.py:1636: PytestConfigWarning: Unknown config option: asyncio_mode
100|  
101|    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")
102|
103|-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
104|=========================== short test summary info ============================
105|ERROR tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5 - tests...
106|1 warning, 1 error in 0.24s
107|# exit: 1 (red_single_rc=1; nonzero as required)
108|# assessment: ERROR at setup of test_zlib_stream_c0_c5; tests._parity_native.NativeExtensionRequired; "compiled memdio_rs_native extension not found"; no collection/import error.
109|
110|================================================================================
111|RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py
112|MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic
113|================================================================================
114|EEEE.EEEE..                                                              [100%]
115|==================================== ERRORS ====================================
116|___________________ ERROR at setup of test_zlib_stream_c0_c5 ___________________
117|
118|    @pytest.fixture(scope="module")
119|    def rust():
120|        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
```

L61–120 content bytes (UTF-8, excluding LF) sum to **3,152 B**. Empty lines: L62, L68, L75, L77,
L95, L102, L109, L117. Non-empty lines are at column 0 except for indented traceback/quote lines
(notably L63 4, L65 8, L67 17, L72 4, L73 11, L78 4, L79–L86 8 (L80 4), L87/L89 8, L88 12,
L91/L92 16, L93 12, L99/L100 2, L101 4, L118/L119 4, L120 8 leading spaces). The `|` prefixes are
display-only additions. The single em dash (U+2014, on L111 `RED LEG B — WHOLE FILE: ...`) is preserved
byte-exact.

The slice spans the two red-leg pytest runs of the C8 evidence (native extension absent under
`MEMDIO_PARITY_REQUIRE=1`): L61–L96 the RED LEG A single-test error traceback for
`test_zlib_stream_c0_c5` — the `rust()` fixture calls `require_native()` (L66) → `load_native()` (L72)
→ raises `NativeExtensionRequired` (L90–L93) with the message "compiled memdio_rs_native extension not
found ..."; L97–L103 the warnings summary (`Unknown config option: asyncio_mode`); L104–L106 the
short test summary and `1 warning, 1 error in 0.24s`; L107 `# exit: 1 (red_single_rc=1; nonzero as
required)`; L108 the `# assessment:` line; L109 empty; L110–L113 the `RED LEG B — WHOLE FILE`
section header (whole test file, wheel absent, nonzero/gate diagnostic expected); L114 the
`EEEE.EEEE..` `[100%]` progress line; L115–L120 the `ERRORS` banner and the start of the first
setup error (again `test_zlib_stream_c0_c5`, the `rust()` fixture). L1–L60 and L121–L634 are outside
this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 60 quoted lines against the source `splitlines()` confirms **L61–L120 are
byte-exact**, including the underscores-delimited error headings (L61/L116), the caret marker lines
(L67/L73), the full `NativeExtensionRequired` message (L91/L92/L94), the warnings summary (L97–L103),
the `1 warning, 1 error in 0.24s` result (L106), the `red_single_rc=1` assessment (L107/L108), the
em dash (L111), and the `EEEE.EEEE..` progress line (L114). Line count confirmed two ways for the whole
file: `wc -l` = 634 and `splitlines()` = 634 (newline-terminated). Slice content = 3,152 B (3
non-ASCII bytes: em dash L111). All four copies are byte-identical (whole file).

## Consistency with existing reports

- Identity (35,134 B / 634 lines / SHA `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` / MD5 `ad1792b568e52cf576ad74636e9439a5` / blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` /
  mtime 03:45:28Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-exist-s26.md:7`, `review-work-p5-c8-evidence-header-b-s26.md:8`,
  `review-work-p5-c8-evidence-header-s26.md:16`, `review-work-p5-c8-evidence-lines-f-s26.md:8`,
  `review-work-p5-c8-evidence-sha-s26.md:12`, `review-work-p5-c8-files-s26.md:10`,
  `review-work-p5-c8-header-order-s26.md:9`, and the earlier exact-range reports
  `work-p5-c8-red-l61-120-bj/bo/bs/bv/by/cc/ce/cw/dh/dt/ea/eo/fo/fy/gh/gp/gy/he/hj/hm-s26.md` (plus the `l1-60`, `l1-19` and
  `l200-250` companions).
- Quoted content matches prior line-level quotes of this red-leg error section in those companions
  (the setup traceback, `NativeExtensionRequired` message, warnings summary, `1 warning, 1 error`,
  the RED LEG B header and `EEEE.EEEE..` progress). No conflicting quote found.
- Context note: C8 red leg is the native-extension-absent (`NativeExtensionRequired`) evidence paired
  with a green control; both legs here end nonzero with the gate diagnostic, as expected for the red
  leg. This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L61–120 of `phase5-results/c8-red-leg-scratch-venv.txt` are quoted verbatim above and verified
byte-exact. Source file: 634 lines / 35,134 B / SHA-256 `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` (MD5 `ad1792b568e52cf576ad74636e9439a5`) / blob `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`,
tracked-clean at `dfdef82`, mtime 2026-12-17T03:45:28Z. This was a read-only quote and identity check —
no pytest, build, benchmark, network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l61-120-ho-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
