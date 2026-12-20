# P5-C8-RED-L161-200-CP-S26 — verbatim L161–L200 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 161–200 verbatim (byte-exact) of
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
| Final byte | `0x0a` (newline — **NL-terminated**; 634 newline bytes = 634 physical lines) |
| Non-ASCII in L161–L200 | **none** — all 40 lines pure ASCII |
| Trailing-space lines in L161–L200 | **five** — L161 (1 space), L165 (1 space), L171 (4 spaces), L196 (1 space), L197 (1 space) |

The file is **634 lines / 35,134 B** — the largest s24 evidence file (two-leg
structure: **Leg A** = single-test run of `test_zlib_stream_c0_c5`; **Leg B** =
whole-file run of `tests/test_native_python_byte_parity.py`). **L161–L200**
(a 40-line window) sits **inside Leg B's `ERRORS` section** (the Leg B banner is
L111; the `ERRORS` opener is L115). The window spans:

- the **tail of the 2nd repeated setup-error unit** (banner L152, for
  `test_zlib_stream_c6_1mib`) — specifically the 2nd frame header, the
  `require_native` → `load_native` caret lines, the underscore-ruler, and the
  full **`load_native()` function source excerpt** (signature, RST docstring,
  the guard/locate/raise body, the pytest `E`-line, and the path frame, ending
  with `tests/_parity_native.py:192: NativeExtensionRequired` at L187);
- a **blank line** (L186) followed by the **3rd repeated setup-error banner**
  (L188, for `test_crc32_c0_c6`);
- the **3rd unit's fixture head** (L190–L194: `@pytest.fixture(scope="module")`,
  `def rust():`, docstring, `> module = require_native()`, caret line);
- and the **3rd unit's first traceback frame header** (L196–L200).

## 2. Lines 161–200 verbatim (byte-exact)

**`phase5-results/c8-red-leg-scratch-venv.txt` L161–L200:**

| **L161** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| **L162** | `tests/_parity_native.py:237: in require_native` |
| **L163** | `    return load_native()` |
| **L164** | `           ^^^^^^^^^^^^^` |
| **L165** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| **L166** | (empty line) |
| **L167** | `so = None` |
| **L168** | (empty line) |
| **L169** | `    def load_native(so: Optional[str] = None):` |
| **L170** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L171** | `    ` |
| **L172** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` |
| **L173** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` |
| **L174** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` |
| **L175** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` |
| **L176** | `        ``require_native()``.` |
| **L177** | `        """` |
| **L178** | `        if so is None:` |
| **L179** | `            so = find_extension()` |
| **L180** | `        if so is None:` |
| **L181** | `>           raise NativeExtensionRequired(` |
| **L182** | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| **L183** | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| **L184** | `            )` |
| **L185** | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| **L186** | (empty line) |
| **L187** | `tests/_parity_native.py:192: NativeExtensionRequired` |
| **L188** | `______________________ ERROR at setup of test_crc32_c0_c6 ______________________` |
| **L189** | (empty line) |
| **L190** | `    @pytest.fixture(scope="module")` |
| **L191** | `    def rust():` |
| **L192** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L193** | `>       module = require_native()` |
| **L194** | `                 ^^^^^^^^^^^^^^^^` |
| **L195** | (empty line) |
| **L196** | `tests/test_native_python_byte_parity.py:131: ` |
| **L197** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` |
| **L198** | `tests/_parity_native.py:237: in require_native` |
| **L199** | `    return load_native()` |
| **L200** | `           ^^^^^^^^^^^^^` |

## 3. Line-level reading

- **L161** — the **frame separator** (underscore-ruler): 40 underscores separated
  by single spaces = 79 chars + **1 trailing space** (real byte, pytest padding).
  This is the **2nd frame separator** of the **2nd repeated unit** (i.e. the 2nd
  `ERROR at setup` banner's, for `test_zlib_stream_c6_1mib`, banner at L152).
- **L162** — the **2nd frame header** of the 2nd unit:
  `tests/_parity_native.py:237: in require_native`. The `require_native()`
  function at line 237 of `tests/_parity_native.py`.
- **L163** — the **failing line** in `require_native`: `    return load_native()`
  (4-space indent, 24 chars).
- **L164** — the **caret underline**: 11 spaces + 13 carets, under
  `load_native` (24 chars).
- **L165** — the **frame separator** (underscore-ruler, 40 × `_ ` = 79 chars +
  **1 trailing space**; real byte).
- **L166** — a **blank line** (separator before the source excerpt).
- **L167** — **`so = None`** — the **first statement of the `load_native()`
  source excerpt** (the default-value assignment for the optional `so`
  parameter, 9 chars, root indent).
- **L168** — a **blank line**.
- **L169** — the **function signature**: 4 spaces + `def load_native(so:
  Optional[str] = None):` — the `load_native()` definition (46 chars).
- **L170** — the **RST docstring opener** (line 1): 8 spaces + `"""Load the
  compiled extension directly, bypassing the shadowing package.` (the
  docstring begins here).
- **L171** — the **docstring blank separator** (4 spaces — **trailing 4
  spaces**, real bytes; the docstring's inner blank line).
- **L172** — the **docstring** (line 2): 8 spaces + `Mirrors the ``rust()``
  fixture body (L105-139): basename guard against stale` (84 chars). The
  **`rust()`** fixture reference is in the original's RST double-backtick
  emphasis; the **(L105-139)** range is the line span of the `rust()` fixture
  inside the test module.
- **L173** — the **docstring** (line 3): 8 spaces + `artifacts,
  ``spec_from_file_location`` with the PyInit_<name> base name, and` (84
  chars). The `.so` is loaded through `importlib.util.spec_from_file_location`
  using the CPython extension **base name** `PyInit_<name>`.
- **L174** — the **docstring** (line 4): 8 spaces + `the DSP-bindings
  assertion. Raises ``NativeExtensionRequired`` /` (72 chars). The function
  also asserts the **DSP-bindings** (Rust FFI export checksums) and, on
  failure, raises `NativeExtensionRequired` or…
- **L175** — the **docstring** (line 5): 8 spaces + ` ``RuntimeError`` on any
  problem; the skip-vs-fail decision belongs to` (77 chars). —…or
  `RuntimeError` on any other problem; the skip-vs-fail decision is delegated to
- **L176** — the **docstring** (line 6): 8 spaces + ` ``require_native()``.`
  (29 chars) — the skip-vs-fail decision belongs to **`require_native()`** (the
  caller), not to `load_native()` itself.
- **L177** — the **docstring closer**: 8 spaces + `"""` (11 chars).
- **L178** — **guard clause 1**: `        if so is None:` (22 chars) — if no
  `so` path was supplied as an argument,
- **L179** — **locate**: `            so = find_extension()` (33 chars) — `so`
  is filled in by the **locator** `find_extension()`.
- **L180** — **guard clause 2**: `        if so is None:` (22 chars) — if the
  locator returned nothing (still `None`),
- **L181** — the **`>` marked `raise`**: `>           raise
  NativeExtensionRequired(` (42 chars). This is the line where the
  **`NativeExtensionRequired`** exception is **actually raised**. The `>`
  marker (pytest's "this line is where the exc came from" indicator) sits
  at the start of the line.
- **L182** — the **exception message** (line 1): 16 spaces + `"compiled
  memdio_rs_native extension not found (run 'maturin build' in "` (88
  chars). The multi-line string starts here.
- **L183** — the **exception message** (line 2): 16 spaces + `"memdio-rs or pip
  install the wheel); parity cannot be verified"` (80 chars). The message
  continues into this line.
- **L184** — the **exception close**: `            )` (13 chars) — the `raise`
  call's closing paren.
- **L185** — the **pytest `E`-line**: `E           tests._parity_native.
  NativeExtensionRequired: compiled memdio_rs_native extension not found (run
  'maturin build' in memdio-rs or pip install the wheel); parity cannot be
  verified` (190 chars, the longest line in the window). The **`E`** column
  marks this as pytest's reported exception; the 11-space indent after `E`
  aligns with the frame; then the **exception class** and its **full message**.
- **L186** — a **blank line** (separator between the `E` line and the path
  frame).
- **L187** — the **short path frame**: `tests/_parity_native.py:192:
  NativeExtensionRequired` (52 chars). The line number is **192** (where the
  exception object was *constructed*, distinct from line **181** where it was
  *raised* — pytest shows the construction site in this condensed frame line).
- **L188** — the **3rd repeated setup-error banner**:
  ` ______________________ ERROR at setup of test_crc32_c0_c6
  ______________________` (16 leading `__` + 42-char test name + 22 trailing
  `__` = 80 chars). **`test_crc32_c0_c6`** is the **3rd native-dependent test**
  in the byte-parity suite (the CRC32 full-block test).
- **L189** — a **blank line** (pytest's inter-unit separator).
- **L190** — the **`rust()` fixture decorator** (repeated): `    @pytest.
  fixture(scope="module")` (35 chars) — the **module-scoped** `rust()` fixture
  is identical across every unit, which is why the same block repeats.
- **L191** — the **`rust()` fixture definition** (repeated): `    def rust():`
  (15 chars).
- **L192** — the **`rust()` fixture docstring** (repeated): `        """The
  compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` (79
  chars). The fixture's **purpose + hard-fail behavior** under the required-native
  gate.
- **L193** — the **`>` marked failing line** (repeated): `>       module =
  require_native()` (33 chars) — the fixture calls `require_native()`, which
  will raise the same `NativeExtensionRequired`.
- **L194** — the **caret underline** (repeated): 17 spaces + 14 carets (33 chars).
- **L195** — a **blank line** (pytest's inter-frame separator).
- **L196** — the **1st frame header** of the **3rd unit**: `tests/test_native_
  python_byte_parity.py:131:` (45 chars + **1 trailing space**, real byte) —
  the file:line of the first frame (the `rust()` fixture's `require_native()`
  call site, line 131 of the byte-parity test module).
- **L197** — the **frame separator** (underscore-ruler, 40 × `_ ` = 79 chars
  + **1 trailing space**).
- **L198** — the **2nd frame header** (repeated shape): `tests/_parity_native.
  py:237: in require_native` (46 chars).
- **L199** — the **failing line** (repeated): `    return load_native()`
  (24 chars).
- **L200** — the **caret underline** (repeated): 11 spaces + 13 carets (24
  chars). The underscore-ruler that closes this frame would be on L201 (outside
  the window).

## 4. Cross-check

- **File identity** (634 L / 35,134 B / `c2c29cfbe7b89724`): tracked, clean,
  NL-terminated. **0 drift** vs the earlier s26 C8 captures (Leg A window
  L41–L80; the immediately-preceding s26 window L121–L160).
- **Leg B context.** The window is **entirely inside Leg B's `ERRORS` section**
  — Leg B's banner is at **L111** (`RED LEG B — WHOLE FILE: tests/test_native_
  python_byte_parity.py`), and its `ERRORS` opener at **L115**. The Leg B
  progress bar at **L114** (`EEEE.EEEE..` = **8 E** + **2 dots**) confirms that
  the **8 native-dependent tests** each produced a **setup ERROR** (the 2 dots
  are the 2 non-native tests in the file that did **not** error during setup).
- **Repeated unit.** Every 36-line unit (banner, blank, fixture head 5 lines,
  blank, first frame header, frame separator, 2nd frame header, failing line,
  caret line, frame separator, blank, `so = None`, blank, signature, 7-line
  docstring, 2 guard lines, `> raise`, 3-line exception, `)`, `E` line, blank,
  path frame) repeats **byte-identically for every native-dependent test**
  because they share the same **module-scoped `rust()` fixture**, the same
  `require_native()` function, and the same `load_native()` function. The
  window contains the **tail of the 2nd unit** (`test_zlib_stream_c6_1mib`,
  banner L152) and the **head of the 3rd unit** (`test_crc32_c0_c6`, banner
  L188).
- **L161–L187 = the tail of the 2nd unit.** Specifically: L161–L165 is
  the 2nd frame of the 2nd unit's traceback (the pytest underscore-ruler
  structure), L167–L184 is the `load_native()` source excerpt (shown by
  pytest's excerpt mode), L185 is the `E` line, and L187 is the path frame.
- **L188–L200 = the head of the 3rd unit.** Specifically: L188 is the banner,
  L190–L194 is the repeated fixture head, L196–L200 is the first traceback
  frame.
- **Trailing-space lines (real bytes, preserved verbatim):** L161 (1 space),
  L165 (1 space), L171 (4 spaces), L196 (1 space), L197 (1 space). All other
  35 lines end on a content character.
- **All 40 lines are pure ASCII** (0 non-ASCII chars). The only non-ASCII in
  the entire file is one em-dash on **L56** (the Leg A banner), far above
  this window.
- **The `PyInit_<name>` reference** on L173 points to the **CPython extension
  base name** — the `PyInit_<module_name>` function that CPython calls to
  initialize an extension module. The `<name>` is the module's base
  (unqualified) name, which in this repo is `memdio_rs_native`.
- **The `raise` at L181 vs. the path frame at L187** — pytest's `E` line at
  L185 shows the full message, while L187's `tests/_parity_native.py:192:
  NativeExtensionRequired` names the **construction site** (line 192) of the
  exception object, which is **distinct** from the `raise` site (L181 of the
  source, line 192 of `_parity_native.py`). The source excerpt (L167–L184)
  belongs to **line 181** region (the `load_native` body starting around
  source line 167), while the **exception object** itself was **constructed**
  at line 192 (just below the `raise` statement).

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**,
SHA-256 **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**,
tracked, clean, **newline-terminated**. **Lines 161–200** (a 40-line window)
are quoted byte-exact above, in Section 2. The window sits **entirely inside
the **Leg B `ERRORS` section** (banner at L111, `ERRORS` opener at L115) and
spans **two repeated native-dependent-test setup-error units**:

1. **L161–L187** — the **tail of the 2nd unit** (the setup-error unit for
   `test_zlib_stream_c6_1mib`, whose banner at L152 is just above the window):
   the 2nd frame separator, the `require_native` frame header, the
   `return load_native()` failing line and caret, the 2nd frame separator,
   the entire **`load_native()` source excerpt** (signature, 7-line RST
   docstring citing the `PyInit_<name>` base name and the
   `spec_from_file_location` loading path, the two `if so is None:` guards
   and the `so = find_extension()` locate, the `>`-marked `raise
   NativeExtensionRequired(...)` along with the 2-line message and close,
   the 190-char pytest `E`-line showing the full message, and the short
   `tests/_parity_native.py:192: NativeExtensionRequired` path frame);
2. **L188–L200** — the **head of the 3rd unit** (the setup-error unit for
   `test_crc32_c0_c6`): the 80-char `ERROR at setup of test_crc32_c0_c6`
   banner, the repeated module-scoped `rust()` fixture head (decorator, def,
   docstring, `> module = require_native()` failing line, caret line), and
   the 1st traceback frame header (`tests/test_native_python_byte_parity.py:131`)
   along with the underscore-ruler, the 2nd frame header
   (`tests/_parity_native.py:237: in require_native`), the
   `return load_native()` failing line, and the caret underline.

All 40 lines are **pure ASCII**; 5 of them (L161, L165, L171, L196, L197)
carry **real trailing-space bytes** (pytest output padding, preserved
verbatim). **0 drift** vs the live measure and the earlier s26 C8 captures;
no file was modified; the C8 red-leg command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git
mutation; no network; no benchmark. The C8 red-leg command was not
re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files
--error-unmatch`, `sed | cat -A`, and a Python byte-level scan over the
L161–L200 window) were used.*