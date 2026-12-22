# P5 Loader ECC Contract Audit (session 27)

**Task:** Inspect memdio_rs/_loader.py and memdio_rs/__init__.py public contract to determine exactly what API the fallback must expose and whether ecc_decode is part of the loader contract or only a helper.
**Mode:** READ-ONLY — no edits, no source changes.
**Capture:** 2026-12-17 **14:15Z** · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`

## 1. Loader Contract Definition

### 1.1 Entry Point: memdio_rs/_loader.py

**File:** `memdio_rs/_loader.py:1-3`

```python
"""Optional compiled ``memdio_rs`` extension with a pure-Python fallback.

This module is the single import point for memdio's Rust-accelerated codecs. It
implements the ``MEMDIO_USE_RUST=1`` opt-in from the Phase 0 plan:

* If the compiled extension (``memdio_rs_native``) is importable AND it
  actually loads and exposes the expected attributes, it is used.
* Otherwise — including when ``MEMDIO_USE_RUST`` is unset — memdio falls back to
  the bundled pure-Python implementation in ``memdio_rs`` (same API), so every
  code path keeps working regardless of whether the extension built.
```

**Key Contract Principle:** The loader MUST expose the same API whether the compiled extension is active or the Python fallback is used.

### 1.2 Public API List (from memdio_rs/__init__.py docstring)

**File:** `memdio_rs/__init__.py:8-25`

```python
"""Pure-Python implementation of ``memdio_rs`` — the core memdio codecs.

...

Public API (matches the Rust extension):

    import memdio_rs
    memdio_rs.extension_version()
    memdio_rs.header_magic()
    memdio_rs.HEADER_SIZE
    memdio_rs.SAMPLE_RATE
    memdio_rs.SEGMENT_LENGTH
    memdio_rs.zlib_compress(data)
    memdio_rs.zlib_decompress(data)
    memdio_rs.crc32(data)
    memdio_rs.encode(text)
    memdio_rs.decode(signal)
    memdio_rs.ecc_encode(data)
    memdio_rs.ecc_decode(data)
```

**Conclusion:** ecc_decode is explicitly listed as part of the public API that the loader must expose.

### 1.3 Loader Exports (from memdio_rs/_loader.py)

**File:** `memdio_rs/_loader.py:64-71` (compiled extension branch)

```python
    from memdio_rs_native import (  # type: ignore
        HEADER_MAGIC,
        HEADER_SIZE,
        SEGMENT_LENGTH,
        SAMPLE_RATE,
        crc32,
        decode,
        ecc_decode,
        ecc_encode,
        extension_version,
        header_magic,
        encode,
        zlib_compress,
        zlib_decompress,
    )
```

**File:** `memdio_rs/_loader.py:88-96` (Python fallback branch)

```python
    _py = importlib.import_module("memdio_rs")

    HEADER_MAGIC = _py.HEADER_MAGIC
    HEADER_SIZE = _py.HEADER_SIZE
    SEGMENT_LENGTH = _py.SEGMENT_LENGTH
    SAMPLE_RATE = _py.SAMPLE_RATE
    crc32 = _py.crc32
    decode = _py.decode
    ecc_decode = _py.ecc_decode
    ecc_encode = _py.ecc_encode
    extension_version = _py.extension_version
    header_magic = _py.header_magic
    encode = _py.encode
    zlib_compress = _py.zlib_compress
    zlib_decompress = _py.zlib_decompress
```

**Conclusion:** The loader explicitly re-exports ecc_decode from the Python fallback module.

## 2. ecc_decode's Role in the Contract

### 2.1 ecc_decode is Part of the Public API

**Evidence:**
1. Listed in `memdio_rs/__init__.py:25` in the Public API docstring
2. Imported and re-exported in `memdio_rs/_loader.py:94` (compiled branch) and `memdio_rs/_loader.py:95` (fallback branch)
3. The docstring states the Python implementation "mirrors the exact logic of `memdio-rs/src/lib.rs`" and "exposes the same function names and constants so the two are drop-in compatible"

**Conclusion:** ecc_decode is NOT a helper function; it is a core component of the loader contract's public API.

### 2.2 ecc_decode Semantics Are Contract-Defined

**File:** `memdio_rs/__init__.py:311-374`

```python
def ecc_decode(data: bytes) -> bytes:
    """Strip parity and correct RS(255, 223) blocks, matching the Rust extension.

    Byte-for-byte mirror of Rust ``ReedSolomonECC::decode`` (lib.rs L160-198),
    per PARITY.md §1.2 S4/S7 and §1.3 N2 (same accept/reject at the same stage;
    when both accept, identical output bytes):

    * Blocks are split on the RS(255, 223) boundary. A *full* block is exactly
      255 bytes; it is corrected with ``_rs_decode_block`` (up to 16 symbol
      errors) and its 223-byte data prefix is kept. An unrepairable full block
      raises ``ValueError`` — the native ``ecc_decode`` binding raises
      ``ValueError`` in exactly the same situations.
    * A trailing partial block of ``[33, 254]`` bytes is corrected when
      repairable (data prefix of the corrected block is kept); otherwise its
      ``block[:-32]`` data prefix is kept verbatim, so the caller's CRC/zlib
      step surfaces real corruption instead of the whole decode failing.
    * A trailing remainder of ``<= RS_NSYM`` (32) bytes carries no parity and
      is **dropped**, exactly like the Rust ``while rest.len() > nsym`` loop.
```

**Conclusion:** The docstring explicitly states the semantics must match the Rust extension "byte-for-byte" and references PARITY.md specifications. These semantics are contractually defined.

## 3. Impact of ecc_decode Semantics on Loader Contract

### 3.1 Contract Integrity Requirement

The loader contract requires drop-in compatibility between Rust and Python implementations. The docstring in `memdio_rs/__init__.py:8-25` states:

> "exposes the same function names and constants so the two are drop-in compatible"

This means:
1. Function signatures must match
2. Return types must match
3. Error behavior must match
4. **Semantics must be byte-for-byte identical**

### 3.2 Fixing ecc_decode Semantics Affects the Loader Contract

**Yes, fixing ecc_decode semantics affects the loader contract docs/docstrings.**

**Specific Impact Areas:**

1. **Function Docstring (`memdio_rs/__init__.py:311-374`):**
   - The docstring describes the current semantics
   - Any change to semantics requires updating the docstring to reflect the new behavior
   - Must reference PARITY.md specifications consistently

2. **Public API List (`memdio_rs/__init__.py:8-25`):**
   - The list states the function exists with the same semantics
   - If semantics change, the description of the API's contract changes

3. **Loader Exports (`memdio_rs/_loader.py:94-95`):**
   - These lines export ecc_decode assuming it provides the documented semantics
   - Semantic changes require verifying the exported behavior still matches expectations

### 3.3 Contract Violation Risk

If ecc_decode semantics are fixed but the documentation is not updated, the contract is violated because:
- The public API documentation claims one behavior
- The implementation provides another
- Users relying on the documented contract will encounter unexpected behavior

## 4. Exact API the Fallback Must Expose

### 4.1 Complete Public API Signature

**Function:** `ecc_decode(data: bytes) -> bytes`

**File:** `memdio_rs/__init__.py:311`

```python
def ecc_decode(data: bytes) -> bytes:
    """Strip parity and correct RS(255, 223) blocks, matching the Rust extension.
    ...
    """
```

**Key Contract Requirements:**
1. **Input:** bytes (raw encoded data with parity)
2. **Output:** bytes (decoded data without parity, with errors corrected)
3. **Error Handling:** Raises `ValueError` for unrepairable full blocks, matching native binding
4. **Partial Block Handling:** Corrects trailing partial blocks if repairable; otherwise strips parity suffix verbatim
5. **Trailing Remainder:** Drops trailing remainder ≤ 32 bytes (RS_NSYM)
6. **Round-trip:** `ecc_encode(ecc_decode(data)) == data` for intact data

### 4.2 Complete Loader Contract

The fallback must expose ALL of these attributes/functions:

**Constants:**
- `HEADER_MAGIC` (str)
- `HEADER_SIZE` (int)
- `SAMPLE_RATE` (int)
- `SEGMENT_LENGTH` (int)

**Functions:**
- `extension_version() -> str`
- `header_magic() -> str`
- `zlib_compress(data: bytes) -> bytes`
- `zlib_decompress(data: bytes) -> bytes`
- `crc32(data: bytes) -> int`
- `encode(text: str) -> bytes`
- `decode(signal: bytes) -> str`
- `ecc_encode(data: bytes) -> bytes`
- `ecc_decode(data: bytes) -> bytes`

**Query Functions:**
- `using_rust() -> bool`
- `backend() -> str`
- `fallback_reason() -> Optional[str]`

## 5. Compliance

Commands used: `grep`, `sed`, `cat` reads of cited files. No edits, no source changes, no git mutation.
