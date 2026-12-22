# P5-C8-RED-L120-160-BN-S26 — verbatim L120–L160 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 120–160 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C8 red-leg command was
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
| Non-ASCII | **none** in L120–L160 (the whole file is pure ASCII) |

The file is 634 lines; **L120–L160** is a **41-line** interior window (starts L120, ends L160 — neither
the file start nor end). This window sits inside the **ERROR at setup** traceback block of the C8
red leg (a `NativeExtensionRequired` failure, because the scratch venv has **no compiled wheel
installed** — the opposite of the green leg `c8-native-green-run.txt`, where the wheel is installed
and all 81 pass).

## 2. Lines 120–160 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L120** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L121** | `>       module = require_native()` |
| **L122** | `                 ^^^^^^^^^^^^^^^^` |
| **L123** | *(empty line)* |
| **L124** | `tests/test_native_python_byte_parity.py:131: ` (1 trailing space) |
| **L125** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _` (pytest separator) |
| **L126** | `tests/_parity_native.py:237: in require_native` |
| **L127** | `    return load_native()` |
| **L128** | `           ^^^^^^^^^^^^^` |
| **L129** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _` (pytest separator) |
| **L130** | *(empty line)* |
| **L131** | `so = None` |
| **L132** | *(empty line)* |
| **L133** | `    def load_native(so: Optional[str] = None):` |
| **L134** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L135** | `    ` (4 spaces) |
| **L136** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` |
| **L137** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` |
| **L138** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` |
| **L139** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` |
| **L140** | `        ``require_native()``.` |
| **L141** | `        """` |
| **L142** | `        if so is None:` |
| **L143** | `            so = find_extension()` |
| **L144** | `        if so is None:` |
| **L145** | `>           raise NativeExtensionRequired(` |
| **L146** | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| **L147** | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| **L148** | `            )` |
| **L149** | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| **L150** | *(empty line)* |
| **L151** | `tests/_parity_native.py:192: NativeExtensionRequired` |
| **L152** | `____________________ ERROR at setup of test_zlib_stream_c6_1mib __________________` |
| **L153** | *(empty line)* |
| **L154** | `    @pytest.fixture(scope="module")` |
| **L155** | `    def rust():` |
| **L156** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L157** | `>       module = require_native()` |
| **L158** | `                 ^^^^^^^^^^^^^^^^` |
| **L159** | *(empty line)* |
| **L160** | `tests/test_native_python_byte_parity.py:131: ` (1 trailing space) |

Trailing spaces are explicit: L124 and L160 end with **1 trailing space** (pytest's `: ` continuation
marker); L135 is **4 spaces**. All other lines carry no trailing whitespace.

## 3. Reading of the window

- **L120–L122** — the **first half of the `rust()` fixture setup failure**: the docstring
  `"""The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` (L120), then the failing
  line `> module = require_native()` (L121) with the `^^^^^^^^^^^^^^^^` caret-mapping (L122) —
  pytest marks the `>` line as the setup line that raised.
- **L123–L124** — blank + `tests/test_native_python_byte_parity.py:131: ` (the file:line of the
  raised setup, with 1 trailing space) — the traceback advances from the test file into the helper.
- **L125** — a pytest **separator** (`_ _ _ …`).
- **L126–L128** — the **helper frame**: `tests/_parity_native.py:237: in require_native`,
  `    return load_native()` with caret (L128) — `require_native()` is forwarding to `load_native()`.
- **L129** — another pytest separator (`_ _ _ …`).
- **L130–L148** — the **`load_native` source block** (the helper's body as printed in the traceback):
  the module-level `so = None` (L131), then `def load_native(so: Optional[str] = None):` (L133) with
  its multi-line docstring (L134–L141, line L135 being the 4-space continuation of the docstring)
  explaining it mirrors the `rust()` fixture body (L105–L139): basename guard against stale artifacts,
  `spec_from_file_location` with the `PyInit_<name>` base name, the DSP-bindings assertion; and
  `if so is None: so = find_extension()` (L142–L143), then the **raise site**
  `if so is None: > raise NativeExtensionRequired(` (L144–L148) with the message text lines
  (L146–L147):
  `"compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install
  the wheel); parity cannot be verified"`.
- **L149** — the **`E` exception line**: `E tests._parity_native.NativeExtensionRequired: compiled
  memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel);
  parity cannot be verified` — the **red-leg error**: because the scratch venv has no installed
  wheel (`find_extension()` returned `None`), the extension is not found and the parity gate
  **hard-fails** (it does not skip — `MEMDIO_PARITY_REQUIRE=1` turns it into a raise).
- **L151** — the terminal frame line: `tests/_parity_native.py:192: NativeExtensionRequired`.
- **L152–L160** — the **second consecutive `_parity_native` ERROR block** beginning: L152 is the
  `____ ERROR at setup of test_zlib_stream_c6_1mib ____` heading (a different test in the same
  module), then the repeated fixture setup (L154–L158: the `@pytest.fixture(scope="module")` +
  `def rust():` + the identical docstring + the identical `> module = require_native()` + caret) and
  L160 returns to `tests/test_native_python_byte_parity.py:131: ` — the **identical failure repeating
  for the next test**, which is the signature of the C8 red leg (every `rust()`-fixture test errors at
  setup for the same reason: no wheel in the scratch venv).

## 4. Cross-check / context

This is the **C8 RED leg** — `tests/test_native_python_byte_parity.py` run under the parity gate
(`MEMDIO_PARITY_REQUIRE=1`) in a **scratch venv** where the `memdio_rs_native` wheel is **not
installed**. The expected red behavior is: the `rust()` fixture → `require_native()` →
`load_native()` → `find_extension()` returns `None` → `raise NativeExtensionRequired` → **every
`rust()`-fixture setup errors** (a hard fail, no skip, because the gate requires the native
extension). The window shows two consecutive such blocks (the first ending at L151, the second
opening at L152–L160). The expected green behavior is the **complementary file**
`c8-native-green-run.txt` (the same module with the wheel installed → all 81 pass). The two legs
together establish criterion 8: native byte-parity with the wheel **green** and the scratch-venv
(without the wheel) **red**, both recorded evidence.

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**, SHA-256
**`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`**, tracked, clean,
newline-terminated, **pure ASCII**. **Lines 120–160** (a 41-line interior window) are quoted
byte-exact above: the tail of one `rust()`-fixture setup failure (L120–L122: the failing
`module = require_native()` + caret), the advance file:line (L124) and separators (L125, L129), the
`require_native` → `load_native` frame (L126–L128), the **`load_native` source + docstring** (L131–
L141, incl. the 4-space continuation on L135), the **raise site** and its
`NativeExtensionRequired` message (L144–L147), the **`E` exception line** (L149), the terminal frame
(L151), and the **opening of the second identical ERROR block** for `test_zlib_stream_c6_1mib`
(L152–L160 — the same `NO WHEEL` red failure repeating). This is the defining pattern of the C8 red
leg: **every `rust()`-fixture test errors at setup because the wheel is absent** (hard-fail under
`MEMDIO_PARITY_REQUIRE=1`). **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C8 red-leg command (scratch venv) was not re-executed and no venv was rebuilt.*