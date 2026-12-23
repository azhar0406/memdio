"""Optional compiled ``memdio_rs`` extension with a pure-Python fallback.

This module is the import point for memdio's Rust-accelerated codecs when it is
imported directly. It implements the ``MEMDIO_USE_RUST=1`` opt-in from the
Phase 0 plan:

* If the compiled extension (``memdio_rs_native``) is importable AND it
  actually loads and exposes the expected attributes, it is used.
* Otherwise — including when ``MEMDIO_USE_RUST`` is unset — it falls back to
  the bundled pure-Python implementation in ``memdio_rs`` (same API), so every
  code path keeps working regardless of whether the extension built.

NOTE: this loader is **not wired into memdio's codec path yet** — no
application code (the `memdio` CLI, REST API, MCP server or `StorageManager`)
imports it, so the ``MEMDIO_USE_RUST=1`` opt-in currently has no effect on the
shipped ``memdio encode`` / ``memdio decode`` path, which always uses the
pure-Python codec. It is correct only when imported directly (tests, benchmark
harness).

The compiled extension is opt-in on purpose: memdio core must remain fully
functional (and its public API / database format unchanged) when the native
extension is unavailable, which the task requires explicitly.
"""

from __future__ import annotations

import importlib
import os
import sys
from typing import Optional

# Prefer the compiled extension only when the user opts in.
_USE_RUST = os.environ.get("MEMDIO_USE_RUST", "").strip().lower() in ("1", "true", "yes", "on")

_FALLBACK_REASON: Optional[str] = None

# Set True only when the compiled module itself imported cleanly (see below).
# Used to warn exactly when the opt-in was requested but the extension is
# absent — a self-check failure on an installed extension stays silent.
_NATIVE_PRESENT = False


def _codec_selfcheck(encode, decode) -> "tuple[bool, Optional[str]]":
    """Round-trip a couple of known strings before trusting a native codec.

    A compiled extension is never activated on the strength of a successful
    ``import`` alone. The Phase-0 Rust codec is not verified against the
    reference implementation, so a wrong-but-importable extension must fall back
    to Python rather than silently corrupting stored memories.
    """
    samples = ("memdio rust selfcheck", "café ☕ 123")
    for sample in samples:
        try:
            decoded = decode(encode(sample))
        except Exception as exc:  # noqa: BLE001 - any failure means "not trusted"
            return False, f"codec self-check raised {type(exc).__name__}: {exc}"
        if decoded != sample:
            return False, "codec self-check produced a mismatched round-trip"
    return True, None


try:  # compiled extension (PyO3/maturin)
    # The native extension lives under its OWN top-level package,
    # ``memdio_rs_native``, deliberately distinct from the pure-Python
    # ``memdio_rs`` fallback package. Keeping them in separate namespaces
    # means a native install can never clobber or shadow the fallback: when
    # the extension is absent the ``memdio_rs`` package (with its own
    # ``__init__.py`` fallback) resolves normally, and when present the two
    # coexist without a name collision.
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

    _NATIVE_PRESENT = True

    if not _USE_RUST:
        # The user did not opt in: fall through to the pure-Python package so the
        # compiled module is never activated unless explicitly requested.
        raise ImportError("opt-in disabled (MEMDIO_USE_RUST not set)")

    _ok, _why = _codec_selfcheck(encode, decode)
    if not _ok:
        _FALLBACK_REASON = _why
        raise ImportError(f"compiled extension failed self-check: {_why}")

    _MODE = "rust"
except Exception as _exc:  # compiled extension missing, failed to load, or not opted in
    if _FALLBACK_REASON is None:
        _FALLBACK_REASON = str(_exc)
    if _USE_RUST and not _NATIVE_PRESENT:
        # One line per process (this module body runs once per import): the
        # user asked for the Rust codec, the extension is not installed, so
        # the pure-Python fallback below takes over. Behaviour is unchanged.
        sys.stderr.write(
            "memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed;"
            " using pure Python (the opt-in is NOT wired into memdio's codec path yet)\n"
        )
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

    _MODE = "python-fallback"


def using_rust() -> bool:
    """Return ``True`` when the compiled extension is active."""
    return _MODE == "rust"


def backend() -> str:
    """Return the active backend identifier: ``rust`` or ``python-fallback``."""
    return _MODE


def fallback_reason() -> Optional[str]:
    """Return why the Python fallback is active (``None`` when Rust is active)."""
    return None if _MODE == "rust" else _FALLBACK_REASON
