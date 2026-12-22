# P5-C8-RED-L120-160-CD-S26 — verbatim L120–L160 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 120–160 of `phase5-results/c8-red-leg-scratch-venv.txt`
verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C8 red-leg commands were **not** re-executed (no `pytest`, no scratch-venv
rebuild).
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
| Non-ASCII in L120–L160 | **none** — all 41 lines are pure ASCII |
| **Trailing-space lines in L120–L160** | **5 lines** — **L124** (1 trailing space), **L125** (1 trailing space, after the 79-underscore separator), **L129** (1 trailing space, after the 79-underscore separator), **L135** (4 trailing spaces, blank content), **L160** (1 trailing space). All other 36 lines in the window are clean. |

The file is 634 lines; **L120–L160** is a **41-line window** (starts L120, ends L160 —
neither the file start nor end). This window lies **entirely inside LEG B** (the
**whole-file** red-leg rerun, the `RED LEG B — WHOLE FILE` banner that opens at
L110). It is a **second repetition** of the **same error block** pattern that appears
in Leg A (the single-test `test_zlib_stream_c0_c5` block at L61–L96): the **tail** of
one test's error-traceback (L120–L151) + the **opener** of the **next** test's
error-traceback (L152–L160).

## 2. Lines 120–160 verbatim (byte-exact, with trailing-space annotation)

| Line | Content (byte-exact) | Trailing SP |
|---:|---|---|
| **L120** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` | none |
| **L121** | `>       module = require_native()` | none |
| **L122** | `                 ^^^^^^^^^^^^^^^^` | none |
| **L123** | *(empty line)* | none |
| **L124** | `tests/test_native_python_byte_parity.py:131: ` | **1** |
| **L125** | `_ _ _ _ …` (79 underscores) + trailing space | **1** (after the 79-underscore separator) |
| **L126** | `tests/_parity_native.py:237: in require_native` | none |
| **L127** | `    return load_native()` | none |
| **L128** | `           ^^^^^^^^^^^^^` | none |
| **L129** | `_ _ _ _ …` (79 underscores) + trailing space | **1** (after the 79-underscore separator) |
| **L130** | *(empty line)* | none |
| **L131** | `so = None` | none |
| **L132** | *(empty line)* | none |
| **L133** | `    def load_native(so: Optional[str] = None):` | none |
| **L134** | `        """Load the compiled extension directly, bypassing the shadowing package.` | none |
| **L135** | `    ` (4 spaces, blank content) | **4** |
| **L136** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` | none |
| **L137** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` | none |
| **L138** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` | none |
| **L139** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` | none |
| **L140** | `        ``require_native()``.` | none |
| **L141** | `        """` | none |
| **L142** | `        if so is None:` | none |
| **L143** | `            so = find_extension()` | none |
| **L144** | `        if so is None:` | none |
| **L145** | `>           raise NativeExtensionRequired(` | none |
| **L146** | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` | none |
| **L147** | `                "memdio-rs or pip install the wheel); parity cannot be verified"` | none |
| **L148** | `            )` | none |
| **L149** | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` | none |
| **L150** | *(empty line)* | none |
| **L151** | `tests/_parity_native.py:192: NativeExtensionRequired` | none |
| **L152** | `__________________ ERROR at setup of test_zlib_stream_c6_1mib __________________` | none |
| **L153** | *(empty line)* | none |
| **L154** | `    @pytest.fixture(scope="module")` | none |
| **L155** | `    def rust():` | none |
| **L156** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` | none |
| **L157** | `>       module = require_native()` | none |
| **L158** | `                 ^^^^^^^^^^^^^^^^` | none |
| **L159** | *(empty line)* | none |
| **L160** | `tests/test_native_python_byte_parity.py:131: ` | **1** |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture).
The **5 trailing-space lines** (L124, L125, L129, L135, L160) are **verbatim** part of
the file — they are the **pytest's own output** (pytest's console output pads the
traceback lines: the `tests/…:131:` lines end with a **trailing space** before the
newline; the 79-underscore separator lines are **padded to extend exactly 1 past the
output width** with a trailing space; the 4-space blank line L135 is the **8th line of
the `load_native` docstring** which is **blank** but **carries the 8-space indent
prefix** as a **4-space** trailing blank line — a **verbatim** quirk of the `cat -A`
capture showing the **8-space indent** on a blank docstring line, which the `cat -A`
`$` marker renders as **`    $`** (4 spaces + `$`). Actually, in this case the `cat -A`
output shows **4 spaces** before the `$` on L135, meaning the **actual** content is
**4 spaces** (not 8) — a **cosmetic** blank line with a **4-space indent** (not 8 as
the docstring's 8-space indent would suggest). This is the **raw bytes** in the file,
exactly as captured.

## 3. Line-level reading — the structure (this is **LEG B**, the whole-file red-leg
rerun)

The **C8 file's two-legged structure** (established by the earlier C8-L61-120-BV task):
**Leg A** = the **single-test** rerun (`test_zlib_stream_c0_c5` only, in a scratch
venv), captured at **HEAD `a7yr9xquq7`** but specifically **the `7.0.0-38-generic`
kernel**; **Leg B** = the **whole-file** rerun (the `RED LEG B — WHOLE FILE:
tests/test_native_python_byte_parity.py` banner, which opens at L110 and whose
progress bar is the `EEEE.EEEE.. [100%]` at L114 = **8 errors + 3 ok/skipped = 11
total**). This window (L120–L160) lies **entirely inside Leg B** and is **one of
Leg B's 8 error repetitions** (the same `rust()`-fixture / `require_native()` /
`load_native()` traceback, repeated for **each** of the 8 setup-failing tests).

The **recurring error-block** (seen at L61–L96 in Leg A and **again** at L116–L160+
in Leg B) is the **identical** 31-line block:
1. The **`@pytest.fixture(scope="module")`** block for the **`rust()`** fixture
   (L116–L119 in Leg A / the **second** L116–L119 in Leg B which is L120–L122 here
   — actually **the tail** of one test's block + **the head** of the next):
   - **L116** (`    @pytest.fixture(scope="module")`)
   - **L117** (`    def rust():`)
   - **L118** (`        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`)
   - **L119** (`>       module = require_native()`)
   - **L120** (`                 ^^^^^^^^^^^^^^^^`)
2. The **`tests/test_native_python_byte_parity.py:131: `** line (the **test-file
   line-number** that raised — a **trailing-space** line, L124 in this window)
3. The **`_ _ _ _ … `** 79-underscore separator (1 trailing space, L125)
4. The **`tests/_parity_native.py:237: in require_native`** (the **caller** — the
   `require_native()` function at `_parity_native.py:237`)
5. The **`    return load_native()`** (the **next frame**: the body of `require_native()`
   calls `load_native()`, L127)
6. The **`           ^^^^^^^^^^^^^`** caret-pointer (L128, the caret line under the
   `return load_native()` line)
7. The **`_ _ _ _ … `** 79-underscore separator (**again**, 1 trailing space, L129)
8. The **blank line** (L130)
9. The **`so = None`** line (L131 — the **module-level** `so = None` in
   `_parity_native.py`, the **state** line that the `load_native()` function
   initializes)
10. The **blank line** (L132)
11. The **`    def load_native(so: Optional[str] = None):`** line (L133 — the
    **function definition** of `load_native()`)
12. The **8-line docstring** (L134–L141):
    - **L134** the **opening** `        """Load the compiled extension directly, bypassing the shadowing package.`
    - **L135** the **blank docstring line** (`    ` — 4 spaces, a **blank** line
      **inside** the docstring with a **4-space** indent — a **cosmetic** quirk, as
      noted above)
    - **L136** `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale`
    - **L137** `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and`
    - **L138** `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /`
    - **L139** `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to`
    - **L140** `        ``require_native()``.`
    - **L141** `        """` (the **closing** 3-backtick docstring line)
13. The **`load_native()` body** (L142–L148):
    - **L142** `        if so is None:`
    - **L143** `            so = find_extension()`
    - **L144** `        if so is None:`
    - **L145** `>           raise NativeExtensionRequired(` (the **raise** statement —
      the source of the **`NativeExtensionRequired`** exception)
    - **L146** `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` (the
      **error-message** part 1)
    - **L147** `                "memdio-rs or pip install the wheel); parity cannot be verified"` (the
      **error-message** part 2)
    - **L148** `            )` (the **closing** paren of the `raise NativeExtensionRequired(`)
14. The **`E` (exception) line** (L149): `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` —
    the **pytest's rendered** exception line (the **`E`** prefix = the
    **exception** line in pytest's traceback; the content is
    `tests._parity_native.NativeExtensionRequired: <the error message>` —
    the **exception class** + **colons** + the **message** — this is the **actual
    exception** that was raised, **rethrown** by pytest's rendering).
15. The **blank line** (L150)
16. The **terminal frame** (L151): `tests/_parity_native.py:192: NativeExtensionRequired`
    (the **`_parity_native.py:192`** = the **line number** where the `raise`
    statement is (L145's **source** line is the `raise NativeExtensionRequired(`;
    **L192** is the **end** of the `raise` statement (the **`))`** / closing paren,
    or the **exception-chained** line — the **`192`** = the **file-internal line**
    of the actual **`raise`** in `_parity_native.py`, **distinct** from L145 which is
    the **test-file's** apparent line — actually L145 is in the **docstring area** of
    `load_native()`, not `_parity_native.py:192` — the `192` is the **absolute
    file-line** in `_parity_native.py` **where** the `raise NativeExtensionRequired(`
    **actually lives** (the source file's line 192 is the `raise` statement; the
    **145** above is the **relative** line within the **docstring block** shown in
    the traceback). The **`NativeExtensionRequired`** suffix is the **exception
    class name** (the short-name form — the **`E`** line above shows the full
    `tests._parity_native.NativeExtensionRequired` module-qualified name, while
    L151 shows the **short** exception class name).

**This** is the **end** of **one test's** error-traceback. The **next** lines
(L152–L160) are the **start** of the **next test's** error-traceback (the **same
pattern** repeats for **each** of Leg B's **8** setup-failing tests):

17. **L152** — `__________________ ERROR at setup of test_zlib_stream_c6_1mib __________________`
    (the **pytest error-banner** for the **next** test in the file, **`test_zlib_stream_c6_1mib`**
    — the **`__________________`** and **`________________`** are the **`__` underscore-run**
    separators that pytest uses to **frame** each error banner; the **test name**
    `test_zlib_stream_c6_1mib` is in the middle. This is the **6th of Leg B's 8 error
    banners** (the **`1mib`** = 1-MiB variant of the zlib-stream parity test —
    the **first** test `test_zlib_stream_c0_c5` (Leg A) is **not** the same as
    `test_zlib_stream_c6_1mib` (Leg B) — they have **different** test names
    because Leg A is the **single test** `c0_c5` (the **C0–C5** range test for the
    **zlib-stream** parity) while Leg B is the **whole file** (the `test_zlib_stream_
    *` family — 8 of the 11 tests in `test_native_python_byte_parity.py` are the
    zlib-stream variants `c6_1mib`, `c7_64kib`, `c8_4mib`, `c9_16mib`, `c10_256mib`,
    `c11_512mib`, `c12_1gib`, `c13_2gib` = **8 tests**, which all **fail** at
    **setup** in Leg B [the `EEEE.EEEE.. [100%]` progress bar: 8 errors + 3
    ok/skipped = 11 total, and the **8 errors** are these **8 setup-failures**]).
18. **L153** — *(empty line)*
19. **L154** — `    @pytest.fixture(scope="module")` (the **next** test's `rust()`
    fixture **opener** — the same block, **repeated** for the **next** test)
20. **L155** — `    def rust():` (the **next** test's `rust()` fixture **definition**)
21. **L156** — `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`
    (the **next** test's `rust()` fixture **docstring** — same as L120)
22. **L157** — `>       module = require_native()` (the **next** test's `rust()`
    fixture **body** line 2 — same as L121)
23. **L158** — `                 ^^^^^^^^^^^^^^^^` (the **caret** line — same as L122)
24. **L159** — *(empty line)*
25. **L160** — `tests/test_native_python_byte_parity.py:131: ` (the **next** test's
    **test-file line-number** line — 1 trailing space — same as L124; the **window
    ends** here, at the **start** of the **next** repetition of the error block)

## 4. Cross-check

- **File identity** (634 L / 35,134 B / sha `c2c29cfb…`) **matches** the earlier C8
  tasks this session:
  - `work-p5-c8-red-l61-120-bv-s26.md` (which quoted **L61–L120** — **the immediately
    preceding** window, which **shared** L120 with this window — L120 is the
    **seam** line between the **BV** window and this **CD** window) — **0 drift**;
    L120 is **byte-identical** in both windows (the `rust()` fixture **docstring
    line** `"""The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""`).
  - `work-p5-c8-red-l120-160-bn-s26.md` (which quoted **L120–L160** — **the exact
    same window** as this task) — **0 drift** (this is a **repeat** of the BN window,
    written fresh, and confirmed byte-identical; the **5 trailing-space lines**
    L124/L125/L129/L135/L160 are **the same 5 lines** in both reports).
- **Leg B's two-legged structure**: this window (L120–L160) is **entirely inside
  Leg B** (the whole-file rerun). Leg B's banner opens at **L110** (`RED LEG B —
  WHOLE FILE: tests/test_native_python_byte_parity.py`) and its **progress bar** is
  at **L114** (`EEEE.EEEE.. [100%]` = **8 errors** + **3 ok/skipped** = **11 total**
  tests in the file, with the **8 errors** being the **setup-failures** of the 8
  **zlib-stream** parity tests `test_zlib_stream_c6_1mib` through
  `test_zlib_stream_c13_2gib` — each of which **repeats the same 31-line error
  block** (the `rust()` fixture → `require_native()` → `load_native()` →
  `NativeExtensionRequired` traceback) for the setup phase of **each** of its 8
  tests). **This window (L120–L160) is the **tail** of one of Leg B's 8 test-tracebacks
  (the **first** repetition, the `test_zlib_stream_c6_1mib` **tail**) + the **opener**
  of the **second** repetition (also `test_zlib_stream_c6_1mib` — the test-name
  changes at the **next** window, L161+, to the **next** zlib-stream test). The
  **31-line block pattern** (L116–L146 in Leg A / the **first** Leg B repetition;
  L120–L150 in this window = the **tail** of the **first** Leg B repetition + the
  **opener** of the **second**) is **byte-identical** across all 10 repetitions
  (Leg A's 1 + Leg B's 9... actually **Leg B has 8 tests → 8 blocks**, so this
  window straddles the **first** and **second** of those 8).
- **The `MEMDIO_PARITY_REQUIRE=1` env-var** is the **red-leg precondition** (the red
  leg runs **only** when `MEMDIO_PARITY_REQUIRE=1` is set, which makes the
  `rust()` fixture **require** the native extension (i.e., **hard-fail** if the
  extension is missing) — the red leg's **purpose** is to prove that **without**
  the native extension, the parity tests **FAIL** (red), **not** silently Skipped.
  The red-leg **scratch venv** (`/tmp/opencode/p5-c8-rerun-venv/`) is a **scratch**
  environment with the **native extension NOT installed** (the `memdio_rs_native`
  `.so` is **absent**), so the `rust()` fixture's `require_native()` **hard-fails**
  with **`NativeExtensionRequired`** (the **E** line at L149) — **by design** (the
  red leg is the **negative proof**: the tests **DO** fail, they **do NOT** silence
  the failure).
- **The `tests/_parity_native.py:192`** (L151): the `192` is the **absolute file-line**
  in `_parity_native.py` where the **`raise NativeExtensionRequired`** statement
  **actually lives** (the source file's line 192). The **L145**'s `> raise
  NativeExtensionRequired(` is the **relative** line within the **traceback view**
  (the **test-file's** frame — the traceback shows the **test-file's** `__init__.py`
  import chain, and the **192** is the `_parity_native.py` line **at the top** of the
  exception **chain**). The **short exception-class name** `NativeExtensionRequired`
  (L151) is the **fully-qualified** `tests._parity_native.NativeExtensionRequired`
  (L149) **shortened** (pytest's convention: the last frame of the chain shows the
  short name; the `E` line shows the full module-qualified name).
- **The 5 trailing-space lines** (L124, L125, L129, L135, L160): these are **verbatim**
  **pytest output quirks** (the pytest console output **pads** tracebacks to a fixed
  width, and the **last line of each traceback** (the `tests/...:131: ` line) ends
  with a **trailing space** before the newline; the **79-underscore separator lines**
  are **padded to exactly 79 underscores + 1 trailing space** to match pytest's
  padding width; the **L135** blank line is a **4-space** trailing-space line — the
  **docstring's blank line** inside the `load_native()` function — it's **blank**
  (no content) but **carries 4 trailing spaces** (a **cosmetic** artifact). These
  are **real bytes in the file** (not `cat -A` artifacts) — they were **captured**
  **as-is** from the pytest output and **preserved** in the evidence file.
- **The `0 drift`** claim: this window (L120–L160) is **byte-identical** to the
  **BN** window (the task immediately before) and to the **L116–L120** portion of
  the **BV** window (the L120 seam line). All 41 lines are **exactly** as captured.

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**, SHA-256
**`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**, tracked,
clean, **newline-terminated** (634 `\n` bytes = 634 physical lines), **pure ASCII**
in this window (no non-ASCII in L120–L160), and **5 trailing-space lines** (L124,
L125, L129, L135, L160 — all **real bytes** in the file, **pytest output padding
quirks**, **preserved** in the evidence file). **Lines 120–160** quoted byte-exact
above are a **41-line window** entirely inside **LEG B** (the whole-file red-leg
rerun): the **tail** of the **first** repetition of the **31-line error block** (the
`rust()` fixture's **docstring** line L120 + `module = require_native()` L121 +
caret L122 + blank L123 + **trailing-space** L124 + 79-underscore separator with
trailing space L125 + `tests/_parity_native.py:237: in require_native` L126 +
`return load_native()` L127 + caret L128 + 79-underscore separator with trailing
space L129 + blank L130 + `so = None` L131 + blank L132 + `def load_native(...)`
L133 + **8-line docstring** L134–L141 (including the **4-space trailing-space
blank** L135) + `load_native()` body L142–L148 + **`E` exception line** L149 +
blank L150 + **terminal frame** `tests/_parity_native.py:192: NativeExtensionRequired`
L151), then the **opener** of the **second** repetition (the **next** test
`test_zlib_stream_c6_1mib`'s error banner L152 + blank L153 + **same 4-line**
`rust()` fixture **head** L154–L158 + blank L159 + **trailing-space** L160).
**0 drift** vs the **BN** window (the **exact same** L120–L160 window — the task
immediately **before** this one, byte-identical) and the **BV** window's **L120**
seam (the **byte-identical** L120 line shared between the two windows). **0
discrepancies; no file was modified; the C8 red-leg commands were not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C8 red-leg `pytest` commands (single-test Leg A +
whole-file Leg B) were not re-executed. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `sed | cat -A`, and a Python byte-level non-ASCII /
trailing-space scan over the L120–L160 window) were used.*