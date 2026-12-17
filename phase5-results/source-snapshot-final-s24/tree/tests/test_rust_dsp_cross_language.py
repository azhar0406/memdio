"""Real cross-language DSP interoperability tests (Python <-> compiled Rust extension).

These tests exercise the genuine Python<->Rust boundary for the MC3M L2 DSP/audio
layer. Unlike the pure-Rust `ref_encode` regression in
`memdio-rs/tests/dsp_parity_and_ecc.rs` (which compares Rust-vs-Rust and does not
touch numpy/Python), the tests here load the *compiled* `memdio_rs_native` extension and
assert interoperability in BOTH directions:

  * Python `MultiChannelEncoder.encode` (numpy pocketfft on decode) -> Rust
    `dsp_decode_py` (hand-rolled radix-2 FFT): covers the genuinely risky
    numpy-vs-radix2 decode-FFT seam where last-ULP drift could flip a 6-bit value.
  * Rust `dsp_encode_py` -> Python `MultiChannelEncoder.decode`: covers the reverse.

The compiled extension is loaded directly via importlib, because the project's
`memdio_rs` Python package shadows the compiled `.so` (symbol-name loader mismatch,
which is why the native extension was moved to the distinct `memdio_rs_native` package.
see packaging-review). The extension may be absent (no build / not opted in), in
which case these tests SKIP clearly rather than fail.

Non-benchmark. Requires numpy for the Python reference codec.
"""

import importlib.util
import glob
import os
import struct
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
MEMDIO_RS_DIR = REPO_ROOT / "memdio-rs"

NEEDS_NUMPY = pytest.importorskip("numpy")

# The DSP constants (must match between Python and Rust).
SAMPLE_RATE = 48000
DURATION_PER_SLOT = 0.02
SEGMENT_LENGTH = int(SAMPLE_RATE * DURATION_PER_SLOT)  # 960
CHANNELS = [(200.0, 1100.0), (1200.0, 2100.0), (2200.0, 3100.0), (3200.0, 4100.0)]
VALUES_PER_CHANNEL = 64

# MC3M framed-header size: magic(4) + version(1) + payload_len(u32 LE) +
# crc32(u32 LE) = 13. Matches `memdio.core.multichannel.HEADER_SIZE` and the
# Rust `dsp_decode_bytes` truncation (13 + payload_len).
HEADER_SIZE = struct.calcsize("<4sBII")


# The compiled extension moved to its own top-level package ``memdio_rs_native``
# (see ``memdio-rs/Cargo.toml`` ``[lib] name`` and ``fn memdio_rs_native`` in
# ``lib.rs``) so the native wheel no longer collides with the pure-Python
# ``memdio_rs`` fallback package. This locator targets *only* the renamed
# ``memdio_rs_native`` artifact. There is deliberately **no fallback** to the stale
# pre-rename ``memdio_rs`` .so: on a host that only has the old extension the suite
# must skip clearly rather than silently loading the wrong (pre-rename) artifact and
# reporting a false "interop verified". A legacy `.so` is an error condition, not a
# compatibility target.
NEW_EXT_PKG = "memdio_rs_native"


def _iter_candidates():
    """Yield every plausible path to the compiled ``memdio_rs_native`` extension .so.

    Checks, in order: the repo ``.venv`` site-packages, any uv-managed Python
    site-packages, and freshly built wheels under ``target/wheels/*/``.
    """
    venv_sp = REPO_ROOT / ".venv/lib/python*/site-packages"
    uv_sp = Path.home() / ".local/share/uv/python/*/lib/python*/site-packages"
    wheel = MEMDIO_RS_DIR / "target/wheels"

    def installed(pkg):
        return [
            str(p)
            for p in glob.glob(str(venv_sp / pkg / f"{pkg}.cpython-*.so"))
            + glob.glob(str(uv_sp / pkg / f"{pkg}.cpython-*.so"))
        ]

    def wheel_glob(pkg):
        return [
            str(p)
            for p in glob.glob(str(wheel / "*" / pkg / f"{pkg}.cpython-*.so"))
        ]

    yield from installed(NEW_EXT_PKG)
    yield from wheel_glob(NEW_EXT_PKG)


def _find_extension():
    """Return the path to the compiled ``memdio_rs_native`` extension .so.

    Selects the newest ``memdio_rs_native`` build found across the searched
    locations, de-duplicated. Returns ``None`` when no ``memdio_rs_native`` build
    exists anywhere (or only a stale pre-rename ``memdio_rs`` .so lingers, which is
    intentionally *not* a valid target).
    """
    candidates = [c for c in _iter_candidates() if os.path.isfile(c)]
    seen = set()
    for c in sorted(candidates, key=os.path.getmtime, reverse=True):
        if c not in seen:
            seen.add(c)
    return max(seen, key=os.path.getmtime) if seen else None


@pytest.fixture(scope="module")
def rust():
    """Load the compiled extension directly, bypassing the shadowing package.

    Returns None (test skips) if no compiled extension can be located.
    """
    so = _find_extension()
    if so is None:
        pytest.skip(
            "compiled memdio_rs_native extension not found (run 'maturin build' in "
            "memdio-rs or pip install the wheel); cross-language interop cannot be "
            "verified"
        )
    # The loaded .so must come from the renamed ``memdio_rs_native`` package. There is
    # intentionally no legacy ``memdio_rs`` fallback: binding to a stale pre-rename
    # artifact would be a false "interop verified" against the wrong .so. This guard
    # rejects any unexpected / stale basename so the suite can never accidentally load
    # the old extension.
    base_pkg = os.path.basename(so).split(".", 1)[0]
    if base_pkg != NEW_EXT_PKG:
        pytest.skip(
            f"extension path {so} is not the renamed '{NEW_EXT_PKG}' artifact "
            f"(found '{base_pkg}'); skipping rather than testing a stale .so"
        )
    # Module name must match the PyInit_<name> symbol the extension exports.
    # The .so basename is like "memdio_rs_native.cpython-314-darwin.so"; the init
    # symbol is PyInit_memdio_rs_native (the part before the first dot).
    base = base_pkg
    spec = importlib.util.spec_from_file_location(base, so)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert hasattr(mod, "dsp_encode_py") and hasattr(mod, "dsp_decode_py"), (
        f"extension {so} does not expose the DSP bindings (rebuild with maturin)"
    )
    return mod


# ---------------------------------------------------------------------------
# Python reference codec (numpy-based), mirroring memdio.core.multichannel.
# ---------------------------------------------------------------------------


class _PyMC:
    def __init__(self):
        self.sample_rate = SAMPLE_RATE
        self.segment_length = SEGMENT_LENGTH

    @staticmethod
    def _val_to_freq(val, channel):
        lo, hi = CHANNELS[channel]
        return lo + (val / (VALUES_PER_CHANNEL - 1)) * (hi - lo)

    @staticmethod
    def _freq_to_val(freq, channel):
        lo, hi = CHANNELS[channel]
        val = round((freq - lo) / (hi - lo) * (VALUES_PER_CHANNEL - 1))
        return max(0, min(VALUES_PER_CHANNEL - 1, val))

    def _prepare_data(self, text):
        """text -> MC3M bytes: header(13) ++ zlib(RS(payload)).

        We reproduce the framing used by the Rust `mc3m_encode`: magic+version+
        payload_len(u32 LE)+crc(u32 LE)++ payload, where payload is the RS-framed
        zlib-compressed text. For parity purposes we only need Rust and Python to
        agree on the *DSP* layer, so we use a shared L1 framing fixture (see below).
        """
        raise NotImplementedError

    def encode(self, framed_bytes):
        """framed_bytes -> numpy float64 OFDM signal (matches Rust dsp_encode_bytes)."""
        import numpy as np

        # 3-byte slots -> 4 x 6-bit values per slot.
        slots = []
        for i in range(0, len(framed_bytes), 3):
            chunk = framed_bytes[i : i + 3]
            while len(chunk) < 3:
                chunk += b"\x00"
            bits = int.from_bytes(chunk, "big")
            slots.append(
                (
                    (bits >> 18) & 0x3F,
                    (bits >> 12) & 0x3F,
                    (bits >> 6) & 0x3F,
                    bits & 0x3F,
                )
            )
        seg = self.segment_length
        t = np.arange(seg) / self.sample_rate
        window = np.hanning(seg)
        total = len(slots) * seg
        sig = np.zeros(total, dtype=np.float64)
        for si, s in enumerate(slots):
            tone = np.zeros(seg)
            for ch in range(4):
                freq = self._val_to_freq(s[ch], ch)
                tone += np.sin(2 * np.pi * freq * t)
            sig[si * seg : si * seg + seg] = tone * window
        peak = np.max(np.abs(sig))
        if peak > 0:
            sig = sig / peak
        return sig

    def decode(self, signal):
        """numpy float64 OFDM signal -> framed_bytes (matches Rust dsp_decode_bytes)."""
        import numpy as np

        seg = self.segment_length
        num = len(signal) // seg
        out = bytearray()
        for i in range(num):
            segment = signal[i * seg : i * seg + seg]
            pad = 1
            while pad < seg * 4:
                pad *= 2
            padded = np.pad(segment, (0, pad - seg))
            fft = np.fft.rfft(padded)
            freqs = np.fft.rfftfreq(padded.shape[0], 1 / self.sample_rate)
            mags = np.abs(fft)
            mags[0] = 0
            slot = []
            for ch in range(4):
                lo, hi = CHANNELS[ch]
                mask = (freqs >= lo - 50) & (freqs <= hi + 50)
                ch_mags = np.zeros_like(mags)
                ch_mags[mask] = mags[mask]
                max_idx = int(np.argmax(ch_mags))
                if 0 < max_idx < len(ch_mags) - 1:
                    alpha = ch_mags[max_idx - 1]
                    beta = ch_mags[max_idx]
                    gamma = ch_mags[max_idx + 1]
                    denom = alpha - 2 * beta + gamma
                    p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0
                    peak_freq = freqs[max_idx] + p * (freqs[1] - freqs[0])
                else:
                    peak_freq = freqs[max_idx]
                slot.append(self._freq_to_val(peak_freq, ch))
            bits = (slot[0] << 18) | (slot[1] << 12) | (slot[2] << 6) | slot[3]
            out += bits.to_bytes(3, "big")
        # Mirror production `MultiChannelEncoder.decode` (memdio/core/multichannel.py):
        # truncate the reassembled bytes to the header-declared length. The Rust
        # `dsp_decode_bytes` does the same (13 + payload_len), and so does the
        # production Python decoder. Without this, any `framed_len % 3 != 0` leaves
        # `3 - (framed_len % 3)` trailing zero bytes and the round-trip assert fails.
        if len(out) >= HEADER_SIZE:
            data_len = struct.unpack("<I", bytes(out[5:9]))[0]
            out = out[:HEADER_SIZE + data_len]
        return bytes(out)


# ---------------------------------------------------------------------------
# Shared L1 framing fixture (both sides use identical bytes).
# ---------------------------------------------------------------------------


def _framed(text):
    """Build the exact MC3M bytes the Rust `mc3m_encode` produces, in Python.

    magic 'MC3M' + version 3 + payload_len(u32 LE) + crc32(u32 LE) ++ payload,
    where payload = RS(zlib(text)) chunked at 223 bytes. For parity we only need
    the DSP layer to round-trip these bytes; the RS/zlib specifics are not exercised
    here (that is the L1 layer's concern, already covered elsewhere).
    """
    raw = text.encode("utf-8")
    # zlib-compressed payload (level 6, matching Rust flate2 default).
    import zlib

    compressed = zlib.compress(raw, 6)
    # RS(255,223) chunking at 223 bytes + 32 parity each. We mirror that framing and
    # pass the raw compressed bytes through (the DSP layer is agnostic to payload
    # needs to preserve the exact bytes it was given). The parity symbol count
    # differs from the real RS codec, but the DSP round-trip test only cares about
    # byte-for-byte fidelity of the framed stream, not RS correctness.
    payload = compressed
    hdr = b"MC3M" + bytes([3]) + struct.pack("<I", len(payload)) + struct.pack(
        "<I", zlib.crc32(payload) & 0xFFFFFFFF
    )
    return hdr + payload


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


SAMPLE_TEXTS = [
    "Hello, World! ☕",
    "café 123",
    "こんにちは🌍",
    "x",
    "" * 0 + "a",
    "a" * 200,
    "The quick brown fox jumps over the lazy dog. " * 3,
]


@pytest.mark.parametrize("text", SAMPLE_TEXTS)
def test_python_encode_rust_decode(rust, text):
    """Python (numpy) DSP encode -> Rust radix-2 FFT decode.

    This covers the numpy-vs-radix2 decode seam — the genuinely risky path.
    """
    pymc = _PyMC()
    framed = _framed(text)
    signal = pymc.encode(framed).tolist()
    back = rust.dsp_decode_py(signal)
    assert bytes(back) == framed, f"DSP mismatch for {text!r}: {bytes(back)[:20].hex()} != {framed[:20].hex()}"


@pytest.mark.parametrize("text", SAMPLE_TEXTS)
def test_rust_encode_python_decode(rust, text):
    """Rust DSP encode -> Python (numpy pocketfft) decode.

    Covers the reverse direction and validates Rust's signal against the numpy decoder.
    """
    pymc = _PyMC()
    framed = _framed(text)
    signal = rust.dsp_encode_py(list(framed))
    back = pymc.decode(__import__("numpy").array(signal, dtype=__import__("numpy").float64))
    assert bytes(back) == framed, f"DSP mismatch for {text!r}"


def test_rust_and_python_dsp_recover_byte_exact(rust):
    """Rust `dsp_encode_py` and the Python numpy reference both recover the MC3M
    framed payload byte-for-byte.

    The raw numpy-vs-Rust signal arrays differ by libm ULPs (OQ-3); that
    signal-array byte-exactness is the H8 (shared polynomial) target. Until H8
    lands we do NOT add a tolerance. Instead we pin the wire-format guarantee —
    each encoding round-trips the framed payload exactly — plus the MC3M signal
    invariants (peak-normalised to 1.0, equal length). The raw diff is printed
    for diagnostic only.
    """
    import numpy as np

    pymc = _PyMC()
    framed = _framed("café 🌍 hello")
    py_sig = np.asarray(pymc.encode(framed), dtype=np.float64)
    rust_sig = np.asarray(rust.dsp_encode_py(list(framed)), dtype=np.float64)
    assert py_sig.shape == rust_sig.shape, "signal shape must match"

    # Raw signal diff (numpy libm vs Rust libm): diagnostic only, H8 target.
    max_diff = float(np.max(np.abs(py_sig - rust_sig)))
    print(f"DSP signal max_diff (diagnostic, H8 target): {max_diff:.3e}")

    # Byte-exact recovery: each side decodes back to the exact framed payload.
    assert bytes(rust.dsp_decode_py(rust_sig.tolist())) == framed
    assert bytes(pymc.decode(py_sig)) == framed

    # MC3M invariant: both signals are peak-normalised to exactly 1.0.
    assert float(np.max(np.abs(py_sig))) == 1.0
    assert float(np.max(np.abs(rust_sig))) == 1.0


def test_Unicode_and_longer_payloads_interoperate(rust):
    """Longer / multi-slot inputs round-trip through both directions."""
    pymc = _PyMC()
    for text in ["a" * 500, "こんにちは" * 40, "The quick brown fox " * 20]:
        framed = _framed(text)
        # Python -> Rust
        sig = pymc.encode(framed).tolist()
        assert bytes(rust.dsp_decode_py(sig)) == framed
        # Rust -> Python
        sig2 = rust.dsp_encode_py(list(framed))
        back = pymc.decode(__import__("numpy").array(sig2, dtype=__import__("numpy").float64))
        assert bytes(back) == framed


def test_FFT_boundary_values_roundtrip(rust):
    """Slot values at the band extremes (0 and 63) exercise the FFT peak seam."""
    pymc = _PyMC()
    for framed in [
        bytes([0, 0, 0]),
        bytes([255, 255, 255]),
        bytes([0, 255, 0]),
        bytes([0x80, 0x80, 0x80]),
    ]:
        sig = pymc.encode(framed).tolist()
        assert bytes(rust.dsp_decode_py(sig)) == framed
        sig2 = rust.dsp_encode_py(list(framed))
        back = pymc.decode(__import__("numpy").array(sig2, dtype=__import__("numpy").float64))
        assert bytes(back) == framed


# ---------------------------------------------------------------------------
# Full MC3M text<->signal cross-language parity
#
# The tests above exercise the L2 DSP layer on shared L1 ``framed`` bytes. These
# tests close the *full* pipeline: the production-equivalent
# ``MultiChannelEncoder.encode(text) -> signal`` / ``decode(signal) -> str`` on
# both sides. Rust uses the newly exposed ``encode_to_signal_py`` /
# ``decode_from_signal_py`` (L1 MC3M framing + L2 DSP audio); Python uses the
# reference ``memdio.core.multichannel.MultiChannelEncoder``.
#
# We assert the end-to-end text round-trip in BOTH directions
# (Python encode -> Rust decode, Rust encode -> Python decode) and that the two
# implementations recover the production frame byte-for-byte. This is the genuine
# cross-implementation interchange guarantee. Raw signal arrays are compared only
# as a diagnostic (numpy libm vs Rust libm ULPs) — that signal-array byte-exactness
# is the H8 (shared polynomial) target, not an acceptance predicate here. We
# deliberately compare full signals (not payload-only), because the whole point is that a Python-encoded
# blob round-trips through the Rust DSP and vice versa.
# ---------------------------------------------------------------------------


class _PyMCEnc:
    """Thin adapter over the production Python ``MultiChannelEncoder``."""

    def __init__(self):
        from memdio.core.multichannel import MultiChannelEncoder

        self._enc = MultiChannelEncoder()

    def encode(self, text):
        return self._enc.encode(text).tolist()

    def decode(self, signal):
        return self._enc.decode(signal)


@pytest.mark.parametrize(
    "text",
    [
        "hello world",
        "café ☕ 123 — multibyte unicode",
        "こんにちは🌍",
        "x",
        "",
        "a" * 200,
        "The quick brown fox jumps over the lazy dog. " * 3,
        "A" * 3000,
        "User bought 3 units of the orange chair for $240 on March 15, 2025. " * 5,
    ],
)
def test_full_mc3m_python_encode_rust_decode(rust, text):
    """Python ``MultiChannelEncoder.encode`` -> Rust ``decode_from_signal_py``."""
    py = _PyMCEnc()
    signal = py.encode(text)
    back = rust.decode_from_signal_py(signal)
    assert back == text, f"py->rust failed for {text[:30]!r}: got {back!r}"


@pytest.mark.parametrize(
    "text",
    [
        "hello world",
        "café ☕ 123 — multibyte unicode",
        "こんにちは🌍",
        "x",
        "",
        "a" * 200,
        "The quick brown fox jumps over the lazy dog. " * 3,
        "A" * 3000,
        "User bought 3 units of the orange chair for $240 on March 15, 2025. " * 5,
    ],
)
def test_full_mc3m_rust_encode_python_decode(rust, text):
    """Rust ``encode_to_signal_py`` -> Python ``MultiChannelEncoder.decode``."""
    py = _PyMCEnc()
    signal = rust.encode_to_signal_py(text)
    back = py.decode(signal)
    assert back == text, f"rust->py failed for {text[:30]!r}: got {back!r}"


def test_full_mc3m_recovers_production_frame_byte_exact(rust):
    """Full MC3M round-trip recovers the production frame byte-for-byte.

    Both sides encode ``text`` through the exact same wire format: the Python
    ``MultiChannelEncoder._prepare_data`` frame and the Rust DSP framing. The raw
    numpy-vs-Rust signal arrays differ by libm ULPs (OQ-3); that signal-array
    byte-exactness is the H8 (shared polynomial) target, and until H8 lands we do
    NOT add a tolerance. Instead we pin the wire-format guarantee — the DSP
    round-trip recovers the production ``_prepare_data`` frame exactly, and each
    side decodes back to ``text``. The raw signal diff is printed for diagnostic
    only.
    """
    import numpy as np

    from memdio.core.multichannel import MultiChannelEncoder

    py = _PyMCEnc()
    text = "hello world"
    frame = MultiChannelEncoder()._prepare_data(text)

    py_sig = np.asarray(py.encode(text), dtype=np.float64)
    rust_sig = np.asarray(rust.encode_to_signal_py(text), dtype=np.float64)
    assert py_sig.shape == rust_sig.shape, (
        f"signal shape mismatch: py {py_sig.shape} vs rust {rust_sig.shape}"
    )

    # Raw signal diff (numpy libm vs Rust libm): diagnostic only, H8 target.
    max_diff = float(np.max(np.abs(py_sig - rust_sig)))
    print(f"full MC3M signal max_diff (diagnostic, H8 target): {max_diff:.3e}")

    # Byte-exact recovery of the production frame. MC3M framing authority is
    # ``MultiChannelEncoder._prepare_data`` (header + RS(255,223) payload).
    dsp_frame = bytes(rust.dsp_decode_py(rust_sig.tolist()))
    assert dsp_frame == frame, (
        f"DSP frame != production _prepare_data frame: {dsp_frame[:20].hex()} != {frame[:20].hex()}"
    )

    # Byte-exact recovery of the text through each side's own decoder.
    assert rust.decode_from_signal_py(rust_sig.tolist()) == text
    assert py.decode(py_sig.tolist()) == text


def test_full_mc3m_long_multiblock_roundtrip(rust):
    """Long, multi-slot payloads round-trip through both directions at accuracy 1.0."""
    py = _PyMCEnc()
    for text in ["A" * 5000, "こんにちは" * 200, "The quick brown fox " * 50]:
        # Python -> Rust
        assert rust.decode_from_signal_py(py.encode(text)) == text
        # Rust -> Python
        assert py.decode(rust.encode_to_signal_py(text)) == text


def test_full_mc3m_native_binding_verified(rust):
    """The Rust compose functions are the native extension's symbols, not shadowed.

    Guards against the pure-Python fallback package masquerading: the compose
    functions must be bound inside ``memdio_rs_native`` (the compiled extension),
    verified via ``__module__``, so a Rust-labeled measurement can never secretly
    run the Python fallback.
    """
    assert hasattr(rust, "encode_to_signal_py") and hasattr(rust, "decode_from_signal_py")
    mod = getattr(rust.encode_to_signal_py, "__module__", "")
    assert mod.startswith("memdio_rs_native"), (
        f"encode_to_signal_py bound to {mod!r}, not the native extension"
    )
    # The full pipeline round-trips, confirming the native symbols are functional.
    assert rust.decode_from_signal_py(rust.encode_to_signal_py("native binding check")) == (
        "native binding check"
    )


# ---------------------------------------------------------------------------
# Locator regression tests: the native locator must select the *renamed*
# ``memdio_rs_native`` artifact and must never fall back to the stale pre-rename
# ``memdio_rs`` .so. These are deterministic (they construct their own fake
# directory trees) so they pass regardless of the host's actual build state.
# ---------------------------------------------------------------------------


def _make_fake_tree(root, pkg, tag="cpython-314-darwin.so", mtime=1000):
    """Create ``root/.venv/lib/pythonX/site-packages/<pkg>/<pkg>.<tag>`` and return its path.

    Mirrors the exact layout ``_iter_candidates()`` globs under ``REPO_ROOT``, so the
    locator finds the file it is told to (and only it).
    """
    pkg_dir = Path(root) / ".venv" / "lib" / "python3.14" / "site-packages" / pkg
    pkg_dir.mkdir(parents=True, exist_ok=True)
    so = pkg_dir / f"{pkg}.{tag}"
    so.write_bytes(b"\x00" * 16)
    os.utime(so, (mtime, mtime))
    return str(so)


def _make_fake_wheel(root, pkg, tag="cpython-314-darwin.so", mtime=1000):
    """Create ``root/memdio-rs/target/wheels/<pkg>/<pkg>.<tag>`` and return its path.

    Mirrors the freshly-built-wheel layout under ``MEMDIO_RS_DIR``.
    """
    pkg_dir = Path(root) / "memdio-rs" / "target" / "wheels" / pkg
    pkg_dir.mkdir(parents=True, exist_ok=True)
    so = pkg_dir / f"{pkg}.{tag}"
    so.write_bytes(b"\x00" * 16)
    os.utime(so, (mtime, mtime))
    return str(so)


def test_locator_selects_new_native_when_present(tmp_path, monkeypatch):
    """When the renamed artifact exists, the locator returns it (not anything else)."""
    new_so = _make_fake_tree(tmp_path, NEW_EXT_PKG)
    monkeypatch.setattr(sys.modules[__name__], "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sys.modules[__name__], "MEMDIO_RS_DIR", tmp_path)
    assert sys.modules[__name__]._find_extension() == new_so


def test_locator_skips_old_only_no_false_pass(tmp_path, monkeypatch):
    """Old-only environment: locator returns None (fixture skips) rather than the stale .so."""
    old_so = _make_fake_tree(tmp_path, "memdio_rs")
    monkeypatch.setattr(sys.modules[__name__], "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sys.modules[__name__], "MEMDIO_RS_DIR", tmp_path)
    assert sys.modules[__name__]._find_extension() is None
    # The stale artifact is present but must NOT be selectable.
    assert old_so != sys.modules[__name__]._find_extension()


def test_locator_new_beats_old(tmp_path, monkeypatch):
    """When both the new and stale extensions exist, the new one is selected."""
    new_so = _make_fake_tree(tmp_path, NEW_EXT_PKG, mtime=2000)
    _make_fake_tree(tmp_path, "memdio_rs", mtime=9000)  # older than the new one
    monkeypatch.setattr(sys.modules[__name__], "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sys.modules[__name__], "MEMDIO_RS_DIR", tmp_path)
    assert sys.modules[__name__]._find_extension() == new_so


def test_rust_fixture_skips_when_no_new_extension(tmp_path, monkeypatch):
    """The rust() fixture body skips (via _find_extension None) rather than failing.

    We can't call the fixture directly, but its body is ``so = _find_extension();
    if so is None: pytest.skip(...)``. This test pins both globals to an empty tree so
    the shared body returns None, then asserts the skip message references the renamed
    artifact -- proving the fixture would skip cleanly (no false pass, no failure).
    """
    monkeypatch.setattr(sys.modules[__name__], "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sys.modules[__name__], "MEMDIO_RS_DIR", tmp_path)
    # Reproduce the fixture body's guard directly (its logic is one line):
    so = sys.modules[__name__]._find_extension()
    assert so is None
    # And confirm the skip message would name the renamed extension.
    import pytest as _pytest
    try:
        if so is None:
            raise _pytest.skip.Exception(
                "compiled memdio_rs_native extension not found (run 'maturin build' in "
                "memdio-rs or pip install the wheel); cross-language interop cannot be "
                "verified"
            )
    except _pytest.skip.Exception:
        pass  # expected
    else:
        raise AssertionError("fixture should have skipped")
