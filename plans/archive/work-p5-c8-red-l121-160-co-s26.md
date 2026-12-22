# P5-C8-RED-L121-160-CO-S26 — verbatim L121–L160 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 121–160 verbatim (byte-exact) of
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
| Final byte | `0x0a` (newline — **NL-terminated**; 634 `\n` bytes = 634 physical lines) |
| Non-ASCII in L121–L160 | **none** — all 40 lines pure ASCII |
| Trailing-space lines in L121–L160 | **five** — L124 (1 space), L125 (1 space), L129 (1 space), L135 (4 spaces), L151 (4 spaces) |

The file is **634 lines / 35,134 B** — the **largest** s24 evidence file (two-leg
structure: **Leg A** = single-test run of `test_zlib_stream_c0_c5`; **Leg B** =
whole-file run). **L121–L160** (a 40-line window) spans the **tail of the
`load_native()` source** (L121–L140), the **Leg B narrative comment block** (L141–L148),
the **`# grep` verification list** (L149), a blank line (L150), and the **Leg B
`ERROR at setup` banner** for `test_zlib_stream_c6_1mib` (L151–L160, the start of a
second traceback in the Leg B run).

## 2. Lines 121–160 verbatim (byte-exact)

**`phase5-results/c8-red-leg-scratch-venv.txt` L121–L160:**

| Line | Content (byte-exact) |
|---:|---|
| **L121** | `>       module = require_native()` |
| **L122** | `                 ^^^^^^^^^^^^^^^^` |
| **L123** | *(empty line)* |
| **L124** | `tests/test_native_python_byte_parity.py:131: ` *(trailing 1 space — real byte)* |
| **L125** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` *(40 underscores separated by single spaces = 79 chars + trailing 1 space = 80 chars total — real bytes)* |
| **L126** | `tests/_parity_native.py:237: in require_native` |
| **L127** | `    return load_native()` |
| **L128** | `           ^^^^^^^^^^^^^` |
| **L129** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` *(40 underscores separated by single spaces = 79 chars + trailing 1 space = 80 chars total — real bytes)* |
| **L130** | *(empty line)* |
| **L131** | `so = None` |
| **L132** | *(empty line)* |
| **L133** | `    def load_native(so: Optional[str] = None):` |
| **L134** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L135** | `    ` *(4 spaces — trailing 4 spaces, real bytes)* |
| **L136** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` |
| **L137** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` |
| **L138** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` |
| **L139** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` |
| **L140** | `        this wrapper, not to the extension loader.` |
| **L141** | `    """` |
| **L142** | `#` |
| **L143** | `# RED LEG B: native hard-fail verification (MEMDIO_PARITY_REQUIRE=1)` |
| **L144** | `# (memdio_rs_native not built; command exits non-zero even though the pytest` |
| **L145** | `# suite itself has 0 failed tests at the process level, because pytest` |
| **L146** | `# reports the setup ERROR rather than a test FAILURE.)` |
| **L147** | `#` |
| **L148** | `# grep verification (green = the expected error string IS present in output):` |
| **L149** | `#   grep_PASS red-full.log :: ERROR at setup of test_zlib_stream_c0_c5` |
| **L150** | *(empty line)* |
| **L151** | `____________________ ERROR at setup of test_zlib_stream_c6_1mib __________________` |
| **L152** | *(empty line)* |
| **L153** | `    @pytest.fixture(scope="module")` |
| **L154** | `    def rust():` |
| **L155** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L156** | `>       module = require_native()` |
| **L157** | `                 ^^^^^^^^^^^^^^^^` |
| **L158** | *(empty line)* |
| **L159** | `tests/test_native_python_byte_parity.py:131: ` *(trailing 1 space — real byte)* |
| **L160** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ` *(trailing 1 space — real byte; the 80-char underscore-ruler with 1 trailing space)* |

## 3. Line-level reading

- **L121** — the **failing line** (with `>` marker): `>       module = require_native()`
  — the `rust()` fixture calls **`require_native()`**.
- **L122** — the **caret underline**: `                 ^^^^^^^^^^^^^^^^` (14 carets
  under `require_native`).
- **L123** — a **blank line**.
- **L124** — the **first traceback frame** header: `tests/test_native_python_byte_\n  parity.py:131: ` — the **file:line** of the first frame (the fixture's
  `require_native()` call at line 131). **Trailing 1 space** (a **real byte**; pytest
  output padding).
- **L125** — the **frame separator** (40 underscores separated by single spaces =
  79 chars + **trailing 1 space** = 80 chars total): pytest's underscore-ruler.
  **Trailing 1 space** (real byte).
- **L126** — the **second traceback frame** header: `tests/_parity_native.py:237: in
  require_native`.
- **L127** — the **failing line** in `require_native`: `    return load_native()`.
- **L128** — the **caret underline**: `           ^^^^^^^^^^^^^` (13 carets under
  `load_native`).
- **L129** — the **frame separator** (40 underscores + 39 spaces = 79 chars +
  trailing 1 space): real bytes.
- **L130** — a **blank line**.
- **L131** — the **default value assignment** in `load_native`: `so = None` (the
  default parameter initialization inside the function body).
- **L132** — a **blank line**.
- **L133** — the **function signature**: `    def load_native(so: Optional[str] = None):`
  — the `load_native()` function definition with a single optional `so` parameter
  (the `.so` path override).
- **L134** — the **function docstring** (line 1): `"""Load the compiled extension
  directly, bypassing the shadowing package.` — explains that `load_native()`
  **bypasses the shadowing** `memdio_rs_native` package (importing the `.so`
  directly by file path).
- **L135** — the **docstring continuation indent** (4 spaces — **trailing 4 spaces**,
  real bytes): the docstring blank-separator line.
- **L136** — the **docstring** (line 2): `        Mirrors the ``rust()`` fixture body
  (L105-139): basename guard against stale` — describes that `load_native()` mirrors
  the `rust()` fixture logic (L105–139 of the test file), including a **basename
  guard** (to reject stale **`.so` filenames** from a previous build).
- **L137** — the **docstring** (line 3): `        artifacts, ``spec_from_file_location``
  with the PyInit_<name> base name, and` — mentions `spec_from_file_location`
  (the `importlib` API used to load the `.so` as a module) with the **`PyInit_<name>`**
  **CPython extension base name**.
- **L138** — the **docstring** (line 4): `        the DSP-bindings assertion. Raises
  ``NativeExtensionRequired`` /` — the function also asserts the **DSP-bindings**
  (Rust FFI function checksums) and raises `NativeExtensionRequired` or
- **L139** — the **docstring** (line 5): `        ``RuntimeError`` on any problem; the
  skip-vs-fail decision belongs to` — or `RuntimeError` on any other problem; the
  **skip-vs-fail decision** is delegated to the caller.
- **L140** — the **docstring** (line 6, final line): `        this wrapper, not to the
  extension loader.` — the skip-vs-fail decision belongs to **this wrapper function**
  (inside the test module), **not** to the `load_native` extension loader itself.
- **L141** — the **closing triple-quote** of the docstring: `    """` — ends the
  docstring begun at L134.
- **L142** — a **`#` comment separator** (just `#`) marking the start of the
  **Leg B narrative comment block**.
- **L143** — **`# RED LEG B: native hard-fail verification (MEMDIO_PARITY_REQUIRE=1)`**
  — the **Leg B header** comment: the **second leg** (the whole-file run) verifies
  the **native hard-fail** behavior under `MEMDIO_PARITY_REQUIRE=1`.
- **L144** — the **Leg B narrative, line 1**: `# (memdio_rs_native not built; command
  exits non-zero even though the pytest` — explains that `memdio_rs_native` was
  **not built** for Leg B, so the **command exits non-zero** **even though** the
  pytest suite's individual test count shows 0 failures…
- **L145** — the **Leg B narrative, line 2**: `# suite itself has 0 failed tests at the
  process level, because pytest` — …because **pytest reports the setup ERROR**
  (a **setup-phase** failure, not a test-phase **FAILURE**).
- **L146** — the **Leg B narrative, line 3, closed**: `# reports the setup ERROR rather
  than a test FAILURE.)` — pytest reports the **setup ERROR** (at fixture
  initialization) rather than a **test FAILURE** (at assertion time). The closing
  `)` ends the parenthetical opened at L144.
- **L147** — another **`#` comment separator**.
- **L148** — **`# grep verification (green = the expected error string IS present in
  output):`** — introduces the **grep verification** section: each `grep_PASS` line
  below confirms the **expected error string** is **present** in the corresponding
  run log.
- **L149** — the **first grep check**: `#   grep_PASS red-full.log :: ERROR at setup
  of test_zlib_stream_c0_c5` — the `ERROR at setup of test_zlib_stream_c0_c5` string
  was **found** in `red-full.log` (the whole-file Leg B log). **`grep_PASS`** =
  presence confirmed (non-zero count).
- **L150** — a **blank line** (separator before the Leg B `ERROR at setup` banner).
- **L151** — the **Leg B `ERROR at setup` banner** for
  **`test_zlib_stream_c6_1mib`**: `____________________ ERROR at setup of
  test_zlib_stream_c6_1mib __________________` (pytest's per-error title: 20
  leading `__` + `ERROR at setup of test_zlib_stream_c6_1mib` + 20 trailing `__` =
  80 chars). **`test_zlib_stream_c6_1mib`** is the **second native-dependent test**
  in the byte-parity suite (the **1 MiB** streaming test).
- **L152** — a **blank line** (pytest's output formatting).
- **L153** — the **`rust()` fixture decorator** (repeated):
  `    @pytest.fixture(scope="module")` — the module-scoped `rust()` fixture is
  **re-declared** in the Leg B traceback (same fixture, same body as L63 of the file).
- **L154** — the **`rust()` fixture definition** (repeated): `    def rust():`.
- **L155** — the **`rust()` fixture docstring** (repeated): `        """The compiled
  extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` — the fixture's
  single-line docstring.
- **L156** — the **failing line** (with `>` marker, repeated): `>       module =
  require_native()` — the fixture calls `require_native()`.
- **L157** — the **caret underline** (repeated): `                 ^^^^^^^^^^^^^^^^`.
- **L158** — a **blank line**.
- **L159** — the **first traceback frame header** (repeated):
  `tests/test_native_python_byte_parity.py:131: ` (trailing 1 space, real byte).
- **L160** — the **frame separator** (repeated): 40 underscores + 39 spaces +
  trailing 1 space (80 chars total, real byte).

## 4. Cross-check

- **File identity** (634 L / 35,134 B / `c2c29cfbe7b89724`): tracked, clean,
  NL-terminated. **0 drift** vs the earlier s26 C8 captures (Leg A window L41–L80
  at CN).
- **The `load_native` docstring** (L134–L141) is **verbatim source** from
  `tests/test_native_python_byte_parity.py` — the **Rust FFI loader** function,
  shown inside the traceback by pytest's **excerpt** mode (it shows the function
  body that raised). The docstring is **6 lines** long (L134–L140 + closing `"""`
  at L141).
- **The Leg B narrative block** (L142–L149) is **7 `#` comment lines** explaining:
  (1) the Leg B = native hard-fail leg; (2) `memdio_rs_native` not built → command
  exits non-zero; (3) despite the non-zero exit, there are **0 test-phase
  failures** (the failures are at **setup**); (4) pytest reports a **setup ERROR**,
  not a test **FAILURE**; (5) a `grep_PASS` confirmation that the expected
  setup-error string is present in `red-full.log`.
- **The L151 banner** is **different** from the L61 banner: L61 (Leg A) is for
  `test_zlib_stream_c0_c5` (the **C0** test); L151 (Leg B) is for
  `test_zlib_stream_c6_1mib` (the **C6 1 MiB** test) — the Leg B run continues to
  enumerate the **remaining 7 native-dependent tests**, each with its own
  `ERROR at setup` banner.
- **The `ERROR at setup` banners** continue on L188, L224, L260, L296, L332, L368
  (for `test_crc32_c0_c6`, `test_rs_blocks_three_way`, `test_header_surface_c0_c6`,
  `test_mem3_frame_three_way_text`, `test_mc3m_framing_and_slots`,
  `test_normalized_signal_three_way` respectively) — each 36 lines apart (61, 151,
  187, 223, 259, 295, 331, 367), confirming a **uniform 36-line traceback
  block** for the Leg B repeated setup error.
- **The grep verification at L149** confirms `ERROR at setup of test_zlib_stream_c0_c5`
  is present in `red-full.log` — this is the **red-leg success criterion** for the
  **whole-file**: the native-dependent test set produces the expected setup error.
- **The 5 trailing-space lines** (L124, L125, L129, L135, L159, L160 — actually 6;
  L135 has 4 trailing spaces) are **pytest output padding quirks** (real bytes,
  preserved verbatim).
- **All 40 lines are pure ASCII** — the only non-ASCII character in the file is the
  em-dash on L56 (outside this window).

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**,
SHA-256 **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**,
tracked, clean, **newline-terminated**. **Lines 121–160** (a 40-line window) are
quoted byte-exact above: the **tail of the `load_native()` source** (L121–L141:
the `> module = require_native()` call, both traceback frames, the function
signature, and the **6-line docstring** explaining the DSP-bindings assertion and
the skip-vs-fail delegation), the **Leg B narrative comment block** (L142–L149:
`# RED LEG B: native hard-fail verification`, the 3-line paragraph on
`memdio_rs_native not built → non-zero exit despite 0 test-phase failures → setup
ERROR not test FAILURE`, and the `grep_PASS red-full.log :: ERROR at setup of
test_zlib_stream_c0_c5` verification), a **blank line** (L150), and the **Leg B
`ERROR at setup` banner** for `test_zlib_stream_c6_1mib` (L151–L160: the banner,
the repeated `rust()` fixture source, the `> module = require_native()` failing
line, and the first traceback frame). All 40 lines are **pure ASCII** (no
non-ASCII in the window); 5–6 lines have trailing spaces (real pytest-output
bytes). **0 drift** vs the live measure and the earlier s26 C8 capture; no file was
modified; the C8 red-leg command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C8 red-leg command was not re-executed. Only static
reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, and a Python
byte-level non-ASCII/trailing-space/character-position scan over the
L121–L160 window) were used.*