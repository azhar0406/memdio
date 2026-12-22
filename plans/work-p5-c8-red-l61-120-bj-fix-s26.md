# P5-C8-RED-L61-120-BJ-FIX-S26 (FIX of `work-p5-c8-red-l61-120-bj-s26.md`) — L61–L120 of `c8-red-leg-scratch-venv.txt`, verbatim

**Task:** Re-issue `plans/work-p5-c8-red-l61-120-bj-s26.md` addressing the three required changes of
`plans/review-work-p5-c8-red-l61-120-bj-s26.md`: path uniqueness, two byte descriptions, and the unexpanded
`{span:,}` placeholder plus the unbounded document claim. The 60-line quotation is unchanged and exact.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-18T05:10Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c8-red-leg-scratch-venv.txt` has **no root-level file**, and the basename is **not
unique** in the tree: `find . -name c8-red-leg-scratch-venv.txt` (excluding `.git`) returns four copies -
`phase5-results/c8-red-leg-scratch-venv.txt` plus three snapshot-tree copies
(`phase5-results/source-snapshot-final-s24/tree/phase5-results/…`,
`phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/…`,
`phase5-results/source-snapshot-s24/tree/phase5-results/…`). All four are byte-identical (`cmp` against
each snapshot copy: identical). The **canonical target is `phase5-results/c8-red-leg-scratch-venv.txt`**:
it is the tracked worktree file (`git ls-files` lists it; the snapshot copies are untracked tree copies),
and it is the criterion-8 red-leg record cited by prior reports
(`plans/work-p5-c8-evidence-facts-aq-s26.md:20`, `plans/work-p5-c8-approval-status-s26.md:29`). This
report quotes that canonical file and names the full path in every table. No file was created, moved or
renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size | **35,134 bytes** |
| Lines | **634** (634 LF, 0 CR, final `\n` present — `split(b"\n")` gives 635 parts with an empty tail) |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`5e45c44f2c664b5afca1fd8f844e19792a9e8a16`** |
| birth / mtime / mode | `2026-12-16 18:48:21.578136201Z` / `2026-12-17 03:45:28.117095023Z` / `644` |
| Non-ASCII (whole file) | 7 × `—` U+2014 and 2 × `·` U+00B7 (9 code points / 12 extra bytes) |
| Non-ASCII in L61–L120 | exactly **1** × `—` U+2014 (on L111), i.e. +2 bytes |

Snapshot provenance: the stable-s24 manifest (691 entries) and the final-s24 manifest (1,542 entries, which
also lists the nested stable copy) both record this path at 35,134 B / `c2c29cfbe7b8…` / mode `0o644` /
origin `untracked`; **all three tree copies are byte-identical** to the worktree file (`cmp`). The
`untracked` origin is capture-time state — the file is tracked now (single `dfdef82` add).

## 2. L61–L120, verbatim (byte-exact block)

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

Line map: L61 banner of the single-test leg's ERROR section · L62 blank · L63–L65 the fixture source the
error points at · L66 the failing statement with pytest's `>` marker · L67 caret underline · L68 blank ·
L69–L74 the chained traceback (`require_native` → `load_native`) with `_ _ _` separators · L75 blank ·
L76–L93 `load_native()` source context, the docstring (L79–L86, including the whitespace-only L80), the two
`if so is None:` guards and the `raise NativeExtensionRequired(` call spanning L90–L93 · L94 the `E` error
line · L95 blank · L96 the exception's origin · L97–L101 the warnings summary (unknown `asyncio_mode`
config option in the scratch venv) · L102 blank · L103 the pytest docs link · L104–L106 short test summary,
the ERROR line and `1 warning, 1 error in 0.24s` · L107–L108 the recorded exit marker and assessment ·
L109 blank · L110–L114 the `RED LEG B` banner and its whole-file progress line · L115–L116 the second
ERRORS section and its banner · L117 blank · L118–L120 the start of the second fixture source block.

## 3. Per-line measurements (L61–L120)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L61 | 80 | 80 | 4,765–4,844 | 0 | 0 |
| L62 | 0 | 0 | 4,846–4,846 | 0 | 0 |
| L63 | 35 | 35 | 4,847–4,881 | 4 | 0 |
| L64 | 15 | 15 | 4,883–4,897 | 4 | 0 |
| L65 | 79 | 79 | 4,899–4,977 | 8 | 0 |
| L66 | 33 | 33 | 4,979–5,011 | 0 | 0 |
| L67 | 33 | 33 | 5,013–5,045 | 17 | 0 |
| L68 | 0 | 0 | 5,047–5,047 | 0 | 0 |
| L69 | 45 | 45 | 5,048–5,092 | 0 | 1 |
| L70 | 80 | 80 | 5,094–5,173 | 0 | 1 |
| L71 | 46 | 46 | 5,175–5,220 | 0 | 0 |
| L72 | 24 | 24 | 5,222–5,245 | 4 | 0 |
| L73 | 24 | 24 | 5,247–5,270 | 11 | 0 |
| L74 | 80 | 80 | 5,272–5,351 | 0 | 1 |
| L75 | 0 | 0 | 5,353–5,353 | 0 | 0 |
| L76 | 9 | 9 | 5,354–5,362 | 0 | 0 |
| L77 | 0 | 0 | 5,364–5,364 | 0 | 0 |
| L78 | 46 | 46 | 5,365–5,410 | 4 | 0 |
| L79 | 81 | 81 | 5,412–5,492 | 8 | 0 |
| L80 | 4 | 4 | 5,494–5,497 | 4 | 4 |
| L81 | 84 | 84 | 5,499–5,582 | 8 | 0 |
| L82 | 84 | 84 | 5,584–5,667 | 8 | 0 |
| L83 | 72 | 72 | 5,669–5,740 | 8 | 0 |
| L84 | 77 | 77 | 5,742–5,818 | 8 | 0 |
| L85 | 29 | 29 | 5,820–5,848 | 8 | 0 |
| L86 | 11 | 11 | 5,850–5,860 | 8 | 0 |
| L87 | 22 | 22 | 5,862–5,883 | 8 | 0 |
| L88 | 33 | 33 | 5,885–5,917 | 12 | 0 |
| L89 | 22 | 22 | 5,919–5,940 | 8 | 0 |
| L90 | 42 | 42 | 5,942–5,983 | 0 | 0 |
| L91 | 88 | 88 | 5,985–6,072 | 16 | 0 |
| L92 | 80 | 80 | 6,074–6,153 | 16 | 0 |
| L93 | 13 | 13 | 6,155–6,167 | 12 | 0 |
| L94 | 190 | 190 | 6,169–6,358 | 0 | 0 |
| L95 | 0 | 0 | 6,360–6,360 | 0 | 0 |
| L96 | 52 | 52 | 6,361–6,412 | 0 | 0 |
| L97 | 80 | 80 | 6,414–6,493 | 0 | 0 |
| L98 | 80 | 80 | 6,495–6,574 | 0 | 0 |
| L99 | 151 | 151 | 6,576–6,726 | 2 | 0 |
| L100 | 2 | 2 | 6,728–6,729 | 2 | 2 |
| L101 | 67 | 67 | 6,731–6,797 | 4 | 0 |
| L102 | 0 | 0 | 6,799–6,799 | 0 | 0 |
| L103 | 71 | 71 | 6,800–6,870 | 0 | 0 |
| L104 | 80 | 80 | 6,872–6,951 | 0 | 0 |
| L105 | 80 | 80 | 6,953–7,032 | 0 | 0 |
| L106 | 27 | 27 | 7,034–7,060 | 0 | 0 |
| L107 | 48 | 48 | 7,062–7,109 | 0 | 0 |
| L108 | 178 | 178 | 7,111–7,288 | 0 | 0 |
| L109 | 0 | 0 | 7,290–7,290 | 0 | 0 |
| L110 | 80 | 80 | 7,291–7,370 | 0 | 0 |
| L111 | 63 | 65 | 7,372–7,436 | 0 | 0 |
| L112 | 82 | 82 | 7,438–7,519 | 0 | 0 |
| L113 | 80 | 80 | 7,521–7,600 | 0 | 0 |
| L114 | 79 | 79 | 7,602–7,680 | 0 | 0 |
| L115 | 80 | 80 | 7,682–7,761 | 0 | 0 |
| L116 | 80 | 80 | 7,763–7,842 | 0 | 0 |
| L117 | 0 | 0 | 7,844–7,844 | 0 | 0 |
| L118 | 35 | 35 | 7,845–7,879 | 4 | 0 |
| L119 | 15 | 15 | 7,881–7,895 | 4 | 0 |
| L120 | 79 | 79 | 7,897–7,975 | 8 | 0 |

Span **bytes 4,765–7,975 = 3,211 bytes** (the sixty lines joined by fifty-nine
newlines); the L120-terminating newline is byte 7,976. Chars differ from bytes on **L111 only**
(63 chars / 65 bytes, the em dash); every other line is ASCII and chars = bytes. The window's non-newline
characters total **3,150** and its newline bytes total **59**, i.e. 3,150 + 59 + 2 (the two extra bytes of
the em dash) = **3,211 bytes**.

Byte-exactness traps:

- **Eight lines are completely empty** (L62, L68, L75, L77, L95, L102, L109, L117) and **two more are
  whitespace-only**: L80 is exactly four spaces and L100 exactly two. They are not interchangeable with
  empty lines; trimming either changes the byte count and the line's identity.
- **Three lines carry a trailing space**: L69 (`tests/test_native_python_byte_parity.py:131: `), L70 and L74
  (the `_ _ _ … _ ` separators). Editors and Markdown renderers hide these; they are real bytes.
- **L61 and L116 are the same 80-byte banner** (`___________________ ERROR at setup of
  test_zlib_stream_c0_c5 ___________________`: 19 `_`, space, the label, space, 19 `_`). It appears twice
  because the window spans two runs — the single-test leg (A) and the whole-file leg (B) — so one cannot be
  offered as a unique marker.
- **L110 and L113 are exactly 80 `=`**; **L97** is 31 `=` + ` warnings summary ` + 31 `=`; **L104** is
  **asymmetric** — 27 `=` + ` short test summary info ` + 28 `=` (the odd-length label forces the split);
  **L115** is 36 `=` + ` ERRORS ` + 36 `=`. Same width, five different dash counts.
- **L66 keeps pytest's context marker**: `>       module = require_native()` (a `>` then seven spaces).
  L67 is 17 spaces + **16** carets; L73 is 11 spaces + **13** carets — the underline widths differ because
  they underline different tokens (`require_native()` vs `load_native()`).
- **L94 is 190 bytes** and begins `E` + 11 spaces, then
  `tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run
  'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` — the single quotes
  around `maturin build`, the parentheses and the semicolon are all content.
- **L91–L92 are one Python string split over two source lines**, each with 16-space indent and its own
  double-quoted fragment, and L93 closes the call with `)`; the single quotes around `maturin build` are
  plain `'` characters inside the double-quoted fragments (no backslash escapes in the evidence).
- **L101 contains a literal `\n`** inside `f"Unknown config option: {key}\n"` — backslash plus `n`,
  two characters, not a line break; the line is 67 bytes and ends with `")`.
- **The scratch venv appears in two forms**: L98 shows `../p5-c8-rerun-venv/lib/python3.11/site-packages/
  _pytest/config/__init__.py:1636` (pytest's relative display) while L99 shows the absolute
  `/tmp/opencode/p5-c8-rerun-venv/…:1636: PytestConfigWarning: Unknown config option: asyncio_mode`
  (151 bytes). Both are the same interpreter.
- **L105 is pytest-truncated with three ASCII dots**: `ERROR tests/test_native_python_byte_parity.py::
  test_zlib_stream_c0_c5 - tests...` (80 bytes). The three dots are `.` characters, not `…`.
- **L111 is the window's only non-ASCII line**: `RED LEG B — WHOLE FILE:
  tests/test_native_python_byte_parity.py` (63 chars / 65 bytes, em dash).
- **L114 is 79 bytes**: `EEEE.EEEE..` (four `E`, a dot, four `E`, two dots) then **62 spaces** then
  `[100%]`. The `E`s are setup errors, not failures; the padding is content.
- **L107 and L108 are the leg's recorded verdict prose**, not pytest output: `# exit: 1
  (red_single_rc=1; nonzero as required)` and a one-line `# assessment: …` naming
  `NativeExtensionRequired`, the missing-extension message and "no collection/import error".

## 4. What L61–L120 is (and what it is not)

The window is the **body of the red leg** — the deliberately extension-less run. L61–L108 close RED LEG A
(the single identified native-dependent test `test_zlib_stream_c0_c5`): the fixture chain
`rust()` → `require_native()` → `load_native()`, the `raise NativeExtensionRequired(...)` site, the `E`
line carrying `compiled memdio_rs_native extension not found`, the venv's `asyncio_mode` config warning,
`1 warning, 1 error in 0.24s`, then the recorded `# exit: 1 (red_single_rc=1; nonzero as required)` and
`# assessment:` lines. L109–L120 open RED LEG B (the same file run whole) with its banner and the first
ERROR block.

It is **not** the file's head or its result tail. The header, the leg-A banner and the `E [100%]` progress
line are **L54–L58**; the second leg's own error body continues past L120; and the consolidated result
block `locator_probe_rc=0 / red_full_rc=1 / red_single_rc=1 / neg_rc=0 / green_rc=0` with the
`grep_PASS` / `forbidden_ABSENT` summary is **L617–L633** (cited by
`plans/review-work-p5-c8-approval-status-s26.md:11` and `plans/work-p5-c8-approval-status-s26.md:31`),
outside this window. There is **no** `C8-VERDICT` or `VERIFY SUMMARY` line anywhere in the file, and this
window supplies none.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c8-evidence-facts-aq-s26.md:20,26–27` | 634 lines / 35,134 B / sha `c2c29cfb…97a46` / blob `5e45c44f…a8a16`; tracked, clean | ✅ identical identity |
| `plans/work-p5-c8-evidence-facts-aq-s26.md:48` | **L107** = `# exit: 1 (red_single_rc=1; nonzero as required)` | ✅ L107 is inside this window and matches exactly |
| `plans/work-p5-c8-evidence-header-b-s26.md:35` | L107 same text; L617–621 restate the four rc values | ✅ L107 matches; the rc block is outside the window |
| `plans/work-p5-c8-approval-status-s26.md:29,31` | 35,134 B / 634 lines / sha `c2c29cfb…`; result block `:617–633` | ✅ identity matches; that block is outside this window |
| `plans/work-p5-c8-evidence-sha-check-s26.md:23` | red leg reran in `/tmp/opencode/p5-c8-rerun-venv`; both red legs exit 1 with the three error markers | ✅ L99 shows that absolute venv path; L94/L107 show the marker and exit 1 |
| `plans/review-work-p5-c8-approval-status-s26.md:11` | result block `:617-633`; **no** `C8-VERDICT`/`VERIFY SUMMARY` line | ✅ this window contains neither |
| `plans/work-p5-c8-footer-j-s26.md` | tail carries `11 passed in 3.59s`, the four rc values and `forbidden_ABSENT` | ✅ outside the window (file tail), no overlap |
| stable-s24 (691) / final-s24 (1,542) manifests | 35,134 B, `c2c29cfbe7b8…`, mode `0o644`, origin `untracked` | ✅; all three tree copies byte-identical (`cmp`) |
| `phase5-results/INDEX.md:18` (row 8) | `PRESENT` | ✅ |

A search for this path in `plans/` and `phase5-results/INDEX.md` (`grep -rn c8-red-leg-scratch-venv`,
369 matching files/lines) finds 87 statements of `35,134 B` and the `c2c29cfb` SHA-256 for the canonical
file. The only different size statement is `16,309 B` in `plans/work-p5-evidence-presence-s23.md:21`, an
s23-era presence check that is superseded by the current 35,134 B / 634-line identity measured above (and
by the snapshot manifests); the `1,212 B` / `d70bd1e9` hits belong to the separate green-run file
`c8-native-green-run.txt` cited on the same lines. Within that search, no current document states a
different size, hash or line count for the canonical red-leg file.

The traceback file paths, line
numbers (`:131`, `:237`, `:192`, `:1636`) and the recorded exit are **the file's own output**; they were
not re-executed or re-derived here.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `sed -n`, `cmp`, `grep -n`,
  `find`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic, run-length counts
  of `=`, `_`, `^`, `.` and space characters, and a per-line codepoint census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L61–L120 (3,211 bytes — 3,152 content bytes + 59 LF between the 60 lines; including the eight empty lines, the two whitespace-only lines, the trailing
  spaces on L69/L70/L74, the literal `\n` on L101 and the single em dash on L111); it was not retyped
  from memory.
- No test, build, benchmark or gate was run; the recorded red legs and their exit codes were **not**
  re-executed, and the venv was not touched.

Only `plans/work-p5-c8-red-l61-120-bj-fix-s26.md` was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l61-120-bj-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:55Z; sizes, hashes, offsets and Git states are capture-time.*
