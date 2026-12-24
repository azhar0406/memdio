"""Multi-channel frequency-division encoder — 4x throughput via OFDM.

Instead of encoding one byte per time slot across the full 200-4000Hz range,
we divide the spectrum into 4 non-overlapping channels and encode 4 bytes
simultaneously:

  Channel 0: 200 - 1100 Hz   (64 frequency slots)
  Channel 1: 1200 - 2100 Hz  (64 frequency slots)
  Channel 2: 2200 - 3100 Hz  (64 frequency slots)
  Channel 3: 3200 - 4100 Hz  (64 frequency slots)

Each channel encodes 6 bits (64 values). Four channels = 24 bits = 3 bytes
per time slot. With guard bands between channels to prevent interference.

The data is split into 3-byte chunks, each chunk encoded as 4 simultaneous
tones in a single time slot. This gives ~3x throughput vs single-channel.

Still uses the same zlib + Reed-Solomon + CRC32 header pipeline.
"""

import os
import struct
import zlib

import math

import numpy as np

from memdio.core.encoder import DecodeError, _sincos_poly

HEADER_MAGIC = b"MC3M"  # Multi-Channel memdio
HEADER_VERSION = 3
HEADER_FORMAT = "<4sBII"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

# 4 channels with guard bands
CHANNELS = [
    (200.0, 1100.0),    # Channel 0
    (1200.0, 2100.0),   # Channel 1
    (2200.0, 3100.0),   # Channel 2
    (3200.0, 4100.0),   # Channel 3
]
BITS_PER_CHANNEL = 6  # 64 frequency slots per channel
VALUES_PER_CHANNEL = 2 ** BITS_PER_CHANNEL  # 64
BYTES_PER_SLOT = 3  # 24 bits = 3 bytes per time slot

# ``MEMDIO_USE_RUST`` opt-in for the MC3M codec path (s55 Option A). The
# environment variable is read ONCE, at module import time, with the exact
# same truthy vocabulary as ``memdio_rs._loader`` ("1", "true", "yes", "on").
# When the opt-in is NOT set, memdio never touches ``memdio_rs`` at all —
# no import, no warning, identical behaviour to the pre-opt-in code. When it
# IS set, the loader decides whether the native codec is trusted (extension
# importable + self-checks passed); the loader package itself being absent or
# broken must never break the codec, so any import failure silently keeps the
# pure-Python codec below.
_USE_RUST = os.environ.get("MEMDIO_USE_RUST", "").strip().lower() in ("1", "true", "yes", "on")

_rust_loader = None
if _USE_RUST:
    try:
        from memdio_rs import _loader as _rust_loader  # noqa: F401
    except Exception:  # noqa: BLE001 - optional accelerator, never fatal
        _rust_loader = None


class MultiChannelEncoder:
    """OFDM-style encoder: 4 simultaneous frequency channels, ~3x throughput.

    Encoding: text -> UTF-8 -> zlib -> ECC -> split into 3-byte chunks ->
              each chunk -> 4 tones (one per channel) -> sum -> audio
    Decoding: audio -> FFT per slot -> extract 4 peaks -> reassemble bytes ->
              ECC decode -> zlib decompress -> text
    """

    def __init__(self, sample_rate=48000, duration_per_slot=0.02):
        self.sample_rate = sample_rate
        self.duration_per_slot = duration_per_slot
        self.segment_length = int(sample_rate * duration_per_slot)

    def _val_to_freq(self, val: int, channel: int) -> float:
        """Map a 6-bit value (0-63) to a frequency within a channel."""
        lo, hi = CHANNELS[channel]
        return lo + (val / (VALUES_PER_CHANNEL - 1)) * (hi - lo)

    def _freq_to_val(self, freq: float, channel: int) -> int:
        """Map a frequency back to a 6-bit value."""
        lo, hi = CHANNELS[channel]
        val = round((freq - lo) / (hi - lo) * (VALUES_PER_CHANNEL - 1))
        return max(0, min(VALUES_PER_CHANNEL - 1, val))

    def _prepare_data(self, text: str) -> bytes:
        """Text -> UTF-8 -> zlib -> ECC -> header + payload.

        Reed-Solomon ECC is a **hard requirement** for the MC3M wire format: the
        payload length and CRC are computed over the RS-encoded bytes, and the Rust
        backend always expects an RS-framed payload. Encoding without RS would
        silently produce a *different* wire format (shorter payload, different
        CRC) that the Rust decoder cannot parse ("malformed payload: block
        shorter than parity"). We therefore fail loudly when reedsolo /
        ``memdio.core.ecc`` is unavailable instead of falling back to a zlib-only
        payload, and preserve the original data format.
        """
        raw = text.encode("utf-8")
        compressed = zlib.compress(raw, level=6)

        # Fail loudly if the ECC layer (and its hard dependency `reedsolo`) is
        # unavailable, rather than silently changing the wire format. This keeps
        # Rust<->Python cross-backend interoperability from silently breaking.
        from memdio.core.ecc import ReedSolomonECC  # noqa: F401

        ecc = ReedSolomonECC()
        payload = ecc.encode(compressed)

        crc = zlib.crc32(payload) & 0xFFFFFFFF
        header = struct.pack(HEADER_FORMAT, HEADER_MAGIC, HEADER_VERSION, len(payload), crc)
        return header + payload

    def _extract_data(self, data: bytes) -> str:
        """Header + payload -> verify -> ECC decode -> decompress -> text.

        Wire-format rules enforced here:

        * The payload MUST be Reed-Solomon framed (``reedsolo`` via
          ``memdio.core.ecc``; see ``_prepare_data``). ``reedsolo>=1.7.0`` is a
          declared production dependency, so a correctly installed memdio never
          emits a non-RS payload.
        * **Historical zlib-only blobs** — the exact format the *pre-fix*
          ``_prepare_data`` silently emitted when ``reedsolo`` was missing (valid
          ``MC3M`` header + valid CRC over raw zlib bytes, no RS framing) are an
          **invalid, non-production wire format**. They are deliberately *not*
          silently accepted: the RS decode of a non-RS payload raises
          ``ReedSolomonError`` -> ``DecodeError`` (or a downstream ``zlib.error``
          -> ``DecodeError``). This is a loud, explicit failure, not a silent wrong
          decode. See ``tests/test_reedsolo_dependency.py`` for the regression
          covering this legacy format.
        * A missing ``reedsolo`` import here propagates as ``ImportError`` (loud),
          not a fallback to plain-zlib decode.
        """
        if len(data) < HEADER_SIZE:
            raise ValueError("Data too short for header")

        magic, version, data_len, expected_crc = struct.unpack(
            HEADER_FORMAT, data[:HEADER_SIZE]
        )
        if magic != HEADER_MAGIC:
            raise ValueError(f"Invalid magic: {magic!r}")
        if version != HEADER_VERSION:
            raise ValueError(f"Unsupported version: {version}")

        payload = data[HEADER_SIZE: HEADER_SIZE + data_len]
        if len(payload) != data_len:
            raise ValueError(f"Truncated: expected {data_len}, got {len(payload)}")

        actual_crc = zlib.crc32(payload) & 0xFFFFFFFF
        if actual_crc != expected_crc:
            raise ValueError(f"CRC mismatch: {expected_crc:#010x} vs {actual_crc:#010x}")

        try:
            # reedsolo is a hard dependency of the MC3M wire format (see
            # _prepare_data). Import failing here means we cannot decode an
            # RS-framed blob, so fail loudly instead of treating the payload as
            # plain zlib (which would corrupt silently). The ``ReedSolomonError``
            # branch below is kept for a genuinely corrupt-but-encoded blob.
            from memdio.core.ecc import ReedSolomonECC
            from reedsolo import ReedSolomonError as _RSDecodeError

            ecc = ReedSolomonECC()
            payload = ecc.decode(payload)
        except ImportError:
            # reedsolo / ecc unavailable: cannot decode an RS-framed blob.
            raise
        except _RSDecodeError as e:
            raise DecodeError("unrecoverable/corrupt memory blob") from e

        try:
            return zlib.decompress(payload).decode("utf-8")
        except zlib.error as e:
            raise DecodeError("unrecoverable/corrupt memory blob") from e

    def _bytes_to_slots(self, data: bytes) -> list[tuple[int, int, int, int]]:
        """Split bytes into 3-byte chunks, each chunk -> 4 x 6-bit values."""
        slots = []
        for i in range(0, len(data), BYTES_PER_SLOT):
            chunk = data[i: i + BYTES_PER_SLOT]
            # Pad last chunk with zeros if needed
            while len(chunk) < BYTES_PER_SLOT:
                chunk += b"\x00"

            # 3 bytes = 24 bits -> 4 x 6-bit values
            bits = int.from_bytes(chunk, "big")
            v0 = (bits >> 18) & 0x3F
            v1 = (bits >> 12) & 0x3F
            v2 = (bits >> 6) & 0x3F
            v3 = bits & 0x3F
            slots.append((v0, v1, v2, v3))

        return slots

    def _slots_to_bytes(self, slots: list[tuple[int, int, int, int]], total_bytes: int) -> bytes:
        """Reassemble 4 x 6-bit values per slot back into bytes."""
        result = bytearray()
        for v0, v1, v2, v3 in slots:
            bits = (v0 << 18) | (v1 << 12) | (v2 << 6) | v3
            result.extend(bits.to_bytes(BYTES_PER_SLOT, "big"))
        return bytes(result[:total_bytes])

    def _rust_mc3m_active(self) -> bool:
        """True only when the native MC3M codec can serve this encoder exactly.

        The native codec hard-codes its DSP geometry (48 kHz sample rate,
        960-sample slots — see ``memdio_rs._loader.mc3m_dsp_params``), so an
        instance with non-default parameters (e.g. decoding a blob recorded
        at another sample rate) keeps using the pure-Python codec even under
        the opt-in.
        """
        if _rust_loader is None or _rust_loader.mc3m_backend() != "rust":
            return False
        dsp = _rust_loader.mc3m_dsp_params()
        return bool(
            dsp is not None
            and self.sample_rate == dsp[0]
            and self.segment_length == dsp[1]
        )

    def encode(self, text: str) -> np.ndarray:
        """Encode text to multi-channel audio signal.

        Under the ``MEMDIO_USE_RUST`` opt-in — and only when the native
        extension loaded, passed its self-checks and this instance's geometry
        matches the native DSP constants — the MC3M pipeline runs natively.
        Otherwise the pure-Python reference below runs, byte-identical to the
        pre-opt-in behaviour (the default path is unchanged).
        """
        if self._rust_mc3m_active():
            return _rust_loader.encode_signal(text)
        return self._encode_python(text)

    def _encode_python(self, text: str) -> np.ndarray:
        """Pure-Python MC3M reference encoder (see ``encode``)."""
        data = self._prepare_data(text)
        slots = self._bytes_to_slots(data)

        total_samples = len(slots) * self.segment_length
        signal = [0.0] * total_samples
        segment = self.segment_length
        sample_rate = self.sample_rate
        # Hann window via polynomial cosine: 0.5 - 0.5*cos(2*pi*j/(segment-1)),
        # matching the Rust DSP ``hann_window`` (dsp.rs) exactly.
        window = [
            0.5 - 0.5 * _sincos_poly(2.0 * math.pi * j / (segment - 1))[1]
            for j in range(segment)
        ]
        for i, (v0, v1, v2, v3) in enumerate(slots):
            start = i * segment
            for j in range(segment):
                t_j = j / sample_rate
                tone0 = _sincos_poly(2.0 * math.pi * self._val_to_freq(v0, 0) * t_j)[0]
                tone1 = _sincos_poly(2.0 * math.pi * self._val_to_freq(v1, 1) * t_j)[0]
                tone2 = _sincos_poly(2.0 * math.pi * self._val_to_freq(v2, 2) * t_j)[0]
                tone3 = _sincos_poly(2.0 * math.pi * self._val_to_freq(v3, 3) * t_j)[0]
                signal[start + j] = (tone0 + tone1 + tone2 + tone3) * window[j]

        peak = max((abs(s) for s in signal), default=0.0)
        if peak > 0:
            signal = [s / peak for s in signal]
        return np.asarray(signal, dtype=np.float64)

    def decode(self, signal: np.ndarray) -> str:
        """Decode multi-channel audio signal back to text.

        Dispatch rules are the exact mirror of ``encode``: native when the
        opt-in is active, the extension passed its self-checks and this
        instance's geometry matches the native DSP constants; the pure-Python
        reference otherwise. A native decode failure surfaces as
        ``DecodeError`` (a ``ValueError`` subclass), the same contract the
        Python decoder enforces for corrupt/unrecoverable payloads.
        """
        if self._rust_mc3m_active():
            try:
                return _rust_loader.decode_signal(signal)
            except Exception as exc:  # noqa: BLE001 - map codec errors to DecodeError
                raise DecodeError(f"unrecoverable/corrupt memory blob (rust): {exc}") from exc
        return self._decode_python(signal)

    def _decode_python(self, signal: np.ndarray) -> str:
        """Pure-Python MC3M reference decoder (see ``decode``).

        The FFT is evaluated on a zero-padded segment so its frequency resolution
        is finer than the 6-bit value step within each channel. At the default
        segment length (960 samples, 48 kHz) the native rfft bin spacing is
        50 Hz (``sample_rate / segment_length``); each 6-bit value step spans only
        ~14.3 Hz across the 900 Hz channel, so the native bin is *coarser/larger*
        than a value step. The raw peak-detection therefore mis-assigns low
        non-zero values (e.g. val=1 landing on val=0), which — compounded by
        cross-channel amplitude interference — corrupts the payload and fails the
        CRC. Padding to the next power-of-two >= 4x the native segment length
        (4096 bins here) brings the bin spacing down to ~11.7 Hz < 14.3 Hz, giving
        each value step roughly one bin so the parabolic-interpolated peak
        resolves correctly. This only changes the resolution at which we read the
        signal; it does not alter ``encode``.
        """
        num_slots = len(signal) // self.segment_length
        slots: list = []
        # Zero-pad so the FFT has at least 4x the native bin density; use the next
        # power-of-two >= 4x the segment for a clean radix-2 transform.
        target = self.segment_length * 4
        pad_len = 1
        while pad_len < target:
            pad_len *= 2
        pad_len -= self.segment_length

        for i in range(num_slots):
            start = i * self.segment_length
            end = start + self.segment_length
            segment = signal[start:end]
            if len(segment) < self.segment_length:
                break

            padded = np.pad(segment, (0, pad_len))
            fft = np.fft.rfft(padded)
            freqs = np.fft.rfftfreq(padded.shape[0], 1 / self.sample_rate)
            magnitudes = np.abs(fft)
            magnitudes[0] = 0  # ignore DC

            values = []
            for ch_idx in range(4):
                lo, hi = CHANNELS[ch_idx]
                # Mask frequencies outside this channel
                mask = (freqs >= lo - 50) & (freqs <= hi + 50)
                ch_mags = np.zeros_like(magnitudes)
                ch_mags[mask] = magnitudes[mask]

                max_idx = np.argmax(ch_mags)

                # Parabolic interpolation
                if 0 < max_idx < len(ch_mags) - 1:
                    alpha = ch_mags[max_idx - 1]
                    beta = ch_mags[max_idx]
                    gamma = ch_mags[max_idx + 1]
                    denom = alpha - 2 * beta + gamma
                    if abs(denom) > 1e-10:
                        p = 0.5 * (alpha - gamma) / denom
                    else:
                        p = 0.0
                    peak_freq = freqs[max_idx] + p * (freqs[1] - freqs[0])
                else:
                    peak_freq = freqs[max_idx]

                values.append(self._freq_to_val(peak_freq, ch_idx))

            slots.append(tuple(values))

        # Reconstruct total byte count from header
        # First, reassemble enough bytes to read the header
        header_slots = (HEADER_SIZE + BYTES_PER_SLOT - 1) // BYTES_PER_SLOT
        if len(slots) < header_slots:
            raise ValueError("Not enough data for header")

        header_bytes = self._slots_to_bytes(slots[:header_slots], HEADER_SIZE)
        _, _, data_len, _ = struct.unpack(HEADER_FORMAT, header_bytes[:HEADER_SIZE])
        total_bytes = HEADER_SIZE + data_len

        all_bytes = self._slots_to_bytes(slots, total_bytes)
        return self._extract_data(all_bytes)
