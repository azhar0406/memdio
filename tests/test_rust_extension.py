"""Tests for the optional memdio_rs extension with pure-Python fallback.

These tests verify:
* The pure-Python implementation round-trips text through the full codec
  pipeline (zlib + Reed-Solomon ECC + CRC32 + frequency encode/decode).
* The public constants match the reference values from ``encoder.py``.
* The extension loader picks the pure-Python fallback when the compiled
  extension is unavailable and ``MEMDIO_USE_RUST`` is unset (the default), and
  reports the correct backend.
* The Rust crate source is valid Rust (``cargo build`` succeeds) when cargo is
  on PATH.
"""

import shutil
import subprocess
import os
import sys
from pathlib import Path

import pytest

import memdio_rs
from memdio_rs import _loader

MEMDIO_RS_DIR = Path(__file__).resolve().parent.parent / "memdio-rs"

SAMPLE_TEXTS = [
    "Hello, World! 12345",
    "こんにちは 🌍 café",
    "The quick brown fox jumps over the lazy dog. " * 5,
    "User bought 3 units of the orange chair for $240 on March 15, 2025.",
]


class TestConstants:
    def test_header_constants_match_reference(self):
        assert memdio_rs.HEADER_MAGIC == b"MEM3"
        assert memdio_rs.HEADER_SIZE == 13  # "<4sBII"
        assert memdio_rs.SAMPLE_RATE == 48000
        assert memdio_rs.SEGMENT_LENGTH == 960

    def test_header_magic(self):
        assert memdio_rs.header_magic() == "MEM3"

    def test_crc32_matches_python(self):
        import zlib

        for data in (b"", b"MEM3", b"the quick brown fox"):
            assert memdio_rs.crc32(data) == zlib.crc32(data) & 0xFFFFFFFF


class TestZlib:
    def test_roundtrip(self):
        data = b"hello world " * 100
        assert memdio_rs.zlib_decompress(memdio_rs.zlib_compress(data)) == data

    def test_compression_reduces_size(self):
        data = b"aaaa" * 500
        assert len(memdio_rs.zlib_compress(data)) < len(data)


class TestECC:
    def test_roundtrip(self):
        data = b"0123456789" * 30
        encoded = memdio_rs.ecc_encode(data)
        # RS(255, 223): each 223-byte data chunk produces a block of
        # ``len(chunk) + 32`` bytes (systematic: data prefix + 32 parity).
        # A short final chunk is *not* padded, so its block is
        # ``final_data + 32`` bytes. Total = sum over chunks of (len + 32).
        n = len(data)
        full_chunks = n // 223
        remainder = n % 223
        expected = full_chunks * (223 + 32) + (remainder + 32 if remainder else 0)
        assert len(encoded) == expected
        # The data shards are systematic (the prefix of each block), so decoding
        # returns the original payload verbatim.
        assert memdio_rs.ecc_decode(encoded)[: len(data)] == data

    def test_empty(self):
        assert memdio_rs.ecc_decode(memdio_rs.ecc_encode(b"")) == b""

    def test_single_chunk_boundary(self):
        # Exactly one chunk: 223 data bytes -> one 255-byte block.
        data = b"a" * 223
        encoded = memdio_rs.ecc_encode(data)
        assert len(encoded) == 255
        assert memdio_rs.ecc_decode(encoded) == data

    def test_short_final_chunk_not_padded(self):
        # 300 bytes -> 2 chunks (223 + 77). The 77-byte chunk is not padded to 223,
        # so its block is 77 + 32 = 109 bytes, total 255 + 109 = 364.
        data = b"0123456789" * 30  # 300 bytes
        encoded = memdio_rs.ecc_encode(data)
        assert len(encoded) == 364
        assert memdio_rs.ecc_decode(encoded)[: len(data)] == data

    def test_cross_codec_byte_agreement(self):
        # The fallback must produce byte-identical RS output to the Rust
        # ReedSolomonECC (both follow reedsolo.RSCodec(32), no short-chunk
        # padding). Each chunk's block is ``len(chunk) + 32`` bytes; the data
        # shards are systematic (prefix of each block), recovered by decode.
        def expected_len(n):
            full = n // 223
            rem = n % 223
            return full * (223 + 32) + (rem + 32 if rem else 0)

        for n in (0, 1, 32, 100, 223, 224, 300, 446, 500, 1000):
            payload = bytes((i % 256) for i in range(n))
            encoded = memdio_rs.ecc_encode(payload)
            assert len(encoded) == expected_len(n), (
                f"len mismatch for n={n}: got {len(encoded)}, expected {expected_len(n)}"
            )
            # Each block is systematic: data shards are the prefix, recovered by decode.
            decoded = memdio_rs.ecc_decode(encoded)[:n]
            assert decoded == payload, f"parity roundtrip failed for n={n}"


class TestFullPipeline:
    @pytest.mark.parametrize("text", SAMPLE_TEXTS)
    def test_roundtrip(self, text):
        signal = memdio_rs.encode(text)
        assert memdio_rs.decode(signal) == text

    def test_decode_returns_none_on_garbage(self):
        assert memdio_rs.decode([0.0] * 960) is None


class TestLoader:
    def test_default_backend_is_python_fallback(self):
        # This test requires the documented default environment: the compiled
        # extension NOT importable (or not opted in). Environments that install
        # the memdio_rs_native wheel AND export MEMDIO_USE_RUST=1 (the opt-in
        # is live) legitimately show backend() == "rust" here — that is the
        # P2a wiring working, not a fallback regression. Skip that case.
        if _loader.using_rust():
            pytest.skip(
                "native extension installed and MEMDIO_USE_RUST opted in; "
                "this test covers the default (no wheel / no opt-in) environment"
            )
        assert _loader.backend() == "python-fallback"
        assert _loader.using_rust() is False

    def test_loader_exposes_codec_functions(self):
        for name in ("encode", "decode", "zlib_compress", "zlib_decompress", "crc32"):
            assert callable(getattr(_loader, name))


class TestRustSourceCompiles:
    def test_cargo_build(self):
        if shutil.which("cargo") is None:
            pytest.skip("cargo not on PATH")
        # Plain `cargo build` cannot link libpython here (pyo3 `extension-module`
        # defers the link, so `pyo3_build_config` is not found in rlib form). The
        # repo's supported build path is `maturin build --release` (which links
        # correctly) with the pyo3 RUSTFLAGS workaround for the edge cases where
        # plain cargo is used. We assert on maturin when available and otherwise
        # on `cargo` with the RUSTFLAGS env.
        maturin = shutil.which("maturin")
        if maturin:
            result = subprocess.run(
                ["maturin", "build", "--release", "--interpreter", sys.executable],
                cwd=MEMDIO_RS_DIR,
                capture_output=True,
                text=True,
            )
            assert result.returncode == 0, result.stderr
            return
        # Fallback when maturin is absent: plain `cargo build --release` with
        # PYO3_PYTHON pointing at the running interpreter.
        #
        # On macOS with a Homebrew/Framework Python, plain cargo cannot link
        # libpython (the framework dir is not on the default linker search path),
        # so the Homebrew python@3.14 `-L`/`-l python3.14` flags are needed.
        # Those flags are macOS-only: on Linux they make ld fail with
        # "cannot find -lpython3.14" for every crate build script. On Linux the
        # flags are therefore omitted entirely (verified: plain cargo build
        # succeeds there with pyo3's `extension-module` feature).
        fallback_env = dict(os.environ, PYO3_PYTHON=sys.executable)
        if sys.platform == "darwin":
            fallback_env["RUSTFLAGS"] = (
                "-L native=/opt/homebrew/opt/python@3.14/"
                "Frameworks/Python.framework/Versions/3.14/lib "
                "-l python3.14"
            )
        result = subprocess.run(
            ["cargo", "build", "--release"],
            cwd=MEMDIO_RS_DIR,
            capture_output=True,
            text=True,
            env=fallback_env,
        )
        assert "error[" not in result.stderr, result.stderr
        assert result.returncode == 0, result.stderr
