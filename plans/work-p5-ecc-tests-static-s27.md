# P5 ECC test static check — `tests/test_ecc_decode_contract.py` (s27, read-only)

**Mode:** read-only static audit. No source, test or evidence edit; no Git mutation. `py_compile`
and a pytest collection/run were executed in `.venv` (no repo writes; the compiled-cache artifact
was removed after the check). This report is the only write.

## 1. File identity

| Property | Value |
|---|---|
| Path | `tests/test_ecc_decode_contract.py` |
| Size | 11,579 B |
| Lines | 293 |
| SHA-256 | `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd` |
| Git state | untracked (`??`), new file — not yet committed |
| mtime | 2026-12-18 09:09 UTC |

## 2. Conventions verified

**Gating — conforms.**
- Imports `from tests._parity_native import require_native` (`:33`) — the same helper used by
  `tests/test_native_python_byte_parity.py:48,131`.
- `@pytest.fixture()` `native` returns `require_native()` (`:43-45`), matching the reference
  pattern (`test_native_python_byte_parity.py:130-131`).
- `tests/_parity_native.py` semantics (R5 gate, `:15-19`, `:224-243`): with
  `MEMDIO_PARITY_REQUIRE` set, an absent/broken extension **raises** `NativeExtensionRequired`
  (hard fail); without it, `pytest.skip` (`:241`). The file under test inherits this by using
  the fixture for all native comparisons.
- reedsolo comparisons self-skip via `pytest.importorskip` (`:118`, `:130`) — same idiom as the
  native-parity suite.
- `import memdio_rs` at `:32` (fallback module import), consistent with
  `test_codec_parity_matrix.py:36` and `test_native_python_byte_parity.py:38`.

**No tolerance — conforms.**
- Zero matches for `pytest.approx`, `max_diff`, `1e-` digit patterns, or `abs(...) <`
  (`grep -E 'pytest\.approx|max_diff|1e-|abs\(.*\)\s*<'` → none).
- All comparisons are exact `==` on bytes/ints/exceptions; corruption checks use the decoded
  byte contract, not float tolerance.

**Non-ASCII — conforms, minor.**
- **6 non-ASCII bytes total: two em dashes (`—`, U+2014)** at `:18` (docstring "require_native()` —") and
  `:62` (docstring "…`('ValueError',)` — N2 pins class"). No emojis, no other non-ASCII.
- This matches the repository's own convention: the reference files contain the same character
  (`tests/_parity_native.py`: 22 non-ASCII bytes, 4 em dashes; `test_native_python_byte_parity.py`:
  89 non-ASCII bytes, 12 em dashes). No CR bytes, no tabs in any of the three files.

## 3. Imports (exact)

```
:23  from __future__ import annotations
:25  import random
:26  import struct
:27  import string
:28  import zlib
:30  import pytest
:32  import memdio_rs
:33  from tests._parity_native import require_native
```

Plus `pytest.importorskip("reedsolo")` inline at `:118` and `:130`. Constants: `NSYM = memdio_rs.RS_NSYM`
(32, `memdio_rs/__init__.py:57`), `K = memdio_rs.RS_DATA_SIZE` (223, `:56`), `BLOCK = 255`.

## 4. Test count

- 12 top-level `def test_*` functions (`grep -cE '^\s*def test_'` → 12).
- With parametrization: **42 tests collected** (`pytest --collect-only`), of which the round-trip
  ladder contributes 16 (`ROUNDTRIP_LENGTHS`, `:36`) and corruption matrices the rest.
- Live run: **42 passed in 5.23s** (`.venv/bin/python -m pytest tests/test_ecc_decode_contract.py -q`).
  (The run was execution, not a repo edit; reported here because collection alone cannot confirm
  gating behavior. One unrelated `pytest-asyncio` deprecation warning appeared.)

## 5. py_compile

```
.venv/bin/python -m py_compile tests/test_ecc_decode_contract.py
→ rc 0 (no output)
```
The resulting `tests/__pycache__/test_ecc_decode_contract.cpython-311.pyc` was removed after the
check (`ls` confirms absence), leaving the tree as found.

## 6. Findings summary

| Check | Result |
|---|---|
| `require_native` via `tests/_parity_native` | **PASS** (`:33`, `:43-45`) |
| `MEMDIO_PARITY_REQUIRE` hard-fail/skip semantics | **PASS** (inherited from `_parity_native.py:224-243`) |
| reedsolo `importorskip` for optional comparisons | **PASS** (`:118`, `:130`) |
| No `pytest.approx` / tolerance assertions | **PASS** (0 matches) |
| No emojis | **PASS** |
| Non-ASCII | **PASS with note** — 6 bytes = 2 em dashes, consistent with the reference files' own usage |
| No CR / tabs | **PASS** (0 / 0) |
| `py_compile` | **PASS** (rc 0) |
| Collection / run | 42 collected, 42 passed |

**Verdict: conforms.** The only observation is the two em dashes, which match existing
repository test-file style and are docstring-only.
