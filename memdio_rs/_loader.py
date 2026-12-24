"""Optional compiled ``memdio_rs`` extension with a pure-Python fallback.

This module is the import point for memdio's Rust-accelerated codecs when it is
imported directly. It implements the ``MEMDIO_USE_RUST=1`` opt-in from the
Phase 0 plan:

* If the compiled extension (``memdio_rs_native``) is importable AND it
  actually loads and exposes the expected attributes, it is used.
* Otherwise — including when ``MEMDIO_USE_RUST`` is unset — it falls back to
  the bundled pure-Python implementation in ``memdio_rs`` (same API), so every
  code path keeps working regardless of whether the extension built.

Since the P2a wiring (s55 Option A) this loader IS consulted by memdio's
codec path: ``memdio.core.multichannel.MultiChannelEncoder`` imports it at
module-import time **only when the opt-in is set**, and dispatches the MC3M
text<->signal pipeline to the native ``encode_to_signal_py`` /
``decode_from_signal_py`` pair (through ``encode_signal`` / ``decode_signal``
below) when the extension loads, is opted in and passes the MC3M self-check.
Without the opt-in, or after a self-check failure, the production path stays
silent and keeps using the pure-Python codec in ``memdio.core.multichannel``.
With the opt-in set but the compiled extension missing, the fallback is NOT
silent by design: the loader writes exactly ONE warning line to stderr (see
below) before the pure-Python codec takes over. FLAC writing and the storage
schema stay in Python either way. The legacy MEM3 ``encode``/``decode`` exports
below are unchanged and remain the surface used by the benchmark harness and
parity tests.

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


# MC3M (production codec) selection state; filled in below. ``native_encode_signal``
# / ``native_decode_signal`` are the raw native callables ONLY when the MC3M
# backend is active, ``None`` otherwise. ``_MC3M_DSP`` records the fixed native
# DSP geometry ``(sample_rate, segment_length)`` so callers can verify their
# encoder parameters match before dispatching (the native codec hard-codes
# 48 kHz / 960-sample slots).
_MC3M_MODE = "python-fallback"
_MC3M_FALLBACK_REASON: Optional[str] = None
native_encode_signal = None
native_decode_signal = None
_MC3M_DSP: Optional[tuple] = None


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
        DSP_SAMPLE_RATE,
        DSP_SEGMENT_LENGTH,
        decode_from_signal_py,
        encode_to_signal_py,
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

    # MC3M (production codec) self-check: the native text<->signal pair must
    # round-trip both samples through the full pipeline before the production
    # codec dispatches to it. Failure here is a SILENT fallback of the MC3M
    # surface only (memdio.core.multichannel keeps using its pure-Python
    # codec); the legacy MEM3 surface above stays native.
    _ok3, _why3 = _codec_selfcheck(encode_to_signal_py, decode_from_signal_py)
    if _ok3:
        native_encode_signal = encode_to_signal_py
        native_decode_signal = decode_from_signal_py
        _MC3M_DSP = (int(DSP_SAMPLE_RATE), int(DSP_SEGMENT_LENGTH))
        _MC3M_MODE = "rust"
    else:
        _MC3M_FALLBACK_REASON = _why3

    _MODE = "rust"
except Exception as _exc:  # compiled extension missing, failed to load, or not opted in
    if _FALLBACK_REASON is None:
        _FALLBACK_REASON = str(_exc)
    if _MC3M_FALLBACK_REASON is None:
        _MC3M_FALLBACK_REASON = _FALLBACK_REASON
    if _USE_RUST and not _NATIVE_PRESENT:
        # One line per process (this module body runs once per import): the
        # user asked for the Rust codec, the extension is not installed, so
        # the pure-Python fallback below takes over. Behaviour is unchanged.
        sys.stderr.write(
            "memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed;"
            " using pure Python\n"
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


# ---------------------------------------------------------------------------
# MC3M surface (production codec path, s55 Option A)
#
# ``memdio.core.multichannel.MultiChannelEncoder`` consults these when the
# opt-in is set: it dispatches ``encode``/``decode`` to ``encode_signal`` /
# ``decode_signal`` only when ``mc3m_backend() == "rust"`` and its own DSP
# geometry matches ``mc3m_dsp_params()``; otherwise it runs its pure-Python
# codec unchanged.
# ---------------------------------------------------------------------------


def using_rust_mc3m() -> bool:
    """Return ``True`` when the native MC3M text<->signal codec is active."""
    return _MC3M_MODE == "rust"


def mc3m_backend() -> str:
    """Return the MC3M codec backend identifier: ``rust`` or ``python-fallback``."""
    return _MC3M_MODE


def mc3m_fallback_reason() -> Optional[str]:
    """Return why the MC3M codec falls back to Python (``None`` when Rust active)."""
    return None if _MC3M_MODE == "rust" else _MC3M_FALLBACK_REASON


def mc3m_dsp_params() -> Optional[tuple]:
    """Return the native MC3M DSP geometry ``(sample_rate, segment_length)``.

    Non-``None`` only when the native MC3M codec is active; the native codec
    hard-codes this geometry, so callers must match it before dispatching.
    """
    return _MC3M_DSP if _MC3M_MODE == "rust" else None


def encode_signal(text: str):
    """Encode ``text`` to the native MC3M OFDM signal (float64 ``numpy`` array).

    Raises ``RuntimeError`` when the native MC3M codec is not active; check
    ``mc3m_backend()`` first (this is what the production dispatch does).
    """
    if _MC3M_MODE != "rust":
        raise RuntimeError("native MC3M codec is not active (mc3m_backend() != 'rust')")
    import numpy as _np

    return _np.asarray(native_encode_signal(text), dtype=_np.float64)


def decode_signal(signal) -> str:
    """Decode a native MC3M OFDM signal (any float sequence) back to text.

    Raises ``ValueError`` on unrecoverable input (mirroring the Python
    decoder's failure contract). Raises ``RuntimeError`` when the native MC3M
    codec is not active.
    """
    if _MC3M_MODE != "rust":
        raise RuntimeError("native MC3M codec is not active (mc3m_backend() != 'rust')")
    import numpy as _np

    return native_decode_signal(_np.asarray(signal, dtype=_np.float64).reshape(-1).tolist())
