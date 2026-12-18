# P5-C8-RED-L200-250-BA-S26 — verbatim L200–250 of c8-red-leg-scratch-venv.txt

**Task:** Quote lines 200–250 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C8 red-leg pytest run in
the scratch venv was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| **Lines (`wc -l`)** | **634** |
| **Bytes (`wc -c`)** | **35,134 B** |
| **SHA-256 (16-prefix)** | `c2c29cfbe7b89724` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 634 `\n` bytes = 634 physical lines) |

L200–L250 is a **51-line** interior window (the file is 634 lines; the window neither starts nor
ends at the file boundary).

## 2. Lines 200–250 verbatim (byte-exact)

Each line is newline-terminated (trailing `$` in the `cat -A` capture); L207 / L243 carry a
trailing-space artifact (rendered `    $`, i.e. four spaces then EOL) present in the source.

| Line | Content (byte-exact) |
|---:|---|
| **L200** | `           ^^^^^^^^^^^^^` |
| **L201** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _` (72 `_` + spacing; trailing space before EOL) |
| **L202** | *(empty line)* |
| **L203** | `so = None` |
| **L204** | *(empty line)* |
| **L205** | `    def load_native(so: Optional[str] = None):` |
| **L206** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L207** | `     ` (four spaces, EOL — trailing-space artifact) |
| **L208** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` |
| **L209** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` |
| **L210** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` |
| **L211** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` |
| **L212** | `        ``require_native()``.` |
| **L213** | `        """` |
| **L214** | `        if so is None:` |
| **L215** | `            so = find_extension()` |
| **L216** | `        if so is None:` |
| **L217** | `>           raise NativeExtensionRequired(` |
| **L218** | `                "compiled memdio_rs_native extension not found (run 'maturin build' in "` |
| **L219** | `                "memdio-rs or pip install the wheel); parity cannot be verified"` |
| **L220** | `            )` |
| **L221** | `E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified` |
| **L222** | *(empty line)* |
| **L223** | `tests/_parity_native.py:192: NativeExtensionRequired` |
| **L224** | `__________________ ERROR at setup of test_rs_blocks_three_way __________________` |
| **L225** | *(empty line)* |
| **L226** | `    @pytest.fixture(scope="module")` |
| **L227** | `    def rust():` |
| **L228** | `        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""` |
| **L229** | `>       module = require_native()` |
| **L230** | `                 ^^^^^^^^^^^^^^^^` |
| **L231** | *(empty line)* |
| **L232** | `tests/test_native_python_byte_parity.py:131: ` (trailing space before EOL) |
| **L233** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _` (72 `_` + spacing; trailing space before EOL) |
| **L234** | `tests/_parity_native.py:237: in require_native` |
| **L235** | `    return load_native()` |
| **L236** | `           ^^^^^^^^^^^^^` |
| **L237** | `_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _` (72 `_` + spacing; trailing space before EOL) |
| **L238** | *(empty line)* |
| **L239** | `so = None` |
| **L240** | *(empty line)* |
| **L241** | `    def load_native(so: Optional[str] = None):` |
| **L242** | `        """Load the compiled extension directly, bypassing the shadowing package.` |
| **L243** | `     ` (four spaces, EOL — trailing-space artifact) |
| **L244** | `        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale` |
| **L245** | `        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and` |
| **L246** | `        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /` |
| **L247** | `        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to` |
| **L248** | `        ``require_native()``.` |
| **L249** | `        """` |
| **L250** | `        if so is None:` |

## 3. Reading of the window

This window is the **middle of the C8 red leg's** pytest traceback dump (the scratch venv has **no
`memdio_rs_native` wheel**, so every native-parity test **hard-fails** at marker `_parity_native`. The
window contains **two consecutive traceback blocks** of the same failure:

- **L200–L223** — the **tail of the previous test's traceback**: the `load_native` source (L203–L220)
  and the raised **`E … NativeExtensionRequired: compiled memdio_rs_native extension not found
  (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified`** (L221),
  pointing at `tests/_parity_native.py:192` (L223). This is the red reason: the extension is absent
  in the scratch environment.
- **L224–L250** — the **next test's traceback banner**
  `___ ERROR at setup of test_rs_blocks_three_way ___` (L224) and the start of its identical
  `rust()`/`require_native()`/`load_native()` source dump (L226–L250). The two blocks are
  **byte-identical** in their `load_native` body (L203–L220 ≡ L239–L250), confirming the failure
  repeats per-test rather than diverging.

## 4. Cross-check

- Identity (634 L / 35,134 B / sha `c2c29cfb…`) matches the earlier C8 red-header-identity task
  (`work-p5-c8-red-header-identity-w-s26.md`) — **live re-measure confirms 0 drift**.
- The red-leg content (the `load_native` body + `NativeExtensionRequired` raised + the per-test
  `ERROR at setup of …` banner) is consistent with the C8 red header (the 4-command red run in a
  scratch venv with no wheel) and with criterion 8's "native-required gate fails when native is
  absent" proof.
- L224 names a specific test, `test_rs_blocks_three_way` — one of the native-parity tests that require
  the missing extension.

## 5. Conclusion

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B**, SHA-256
**`c2c29cfbe7b89724…`**, tracked, clean, newline-terminated. **Lines 200–250** are quoted byte-exact
above: a 51-line interior window of the C8 red-leg traceback dump containing two consecutive
`_parity_native` blocks — the tail `NativeExtensionRequired` / `parity cannot be verified` failure
(L221) for `tests/_parity_native.py:192` (L223), and the `ERROR at setup of test_rs_blocks_three_way`
banner (L224) leading into the identical `require_native()` → `load_native()` dump (L229–L250). The
window shows the same "compiled extension not found" red reason repeating per test. **0
discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C8 red-leg run was not re-executed.*