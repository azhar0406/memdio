# WORK — L80–120 verbatim of c8-red-leg-scratch-venv.txt (s26-BF)

**Task:** quote lines 80–120 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:42:35Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **35,134 B** |
| Lines | **634 lines** (`wc -l` = 634 = `splitlines()`; newline-terminated) — L80–120 is a 41-line slice |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git blob / commit / mtime / mode | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` / 2026-12-17T03:45:28Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 25 non-ASCII bytes in the file (one U+2014 em dash at L111 within this slice) |

## L80–120 — verbatim (line number + `|` prefix added only for display)

```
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

Content bytes (UTF-8, excluding LF) for L80–120 sum to **2,442 B**. Whitespace details that are easy
to lose and were preserved: **L80 is four trailing spaces**, **L100 is two trailing spaces**;
L95, L102, L109 and L117 are empty; L81–L86/L89/L91–L92 use 8/12/16-space indentation; L90 and L105–L117 are at column 0 (pytest
`>`/`E` traceback markers and banners), while L118–L119 use 4-space indent and L120 uses 8-space
indent (the `rust()` fixture docstring). The only non-ASCII byte in this slice
is the U+2014 em dash in L111 (`RED LEG B — WHOLE FILE`).

The slice spans the end of **Red leg A** and the start of **Red leg B**: L81–L94 the tail of the
`load_native()` source excerpt and the `NativeExtensionRequired` traceback (with pytest's `>`/`E`
markers) naming the missing `memdio_rs_native` extension; L96 the error location `tests/_parity_native.py:192`;
L97–L106 the pytest warnings summary (`Unknown config option: asyncio_mode`), short test summary and
`1 warning, 1 error in 0.24s`; L107 the exit marker `# exit: 1 (red_single_rc=1; nonzero as required)`;
L108 the assessment; L110–L113 the `====`/`RED LEG B — WHOLE FILE: tests/test_native_python_byte_parity.py`/
`MEMDIO_PARITY_REQUIRE=1; native wheel absent; expected nonzero and gate diagnostic`/`====` banner;
and L114–L120 the whole-file run progress (`EEEE.EEEE..  [100%]`), `ERRORS` header, and the start of
the module-scoped `rust()` fixture.

## Byte-exact verification

A programmatic diff of the 41 quoted lines against the source `splitlines()` confirms **L80–L120 are
byte-exact**, including L80's four trailing spaces, L100's two trailing spaces, the four empty lines
(L95/102/109/117), the pytest `>`/`E` markers at L90/L94, the U+2014 em dash at L111, and the
`EEEE.EEEE..` progress string at L114. Line count confirmed two ways: `wc -l` = 634 and
`splitlines()` = 634.

## Consistency with existing reports

- Identity (35,134 B / 634 lines / SHA `c2c29cfb…97a46` / blob `5e45c44f` / `dfdef82` / mtime
  03:45:28Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-header-s26.md:16`, `review-work-p5-c8-evidence-sha-s26.md:12`,
  `review-work-p5-c8-files-s26.md:10`, `review-work-p5-c8-header-order-s26.md:9`,
  `work-p5-c8-approval-status-check-s26.md:31`, `work-p5-c8-approval-status-fix-s26.md:36,69`, and
  `work-p5-c8-approval-status-s26.md:29,62`.
- Quoted content matches prior line-level quotes: L90–L96 the `NativeExtensionRequired` traceback
  and `tests/_parity_native.py:192` location (`work-p5-c8-red-header-e-s26.md:57`); L94 the full
  `E … NativeExtensionRequired: compiled memdio_rs_native extension not found …` line
  (`phase5-local-run-matrix.md:152`, `work-p5-c8-ready-check-s23.md:42`); L106 `1 warning, 1 error
  in 0.24s` (`work-p5-c8-red-header-e-s26.md:57`); L107 exit marker; L111 the `RED LEG B — WHOLE
  FILE` banner (`work-p5-c8-red-header-e-s26.md:85`). This slice is adjacent to the companion reports
  `work-p5-c8-red-l40-80-be-s26.md` (L40–80) and `work-p5-c8-red-l200-250-ba-s26.md` (L200–250).
  No conflicting quote found.
- Context note: this is the C8 **red leg** evidence (native wheel absent, `MEMDIO_PARITY_REQUIRE=1`
  → setup errors, exit 1 as criterion 8 requires). This report merely quotes lines; it makes no
  criterion-status claim.

No discrepancy found.

## Verdict

L80–120 of `phase5-results/c8-red-leg-scratch-venv.txt` are quoted verbatim above and verified
byte-exact. Source file: 634 lines / 35,134 B / SHA-256 `c2c29cfb…97a46` (MD5 `ad1792b5…39a5`) /
blob `5e45c44f…8a16`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:45:28Z. This was a read-only
quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l80-120-bf-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
