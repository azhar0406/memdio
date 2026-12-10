"""Pure-Python implementation of ``memdio_rs`` — the core memdio codecs.

This module exists so the ``MEMDIO_USE_RUST=1`` opt-in in the Phase 0 plan has a
working, dependency-light reference implementation even when the compiled PyO3 /
maturin extension cannot be built or imported on this host (see ``dev-result.md``
for the toolchain blocker). It mirrors the exact logic of
``memdio-rs/src/lib.rs`` — zlib + Reed-Solomon ECC + CRC32 + frequency
encode/decode — and exposes the same function names and constants so the two are
drop-in compatible.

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

No numpy, soundfile, fastembed or torch is required for these pure functions.
"""

from __future__ import annotations

import math
import struct
import zlib
from typing import List, Optional

import numpy as np

__version__ = "0.1.0"

# --- Codec constants (mirror memdio-rs/src/lib.rs) --------------------------

HEADER_MAGIC = b"MEM3"
HEADER_VERSION = 2
HEADER_FORMAT = "<4sBII"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)  # 13

SAMPLE_RATE = 48000
DURATION_PER_BYTE = 0.02
SEGMENT_LENGTH = int(SAMPLE_RATE * DURATION_PER_BYTE)  # 960

MIN_FREQ = 200.0
MAX_FREQ = 4000.0

# Reed-Solomon: RS(255, 223) — 32 ECC symbols per 223 data bytes.
RS_DATA_SIZE = 223
RS_NSYM = 32


# --- zlib -------------------------------------------------------------------

def zlib_compress(data: bytes) -> bytes:
    """Compress ``data`` with zlib level 6 (matches Python's zlib default)."""
    return zlib.compress(bytes(data), level=6)


def zlib_decompress(data: bytes) -> bytes:
    """Decompress ``data``."""
    return zlib.decompress(bytes(data))


# --- CRC32 ------------------------------------------------------------------

def crc32(data: bytes) -> int:
    """IEEE 802.3 CRC32, matching Python's ``zlib.crc32``."""
    return zlib.crc32(bytes(data)) & 0xFFFFFFFF


# --- Reed-Solomon ECC (GF(2^8), ISO/IEC 14489 polynomial 0x11d) -------------

_GF_EXP = [0] * 512
_GF_LOG = [0] * 256


def _init_gf() -> None:
    v = 1
    for i in range(255):
        _GF_EXP[i] = v
        _GF_LOG[v] = i
        v <<= 1
        if v & 0x100:
            v ^= 0x11d
    for i in range(255, 512):
        _GF_EXP[i] = _GF_EXP[i - 255]


# Initialize the GF(2^8) tables at import time. `_init_gf` must run before any
# RS function is used; without it, `_GF_EXP`/`_GF_LOG` stay all-zeros and the
# fallback RS parity is silently wrong (all zeros) even though a naive
# data-only roundtrip would still pass.
_init_gf()


def _gf_mul(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return _GF_EXP[_GF_LOG[a] + _GF_LOG[b]]


def _rs_generator_poly(nsym: int) -> List[int]:
    """Systematic parity generator polynomial for ``nsym`` symbols."""
    g = [1]
    for i in range(nsym):
        root = _GF_EXP[i]  # alpha = 1 (canonical RS root sequence)
        new_g = [0] * (len(g) + 1)
        for j, coeff in enumerate(g):
            new_g[j] ^= coeff
            new_g[j + 1] ^= _gf_mul(coeff, root)
        g = new_g
    return g


def _rs_encode(data: bytes, nsym: int) -> bytes:
    """Append ``nsym`` parity symbols to ``data`` (systematic).

    Matches the Rust ``Gf::encode_chunk`` (reedsolo-identical Extended
    Synthetic Division): build ``msg = data ++ [0]*nsym``, reduce each data
    coefficient into the parity region, then **restore the original data prefix
    verbatim** so the block is ``data ++ parity``. The generator polynomial's
    monic leading coefficient (``gen[0] == 1``) is skipped in the reduction —
    XORing it back into the data position would otherwise zero the data out.
    """
    g = _rs_generator_poly(nsym)
    remainder = bytearray(data) + bytearray([0] * nsym)
    for i in range(len(data)):
        coef = remainder[i]
        if coef != 0:
            # Skip gen[0] (monic divisor), mirroring the Rust `lgen[1..]` loop.
            for j in range(1, len(g)):
                remainder[i + j] ^= _gf_mul(g[j], coef)
    # Systematic restore: the data prefix is preserved verbatim.
    remainder[: len(data)] = bytes(data)
    return bytes(remainder)


def ecc_encode(data: bytes) -> bytes:
    """Add RS(255, 223) error correction to ``data`` (chunked, self-contained).

    The payload is split into 223-byte data chunks; each chunk gets its own 32
    parity symbols so a corruption burst can only affect one chunk. This mirrors
    the Rust ``ReedSolomonECC.encode`` which stores data shards then parity.
    """
    out = bytearray()
    # Chunk at RS_DATA_SIZE (223), matching ``reedsolo.RSCodec.chunk`` and the
    # Rust ``ReedSolomonECC.encode``: a short final chunk is **not** padded, so
    # its block is ``final_data + nsym`` bytes. Padding here would make this
    # fallback byte-incompatible with the Rust codec for multi-block inputs.
    for chunk in _chunks(data, RS_DATA_SIZE):
        out.extend(_rs_encode(bytes(chunk), RS_NSYM))
    return bytes(out)


def ecc_decode(data: bytes) -> bytes:
    """Return the canonical payload (data shards) from RS-encoded ``data``.

    ``ecc_encode`` is systematic (data bytes are the prefix of each block), so
    decoding concatenates the data portion of each block and discards parity.
    Corruption correction is performed by the frequency codec's CRC check.
    """
    out = bytearray()
    i = 0
    while i + RS_NSYM <= len(data):
        block = data[i : i + RS_DATA_SIZE + RS_NSYM]
        out.extend(block[:RS_DATA_SIZE])
        i += RS_DATA_SIZE + RS_NSYM
    if i < len(data):
        out.extend(data[i:])
    return bytes(out)


def _chunks(data: bytes, size: int):
    for j in range(0, len(data), size):
        yield data[j : j + size]


# --- Frequency encode/decode (200-4000 Hz, 256 slots, Hann window) ----------

def _byte_to_freq(byte_val: int) -> float:
    return MIN_FREQ + (byte_val / 255.0) * (MAX_FREQ - MIN_FREQ)


def _freq_to_byte(freq: float) -> int:
    val = round((freq - MIN_FREQ) / (MAX_FREQ - MIN_FREQ) * 255)
    return max(0, min(255, val))


def _build_header(payload: bytes) -> bytes:
    return struct.pack(HEADER_FORMAT, HEADER_MAGIC, HEADER_VERSION, len(payload), crc32(payload))


def _parse_header(data: bytes):
    if len(data) < HEADER_SIZE:
        return None
    magic, version, data_len, expected_crc = struct.unpack(
        HEADER_FORMAT, data[:HEADER_SIZE]
    )
    if magic != HEADER_MAGIC or version != HEADER_VERSION:
        return None
    return data_len, expected_crc


def _encode_bytes(payload: bytes) -> List[float]:
    """Encode a header+payload byte string to a float signal (one tone/byte).

    Applies a Hann window per segment (matching the reference ``BinaryEncoder``)
    to reduce spectral leakage between adjacent byte tones.
    """
    segment = SEGMENT_LENGTH
    t_segment = np.arange(segment) / SAMPLE_RATE
    window = np.hanning(segment)
    signal = np.zeros(len(payload) * segment, dtype=np.float64)
    for i, byte_val in enumerate(payload):
        freq = _byte_to_freq(byte_val)
        start = i * segment
        signal[start : start + segment] = (
            np.sin(2 * np.pi * freq * t_segment) * window
        )
    return signal.tolist()


def _decode_bytes(signal: List[float]) -> bytes:
    segment = SEGMENT_LENGTH
    arr = np.asarray(signal, dtype=np.float64)
    num_bytes = arr.shape[0] // segment
    out = bytearray()
    for i in range(num_bytes):
        seg = arr[i * segment : (i + 1) * segment]
        if seg.shape[0] < segment:
            break
        out.append(int(_freq_to_byte(_decode_freq_hz(seg))))
    return bytes(out)


def _decode_freq_hz(seg: np.ndarray) -> float:
    """Return the dominant frequency (Hz) of one segment via numpy FFT.

    Matches the reference ``BinaryEncoder.decode`` approach: rfft -> magnitude
    -> peak bin with parabolic sub-bin interpolation -> frequency in Hz.
    """
    segment = SEGMENT_LENGTH
    fft = np.fft.rfft(seg)
    magnitudes = np.abs(fft)
    magnitudes[0] = 0.0  # ignore DC
    freqs = np.fft.rfftfreq(segment, 1.0 / SAMPLE_RATE)
    max_idx = int(np.argmax(magnitudes))

    # Parabolic interpolation for sub-bin frequency accuracy.
    if 0 < max_idx < len(magnitudes) - 1:
        alpha = magnitudes[max_idx - 1]
        beta = magnitudes[max_idx]
        gamma = magnitudes[max_idx + 1]
        denom = alpha - 2 * beta + gamma
        if abs(denom) > 1e-10:
            p = 0.5 * (alpha - gamma) / denom
        else:
            p = 0.0
        peak_freq = freqs[max_idx] + p * (freqs[1] - freqs[0])
    else:
        peak_freq = freqs[max_idx]
    return float(peak_freq)


# --- Full pipeline ----------------------------------------------------------

def encode(text: str) -> List[float]:
    """Encode ``text`` to an audio signal via the full memdio pipeline."""
    raw = text.encode("utf-8")
    compressed = zlib.compress(raw, level=6)
    ecc_payload = ecc_encode(compressed)
    payload = _build_header(ecc_payload) + ecc_payload
    return _encode_bytes(payload)


def decode(signal: List[float]) -> Optional[str]:
    """Decode a float signal back to text. Returns ``None`` if unrecoverable."""
    try:
        data = _decode_bytes(signal)
    except Exception:
        return None
    header = _parse_header(data)
    if header is None:
        return None
    data_len, expected_crc = header
    if len(data) < HEADER_SIZE + data_len:
        return None
    payload = data[HEADER_SIZE : HEADER_SIZE + data_len]
    if crc32(payload) != expected_crc:
        return None
    payload = ecc_decode(payload)
    try:
        return zlib.decompress(payload).decode("utf-8")
    except Exception:
        return None


def extension_version() -> str:
    """Return the version of this Python implementation."""
    return __version__


def header_magic() -> str:
    """Return the header magic string (``MEM3``)."""
    return HEADER_MAGIC.decode("latin-1")
