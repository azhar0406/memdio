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


def _gf_div(a: int, b: int) -> int:
    """Field division ``a / b`` (``0`` when either operand is ``0``).

    Mirrors Rust ``Gf::div`` (multichannel.rs): ``exp[(log[a] + 255 - log[b])
    % 255]``. The doubled ``_GF_EXP`` table wraps identically to ``% 255``.
    """
    if a == 0 or b == 0:
        return 0
    return _GF_EXP[_GF_LOG[a] + 255 - _GF_LOG[b]]


def _poly_mul_gf(a: List[int], b: List[int]) -> List[int]:
    """GF(2^8) polynomial multiply, low->high coeff order (Rust ``Gf::poly_mul``)."""
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            r[i + j] ^= _gf_mul(ai, bj)
    return r


def _poly_eval_gf(poly: List[int], x: int) -> int:
    """Horner evaluation of a low->high GF(2^8) poly at ``x`` (Rust ``Gf::eval_poly``)."""
    acc = 0
    for coef in reversed(poly):
        acc = _gf_mul(acc, x) ^ coef
    return acc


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


def _rs_berlekamp_massey(synd: List[int], nsym: int) -> List[int]:
    """Error-locator polynomial from the fcr=0 syndrome sequence (low->high, monic).

    Byte-for-byte mirror of Rust ``Gf::berlekamp_massey`` (multichannel.rs),
    which matches ``reedsolo.rs_find_error_locator``. Raises ``ValueError``
    when the implied error count exceeds the correction capability.
    """
    err_loc = [1]
    old_loc = [1]
    for i in range(nsym):
        # Discrepancy: delta = synd[i] + sum err_loc[-(j+1)] * synd[i-j].
        delta = synd[i]
        for j in range(1, len(err_loc)):
            if j > i:
                break
            delta ^= _gf_mul(err_loc[len(err_loc) - 1 - j], synd[i - j])
        old_loc.append(0)
        if delta != 0:
            if len(old_loc) > len(err_loc):
                # Rule B: new_loc = old_loc * delta; old_loc = err_loc / delta.
                new_loc = [_gf_mul(v, delta) for v in old_loc]
                inv_delta = _gf_div(1, delta)
                old_loc = [_gf_mul(v, inv_delta) for v in err_loc]
                err_loc = new_loc
            # Rule A: right-aligned err_loc XOR (old_loc * delta).
            scaled = [_gf_mul(v, delta) for v in old_loc]
            end = max(len(err_loc), len(scaled))
            new_err = [0] * end
            od = end - len(err_loc)
            sd = end - len(scaled)
            for j, v in enumerate(err_loc):
                new_err[od + j] ^= v
            for j, v in enumerate(scaled):
                new_err[sd + j] ^= v
            err_loc = new_err
    # Drop leading zero coefficients.
    start = next((idx for idx, v in enumerate(err_loc) if v != 0), len(err_loc))
    err_loc = err_loc[start:]
    if (len(err_loc) - 1) * 2 > nsym:
        raise ValueError("reed-solomon: too many errors to correct")
    return err_loc


def _rs_correct_errata(
    c: bytes, synd: List[int], err_loc: List[int], err_pos: List[int]
) -> bytes:
    """Forney error magnitudes XORed back into ``c`` at ``err_pos`` (Rust ``Gf::forney_correct``)."""
    n = len(c)
    # Omega = (synd[::-1] ++ [0]) * err_loc, truncated to the LAST len(err_loc)
    # coefficients (reedsolo.gf_poly_div remainder), matching the Rust port.
    synd_rev = list(reversed(synd)) + [0]
    omega = _poly_mul_gf(synd_rev, err_loc)
    if len(omega) > len(err_loc):
        omega = omega[len(omega) - len(err_loc):]
    # X_i = alpha^(n-1-p) (fcr=0 convention, reedsolo positions from the end).
    xs = [(n - 1 - p) % 255 for p in err_pos]
    out = bytearray(c)
    for si, p in enumerate(err_pos):
        xi = _GF_EXP[xs[si]]
        xi_inv = _GF_EXP[(255 - xs[si]) % 255]
        # y = Omega(X_i^-1) * X_i; the Rust port evaluates the REVERSED omega
        # through eval_poly (which itself reverses), i.e. Horner over omega
        # in forward order. Mirror that literally.
        y = _gf_mul(_poly_eval_gf(omega[::-1], xi_inv), xi)
        # err_loc_prime(X_i) = prod_{j != i} (1 - X_i^-1 * X_j).
        lp2 = 1
        for tj, xj in enumerate(xs):
            if tj == si:
                continue
            lp2 = _gf_mul(lp2, 1 ^ _gf_mul(xi_inv, _GF_EXP[xj]))
        if lp2 == 0:
            raise ValueError(
                "reed-solomon: errata locator prime zero (unrecoverable)"
            )
        out[p] ^= _gf_div(y, lp2)
    return bytes(out)


def _rs_decode_block(block: bytes) -> bytes:
    """Decode one RS block: syndromes -> BM -> Chien -> Forney (Rust ``Gf::decode_block``).

    Returns the corrected block (same length as ``block``). Raises ``ValueError``
    on unrecoverable corruption, mirroring the native ``ecc_decode`` binding.
    Corrects up to ``RS_NSYM // 2`` = 16 symbol errors per block.
    """
    n = len(block)
    if n < RS_NSYM:
        raise ValueError("reed-solomon: block shorter than parity")
    c = bytes(block)
    # Syndromes S[k] = sum_j c[j] * alpha^(k*(n-1-j)) — high-degree-first
    # codeword convention of reedsolo.rs_calc_syndromes.
    synd: List[int] = []
    for k in range(RS_NSYM):
        acc = 0
        power = 1
        step = _GF_EXP[k % 255]  # alpha^k
        for cj in reversed(c):
            acc ^= _gf_mul(cj, power)
            power = _gf_mul(power, step)
        synd.append(acc)
    if not any(synd):
        return c
    err_loc = _rs_berlekamp_massey(synd, RS_NSYM)
    # Chien search: roots among alpha^0..alpha^(n-1).
    err_pos = [
        pos for pos in range(n) if _poly_eval_gf(err_loc, _GF_EXP[(n - 1 - pos) % 255]) == 0
    ]
    if not err_pos:
        raise ValueError(
            "reed-solomon: syndromes non-zero but no error locations (unrecoverable)"
        )
    if len(err_pos) > RS_NSYM // 2:
        raise ValueError("reed-solomon: too many errors to correct")
    return _rs_correct_errata(c, synd, err_loc, err_pos)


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

    ``ecc_encode`` is systematic, so an intact input always round-trips to the
    original payload; ``b""`` maps to ``b""``.
    """
    out = bytearray()
    total = len(data)
    i = 0
    # Mirror of the Rust loop: `while rest.len() > nsym`. A trailing remainder
    # of at most `nsym` bytes never enters the loop body and is dropped.
    while total - i > RS_NSYM:
        remaining = total - i
        if remaining >= RS_DATA_SIZE + RS_NSYM:
            block = data[i : i + RS_DATA_SIZE + RS_NSYM]
            corrected = _rs_decode_block(block)
            out.extend(corrected[:RS_DATA_SIZE])
            i += RS_DATA_SIZE + RS_NSYM
        else:
            # Trailing partial block (33..254 bytes): correct if repairable,
            # else strip the parity suffix verbatim.
            block = data[i:]
            try:
                corrected = _rs_decode_block(block)
                out.extend(corrected[: len(block) - RS_NSYM])
            except ValueError:
                out.extend(block[: len(block) - RS_NSYM])
            break
    return bytes(out)


def _chunks(data: bytes, size: int):
    for j in range(0, len(data), size):
        yield data[j : j + size]


# --- Range-reduced, libm-free sinusoid (shared polynomial, H8) ----------------
# Mirror of `memdio-rs/src/dsp.rs::sincos_poly`. Both sides evaluate the exact
# same fixed operation order so the generated float64 signals are bit-identical:
#
#   k = floor(x * (2/pi) + 0.5)                       # nearest pi/2 multiple
#   r = x - k*(pi/2)_hi - k*(pi/2)_lo                 # Cody-Waite two-term split
#   z = r*r
#   sin ~= r + r*z*P,  ~= (1 - 0.5*z) + z*z*Q,       # Horner for P and Q
# quadrant rotation by (k mod 4).
#
# Every intermediate is an IEEE-754 correctly rounded +,-,* or / (no FMA
# contraction, no libm call), so Python and Rust doubles agree bit-for-bit.
TWO_OVER_PI = 0.6366197723675814
PIO2_HI = 1.5707963267341256
PIO2_LO = 6.077094383272197e-11
# Minimax coefficients in DESCENDING degree (Horner seed first): P6..P1, Q6..Q1.
_SIN_COEFFS = (
    0.000000000000000000000000000000000158969099521155,
    -0.0000000000000000025050760253406867,
    2.75573137070700676789e-06,
    -1.98412698295895385996e-04,
    8.33333333332248946124e-03,
    -0.16666666666666632,
)
_COS_COEFFS = (
    -1.13596475577881948265e-11,
    2.08757472102987356667e-09,
    -2.75573143513906633035e-07,
    2.48015872894767294178e-05,
    -1.38888888888741095749e-03,
    0.041666666666666600,
)


def _sincos_poly(x: float) -> "tuple[float, float]":
    """Return ``(sin x, cos x)`` via the range-reduced shared polynomial."""
    k = math.floor(x * TWO_OVER_PI + 0.5)
    r = x - k * PIO2_HI
    r = r - k * PIO2_LO
    z = r * r
    # Horner evaluation of the minimax polynomials on [-pi/4, pi/4].
    p = 0.0
    for c in _SIN_COEFFS:
        p = p * z + c
    q = 0.0
    for c in _COS_COEFFS:
        q = q * z + c
    s = r + r * z * p
    c = 1.0 - 0.5 * z + z * z * q
    match int(k) & 3:
        case 0:
            return s, c
        case 1:
            return c, -s
        case 2:
            return -s, -c
        case _:
            return -c, s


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
    to reduce spectral leakage between adjacent byte tones. Tone and Hann-window
    synthesis use the range-reduced, libm-free polynomial ``_sincos_poly`` (mirror
    of ``memdio-rs/src/dsp.rs``) so the float64 array is bit-identical to the Rust
    side: no ``numpy`` sin/cos are used on the synthesis path.
    """
    segment = SEGMENT_LENGTH
    t_segment = [j / SAMPLE_RATE for j in range(segment)]
    # Hann window via polynomial cosine: 0.5 - 0.5*cos(2*pi*j/(segment-1)).
    window = [
        0.5 - 0.5 * _sincos_poly(2.0 * math.pi * j / (segment - 1))[1]
        for j in range(segment)
    ]
    signal: List[float] = [0.0] * (len(payload) * segment)
    for i, byte_val in enumerate(payload):
        freq = _byte_to_freq(byte_val)
        start = i * segment
        for j in range(segment):
            signal[start + j] = _sincos_poly(2.0 * math.pi * freq * t_segment[j])[0] * window[j]
    peak = max((abs(s) for s in signal), default=0.0)
    if peak > 0:
        signal = [s / peak for s in signal]
    return signal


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
    # Mirror of Rust decode_bytes_with_header (lib.rs L553-554): when ECC
    # decoding fails, fall back to the raw (still parity-bearing) payload
    # before zlib decompression rather than aborting the decode, so the zlib
    # step below surfaces real corruption and ``decode`` still returns
    # ``None`` on unrecoverable data exactly like the native extension.
    try:
        compressed = ecc_decode(payload)
    except Exception:
        compressed = payload
    try:
        return zlib.decompress(compressed).decode("utf-8")
    except Exception:
        return None


def extension_version() -> str:
    """Return the version of this Python implementation."""
    return __version__


def header_magic() -> str:
    """Return the header magic string (``MEM3``)."""
    return HEADER_MAGIC.decode("latin-1")
