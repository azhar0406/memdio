# P5-C3-SHIM-Q-S26 — `tests/_parity_native.py`: size, lines, sha256, top-level functions

**Task:** record the live size, line count and SHA-256 of `tests/_parity_native.py` and list its
top-level functions.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was **not** invoked and the
module was **not** imported (it was only parsed as text with `ast.parse`), so no byte code was
written.
**Capture:** 2026-12-17T15:37:46Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Bytes** | **12,626** |
| **Lines** | **313** (313 `\n`, trailing newline present, LF only, no CR) |
| **SHA-256** | **`01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa`** |
| MD5 | `5715040e6a880865674731d13bc5f6dd` |
| **Top-level functions** | **14** |
| Top-level classes | **1** — `NativeExtensionRequired(RuntimeError)` (`:71–76`), with **no** methods |
| Nested functions | 0 (14 = 14; the AST walk finds no inner `def`s) |
| Module-level constants | 5 + 1 alias (`:44`, `:49`, `:50–64`, `:67`, `:68`, `:177`) |
| Module docstring | yes (`:1–26`) |

The file is a **support module, not a test module**: it defines no `test_*` function and is collected
as zero tests by pytest, yet pytest imports it as `tests._parity_native` from the four parity suites
(§5).

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/_parity_native.py` |
| **Bytes** | **12,626** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **313** (`wc -l` = 313; `len(bytes.splitlines())` = 313; `raw.count(b"\n")` = 313) |
| SHA-256 | `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` |
| MD5 | `5715040e6a880865674731d13bc5f6dd` |
| Git | **tracked**, clean (`git status --porcelain` = 0 lines) |
| Last commits touching it | `dfdef82` 2026-12-17 `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`; `aa45cb3` 2026-12-13 `test(parity): Python three-way parity, determinism, matrix and loader suites` |
| mtime / birth | `2026-12-16 18:56:25.539159278Z` / `2026-12-16 13:26:51.760391230Z`, mode 644 |
| Snapshot copies | three byte-identical copies (12,626 B / `01aacb2c…9baaa`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

The file ends at `:313` (inside `assert_normalized_peak`) with a trailing newline — not truncated.

## 3. Top-level definitions (15: 14 functions + 1 class)

| # | Line range | Kind | Definition (source line, stripped) | Docstring first line |
|---:|---|---|---|---|
| 1 | 71–76 | class | `class NativeExtensionRequired(RuntimeError):` | "The native extension is required (MEMDIO_PARITY_REQUIRE) but unavailable." |
| 2 | 79–81 | function | `def parity_required() -> bool:` | "Return True when ``MEMDIO_PARITY_REQUIRE`` demands the native extension." |
| 3 | 84–108 | function | `def _compatible_extension_suffixes() -> tuple[str, ...]:` | "Return the extension filename suffixes valid for this interpreter's ABI." |
| 4 | 111–114 | function | `def _is_compatible_extension(path) -> bool:` | "True iff *path* is ``memdio_rs_native`` + an ABI suffix for this interpreter." |
| 5 | 117–135 | function | `def _iter_active_interpreter_search_dirs():` | "Yield unique search directories visible to the active interpreter." |
| 6 | 138–153 | function | `def _iter_candidates():` | "Yield compatible ``memdio_rs_native`` extensions installed for this interpreter." |
| 7 | 156–173 | function | `def find_extension() -> Optional[str]:` | "Return the newest compatible ``memdio_rs_native`` extension path, or None." |
| 8 | 180–221 | function | `def load_native(so: Optional[str] = None):` | "Load the compiled extension directly, bypassing the shadowing package." |
| 9 | 224–241 | function | `def require_native():` | "Return the loaded native module, honouring ``MEMDIO_PARITY_REQUIRE``." |
| 10 | 246–253 | function | `def python_reference():` | "Import the pure-Python reference package ``memdio_rs`` explicitly." |
| 11 | 256–260 | function | `def binary_encoder_class():` | "Return the production ``BinaryEncoder`` consumer (``memdio/core/encoder.py``)." |
| 12 | 263–271 | function | `def multichannel_encoder_class():` | "Return the production MC3M encoder (``memdio/core/multichannel.py``)." |
| 13 | 282–288 | function | `def assert_finite(signal) -> None:` | "Assert every sample is finite (no NaN/Inf). Structural, not a tolerance." |
| 14 | 291–297 | function | `def assert_segment_multiple(signal, segment_length: int) -> None:` | "Assert the signal length is an exact multiple of the slot segment length." |
| 15 | 300–313 | function | `def assert_normalized_peak(signal) -> None:` | "Assert the documented normalization invariant: peak == 1, or all zeros." |

Grouping by role:

- **Public gate/locator API (8):** `parity_required`, `find_extension`, `load_native`,
  `require_native`, `python_reference`, `binary_encoder_class`, `multichannel_encoder_class`
  (7 functions) plus the public exception `NativeExtensionRequired` (1 class).
- **Private locator machinery (4):** `_compatible_extension_suffixes`, `_is_compatible_extension`,
  `_iter_active_interpreter_search_dirs`, `_iter_candidates`.
- **Signal-invariant assertions (3):** `assert_finite`, `assert_segment_multiple`,
  `assert_normalized_peak` (under the banner comment at `:274–279`).

All 15 definitions are module-level and undecorated; no `async def`; no `if TYPE_CHECKING`
indirection around them.

## 4. Module-level data and imports

| Name | Line | Value / note |
|---|---:|---|
| `NEW_EXT_PKG` | 44 | `"memdio_rs_native"` — the only artifact name the locator targets (no fallback to the stale `memdio_rs` .so) |
| `REQUIRED_ATTRS` | 49 | `("dsp_encode_py", "dsp_decode_py")` |
| `CODEC_ATTRS` | 50–64 | tuple of codec surface attributes (`HEADER_MAGIC`, `HEADER_SIZE`, `SAMPLE_RATE`, `SEGMENT_LENGTH`, `crc32`, `zlib_compress`, `zlib_decompress`, …) |
| `PARITY_REQUIRE_ENV` | 67 | `"MEMDIO_PARITY_REQUIRE"` |
| `_TRUTHY` | 68 | `("1", "true", "yes", "on")` — shared truthy vocabulary with `MEMDIO_USE_RUST` |
| `_find_extension` | 177 | backward-compatibility alias `= find_extension` (assignment, not a def, so it adds no function to the count) |

Imports: `__future__.annotations`, `importlib`, `importlib.machinery`, `importlib.util`, `os`, `sys`,
`sysconfig`, `pathlib.Path`, `typing.Optional`, `pytest`. The module docstring (`:1–26`) states that
importing it has no side effects — the gate only runs when `require_native()` is called.

## 5. Consumers (live grep)

Four test modules import this shim:

| File | Line | Import |
|---|---:|---|
| `tests/test_parity_native_locator.py` | 7 | `from tests import _parity_native as locator` |
| `tests/test_native_python_byte_parity.py` | 48 | `from tests._parity_native import require_native` |
| `tests/test_codec_parity_matrix.py` | 49 | `from tests._parity_native import require_native` |
| `tests/test_codec_determinism.py` | 17 | `from tests._parity_native import require_native` |

**One docstring discrepancy worth recording (not a defect in the file's function list):** the module
docstring (`:5–6`) names four consumers including `tests/test_loader_pipeline_parity.py`, but the live
`grep -rn '_parity_native' --include='*.py'` finds **no** import of this module in
`tests/test_loader_pipeline_parity.py` — that suite drives the loader through a child interpreter
instead. The docstring's consumer list is therefore one entry wider than the live import graph.

## 6. Corroboration (recorded, not re-executed here)

- `phase5-results/local-evidence.md:259` lists `tests/_parity_native.py` among the **H1** golden
  generator / native-reference deliverables, alongside `memdio-rs/tests/gen_parity_goldens.py`,
  `memdio-rs/tests/parity_goldens.rs`, `memdio-rs/tests/byte_parity.rs` and `tests/parity_vectors/`.
- `plans/phase5-dsp-test-inventory.md:14` states that `tests/_parity_native.py` (H1) "mirrors the
  locator/fixture logic but owns no tests" — consistent with the live 0 `test_*` functions here.
- `plans/phase5-ci-workflow-audit.md:254,283` cites `tests/_parity_native.py:84-107` for the
  active-interpreter installed-package search — that range is inside
  `_compatible_extension_suffixes` (84–108), matching this listing.
- Three byte-identical snapshot copies (12,626 B / `01aacb2c…9baaa`) mean the size/hash and the
  listing above would be the same from any preserved copy.

## 7. Notes and limits

- **Function count = 14 top-level functions**, plus **1 top-level class** (with no methods). Including
  the class, the file has 15 top-level definitions; a "test function" count for this file is **0**,
  because nothing here is named `test_*` and pytest collects this module only as an import dependency.
- Counting method: `grep -n '^\(def \|class \|async def \)'` → 15 matches at lines 71, 79, 84, 111,
  117, 138, 156, 180, 224, 246, 256, 263, 282, 291, 300; `ast.parse` → 14 `FunctionDef` + 1
  `ClassDef` at module level, 0 nested functions, 0 decorators, 0 `async def`. The alias at `:177`
  (`_find_extension = find_extension`) is an assignment and is deliberately not counted as a
  definition.
- The module is internal (underscore-prefixed filename) and intentionally has **no fallback** to the
  pre-rename `memdio_rs` .so, per its docstring; that is a design statement of the file, recorded
  here without re-testing the gate.
- No `pytest`, no import, no build: the file's runtime behaviour was not exercised, so nothing here
  asserts that the locator works, only what the file contains.

## 8. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `sed`, `grep`, `find`, `git ls-files`, `git status`, `git log`,
and an in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:37:46Z; values are capture-time.*