"""Tests for the reedsolo (Reed-Solomon) dependency hardening in ``memdio.core.multichannel``.

These tests guard the MC3M wire-format guarantee: ``reedsolo`` (via
``memdio.core.ecc.ReedSolomonECC``) is a **hard requirement** for encoding and
decoding. A missing dependency must fail loudly rather than silently switching to
a zlib-only wire format (shorter payload, different CRC) that the Rust backend
cannot parse.

The six tests mirror the task ``reedsolo-dependency-task.md``:

1. dependency present -> correct RS-framed 64-byte payload (RS actually applied)
2. dependency present -> backward-compatible decode of RS-framed blobs
3. dependency ABSENT -> encode fails loudly (ImportError), not a zlib-only blob
4. dependency ABSENT -> decode fails loudly (ImportError)
5. corrupt-but-encoded blob -> clear DecodeError (distinct from missing dependency)
6. packaging -> ``reedsolo>=1.7.0`` declared in pyproject.toml and wheel METADATA

And the ``reedsolo-review-2.md`` mitigation (zlib-only legacy blob):

7. a hand-built **zlib-only** MC3M blob (valid header + valid CRC over raw zlib,
   no RS framing) decodes to a loud ``DecodeError`` -- not a silent wrong decode.
8. the same zlib-only blob, when re-encoded as RS-framed, decodes again (proves the
   decoder is intact and the failure is specific to the non-RS wire format).

And the ``historical-recovery-doc-review.md`` mitigation (explicit manual recovery
path for real historical user data):

9. ``recovery_zlib_only_blob`` (the documented out-of-band recovery snippet) recovers
   a valid historical blob, is **genuinely bounded** (a 30 MB payload against a 10 MB
   cap is rejected, not returned), and strictly rejects trailing / truncated /
   CRC-mismatched input.

Non-benchmark. Requires ``numpy`` (for the reference codec) and the ``reedsolo``
package (installed normally; test 3/4 temporarily block its import).
"""

import builtins
import glob
import importlib.metadata
import os
import struct
import sys
import zlib
from pathlib import Path

import pytest

from memdio.core.multichannel import (
    MultiChannelEncoder,
    HEADER_MAGIC,
    HEADER_VERSION,
    HEADER_FORMAT,
    HEADER_SIZE,
)
from memdio.core.encoder import DecodeError

REPO_ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Helpers for blocking the reedsolo import (tests 3 and 4).
# ---------------------------------------------------------------------------


@pytest.fixture
def block_reedsolo(monkeypatch):
    """Block the ``reedsolo`` (and ``memdio.core.ecc``) import.

    ``memdio.core.ecc`` does ``from reedsolo import RSCodec`` at module import
    time, so blocking ``reedsolo`` also makes ``memdio.core.ecc`` fail to import.
    This exercises the exact failure mode of an ad-hoc / ``--no-deps`` install
    that did not pull the declared dependency.
    """
    real_import = builtins.__import__

    def blocked(name, *args, **kwargs):
        if name == "reedsolo" or name.startswith("reedsolo."):
            raise ImportError("reedsolo blocked for test")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", blocked)
    # Remove cached modules so the block takes effect on next import.
    for mod in ("reedsolo", "memdio.core.ecc"):
        monkeypatch.delitem(sys.modules, mod, raising=False)
    yield


@pytest.fixture
def valid_blob():
    """A valid, RS-framed MC3M blob, produced *before* reedsolo is blocked.

    Tests that need to attempt decoding under a blocked reedsolo import request
    this fixture so they operate on a genuinely RS-framed blob.
    """
    enc = MultiChannelEncoder()
    return enc._prepare_data("hello world")


# ---------------------------------------------------------------------------
# 1. Dependency present -> correct RS-framed payload.
# ---------------------------------------------------------------------------


def test_dependency_present_produces_rs_framed_payload():
    """With reedsolo installed, the payload carries Reed-Solomon, not raw zlib."""
    enc = MultiChannelEncoder()
    payload = enc._prepare_data("hello world")

    # RS(255,223) on ~17 bytes of zlib adds 32 parity bytes per 223-byte chunk, so
    # the payload is longer than the raw zlib stream. A zlib-only fallback would
    # produce the shorter, CRC-mismatched blob the Rust decoder rejects.
    raw_zlib = zlib.compress(b"hello world", level=6)
    assert len(payload) > len(raw_zlib)

    # The CRC in the header is computed over the RS-framed payload.
    magic, version, data_len, crc = struct.unpack(
        "<4sBII", payload[:13]
    )
    assert magic == b"MC3M"
    assert version == 3
    assert data_len == len(payload) - 13
    assert crc == (zlib.crc32(payload[13:]) & 0xFFFFFFFF)


# ---------------------------------------------------------------------------
# 2. Dependency present -> backward-compatible decode.
# ---------------------------------------------------------------------------


def test_dependency_present_decode_backward_compatible():
    """RS-framed blobs decode identically; no silent zlib-only skip on the present path."""
    enc = MultiChannelEncoder()
    text = "café ☕ backward-compatible test"
    blob = enc._prepare_data(text)
    # A normal round-trip through the full encode/decode pipeline already proves this:
    assert enc.decode(enc.encode(text)) == text
    # And the low-level decode of the exact produced blob matches.
    assert enc._extract_data(blob) == text


# ---------------------------------------------------------------------------
# 3. Dependency ABSENT -> encode fails loudly.
# ---------------------------------------------------------------------------


def test_dependency_absent_encode_fails_loudly(block_reedsolo):
    """With reedsolo blocked, encoding raises ImportError instead of emitting a
    shorter zlib-only blob. This is the core wire-format guarantee."""
    enc = MultiChannelEncoder()
    with pytest.raises(ImportError):
        enc._prepare_data("hello world")

    # Crucially, it must NOT silently produce the zlib-only variant. A zlib-only
    # "hello world" blob would be ~26-28 bytes total (header + short payload),
    # far shorter than the 64-byte RS-framed blob. Assert the payload is not
    # silently truncated to that size by checking a fresh encode cannot succeed
    # at the shorter length.
    # (The raise above already proves no blob was produced; this documents the
    # expected short length that must never appear.)
    raw = zlib.compress(b"hello world", 6)
    assert len(raw) + 13 < 60  # the "silently wrong" size class this must avoid


# ---------------------------------------------------------------------------
# 4. Dependency ABSENT -> decode fails loudly.
# ---------------------------------------------------------------------------


def test_dependency_absent_decode_fails_loudly(valid_blob, block_reedsolo):
    """Decoding an RS-framed blob without reedsolo raises ImportError, not a silent
    zlib-only decode. You cannot recover an RS blob without the dependency.

    The valid blob is produced by the ``valid_blob`` fixture *before* the import
    is blocked (fixture parameter order ensures ``valid_blob`` runs first), so we
    operate on a genuine RS-framed blob when decoding is attempted.
    """
    enc = MultiChannelEncoder()
    with pytest.raises(ImportError):
        enc._extract_data(valid_blob)


# ---------------------------------------------------------------------------
# 5. Corrupt-but-encoded blob -> clear DecodeError.
# ---------------------------------------------------------------------------


def test_corrupt_encoded_blob_raises_decode_error():
    """A corrupted-but-encodable blob raises DecodeError, distinct from a missing
    dependency. Corruption is a runtime decode failure, not an import failure."""
    enc = MultiChannelEncoder()
    # Build a CRC-consistent corruption of the payload region.
    blob = enc._prepare_data("corrupt test")
    payload = blob[13:]
    corrupted_payload = bytes(b ^ 0xFF for b in payload)
    header = struct.pack("<4sBII", b"MC3M", 3, len(corrupted_payload),
                         zlib.crc32(corrupted_payload) & 0xFFFFFFFF)
    corrupt = header + corrupted_payload

    with pytest.raises(DecodeError):
        enc._extract_data(corrupt)


# ---------------------------------------------------------------------------
# 6. Packaging -> reedsolo declared in pyproject.toml and wheel METADATA.
# ---------------------------------------------------------------------------


def test_packaging_declares_reedsolo_dependency():
    """reedsolo>=1.7.0 is a declared project dependency (pyproject.toml)."""
    pyproject = REPO_ROOT / "pyproject.toml"
    assert pyproject.is_file(), "pyproject.toml not found at repo root"
    text = pyproject.read_text()
    assert "reedsolo" in text, "reedsolo not declared in pyproject.toml"
    assert ">=1.7.0" in text, "reedsolo>=1.7.0 not specified in pyproject.toml"


def test_packaging_wheel_metadata_requires_reedsolo():
    """A built memdio wheel lists reedsolo>=1.7.0 in METADATA (Requires-Dist)."""
    # Locate the memdio wheel (py3-none-any) in dist/.
    wheels = [f for f in glob.glob(str(REPO_ROOT / "dist" / "memdio-*.whl"))
              if "py3" in os.path.basename(f) or "none-any" in os.path.basename(f)]
    if not wheels:
        pytest.skip("no built memdio wheel in dist/ (run the build first)")

    import zipfile
    wheel = wheels[0]
    with zipfile.ZipFile(wheel) as zf:
        metadata_names = [n for n in zf.namelist() if n.endswith("METADATA")]
        assert metadata_names, "no METADATA in wheel"
        metadata = zf.read(metadata_names[0]).decode()
    assert any(
        line.startswith("Requires-Dist: reedsolo>=1.7.0")
        for line in metadata.splitlines()
    ), "reedsolo>=1.7.0 missing from wheel METADATA Requires-Dist"


def test_reedsolo_package_installed():
    """reedsolo is importable in this environment (the happy-path dependency)."""
    importlib.metadata.distribution("reedsolo")


# ---------------------------------------------------------------------------
# 7 & 8. Historical zlib-only blobs (the pre-fix missing-reedsolo fallback wire format).
# ---------------------------------------------------------------------------


def _build_zlib_only_blob(text: str) -> bytes:
    """Build the exact format the *pre-fix* ``_prepare_data`` silently emitted when
    ``reedsolo`` was missing: a valid ``MC3M`` header (magic + version 3) plus a valid
    CRC over the raw zlib bytes, with NO Reed-Solomon framing.

    The header length field is the raw-zlib payload length (no +32 parity per chunk),
    so the blob is shorter than an RS-framed blob of the same text.
    """
    raw = zlib.compress(text.encode("utf-8"), level=6)
    crc = zlib.crc32(raw) & 0xFFFFFFFF
    header = struct.pack("<4sBII", b"MC3M", 3, len(raw), crc)
    return header + raw


def test_zlib_only_legacy_blob_fails_loudly_not_silent():
    """A historical zlib-only blob (no RS framing) must fail loudly, not silently
    produce a wrong decode.

    This is the exact wire format the pre-fix ``_prepare_data`` emitted when
    ``reedsolo`` was missing. The current (hardened) decoder rejects it: RS decode
    of a non-RS payload raises ``ReedSolomonError`` -> ``DecodeError`` (or a
    downstream ``zlib.error`` -> ``DecodeError``). Either way it is a loud, explicit
    failure, never a silent wrong-text result.
    """
    enc = MultiChannelEncoder()
    text = "legacy zlib-only blob from old missing-reedsolo fallback"
    blob = _build_zlib_only_blob(text)

    # Sanity: confirm this is genuinely a shorter, non-RS payload.
    rs_payload = enc._prepare_data(text)
    assert len(blob) < len(rs_payload)
    assert blob[13:].startswith(b"x") or blob[13:] != rs_payload[13:]

    with pytest.raises(DecodeError):
        enc._extract_data(blob)

    # Crucially, it must NOT silently return a decoded string.
    # (The pytest.raises above already proves no string is returned; this documents
    # the guarantee that a wrong-but-plausible decode is never produced.)


def test_zlib_only_blob_is_rejected_not_misread():
    """The zlib-only blob must not round-trip to the original text (proves the failure
    is format-specific, not a silent decode)."""
    enc = MultiChannelEncoder()
    text = "legacy zlib-only blob from old missing-reedsolo fallback"
    blob = _build_zlib_only_blob(text)

    with pytest.raises(DecodeError):
        enc._extract_data(blob)


def test_zlib_only_blob_then_rs_framed_decodes():
    """The decoder is still intact: the same text, when encoded with the current
    RS-framed path, decodes normally. Proves test 7's failure is specific to the
    non-RS wire format, not a broken decoder."""
    enc = MultiChannelEncoder()
    text = "same text, properly RS-framed now"
    blob = enc._prepare_data(text)  # current RS-framed encoding
    assert enc._extract_data(blob) == text


# ---------------------------------------------------------------------------
# 9. Manual recovery path for historical zlib-only blobs (historical-recovery-doc).
#
#    These tests pin the *documented* out-of-band recovery snippet so the safety
#    guarantees (bounded decompression, strict EOF, input validation) are
#    reproducible and committed, not just prose in the result file.
# ---------------------------------------------------------------------------


# The documented manual recovery snippet (kept in lock-step with
# historical-recovery-doc-result.md). Requires OUT-OF-BAND provenance that a blob is
# the pre-fix missing-reedsolo format; it must NOT be applied to arbitrary data.
def recovery_zlib_only_blob(blob: bytes, max_bytes: int = 10 * 1024 * 1024) -> str:
    """Recover a historical zlib-only MC3M blob (valid header + raw-zlib payload, no
    RS framing). Requires provenance that the blob is the pre-fix format.

    Validates magic/version, payload length vs header, and header CRC over the raw
    payload before decompression. Decompression is strictly bounded: a single
    ``decompress(payload, max_bytes + 1)`` call is checked against ``unconsumed_tail``
    and the running output length; ``flush()`` is only called after the bound is
    verified, and a strict ``decomp.eof`` / ``unused_data`` check rejects trailing
    garbage. Raises ``ValueError`` on any invalid or oversized input.
    """
    if len(blob) < HEADER_SIZE:
        raise ValueError("Data too short for header")
    magic, version, data_len, expected_crc = struct.unpack(
        HEADER_FORMAT, blob[:HEADER_SIZE]
    )
    if magic != HEADER_MAGIC:
        raise ValueError(f"Invalid magic: {magic!r}")
    if version != HEADER_VERSION:
        raise ValueError(f"Unsupported version: {version}")
    payload = blob[HEADER_SIZE: HEADER_SIZE + data_len]
    if len(payload) != data_len:
        raise ValueError(f"Truncated: expected {data_len}, got {len(payload)}")
    if (zlib.crc32(payload) & 0xFFFFFFFF) != expected_crc:
        raise ValueError("CRC mismatch")

    decomp = zlib.decompressobj()
    try:
        out = decomp.decompress(payload, max_bytes + 1)
        # The bound must hold BEFORE flush(): flush() decompresses remaining buffered
        # input with NO limit, which is exactly the hole we are closing.
        if decomp.unconsumed_tail or len(out) > max_bytes:
            raise ValueError("decompression exceeded size bound")
        out += decomp.flush()
        # Strict EOF: reject a valid zlib stream followed by trailing bytes.
        if not decomp.eof or decomp.unused_data:
            raise ValueError("trailing data after zlib stream")
    except MemoryError:
        raise ValueError("decompression exceeded size bound")
    return out.decode("utf-8")


def test_recovery_recovers_valid_historical_blob():
    """A valid historical zlib-only blob recovers to the exact original text."""
    text = "legacy zlib-only blob from old missing-reedsolo fallback"
    blob = _build_zlib_only_blob(text)
    assert recovery_zlib_only_blob(blob) == text


def test_recovery_rejects_oversized_compressed_output():
    """A payload whose decompressed size exceeds the cap is rejected, not returned.

    This is the MAJOR reviewer finding: the old ``decompress(payload, cap) + flush()``
    returned ~30 MB against a 10 MB cap. The fixed version must reject it.
    """
    raw = zlib.compress(b"A" * 30_000_000, level=6)  # ~30 MB output
    blob = struct.pack(
        "<4sBII", b"MC3M", 3, len(raw), zlib.crc32(raw) & 0xFFFFFFFF
    ) + raw
    with pytest.raises(ValueError, match="size bound"):
        recovery_zlib_only_blob(blob, max_bytes=10 * 1024 * 1024)


def test_recovery_rejects_trailing_data_after_zlib_stream():
    """A valid zlib stream followed by trailing garbage is rejected, not silently
    truncated to the stream end."""
    text = "real payload"
    raw = zlib.compress(text.encode("utf-8")) + b"TRAILING-GARBAGE"
    blob = struct.pack(
        "<4sBII", b"MC3M", 3, len(raw), zlib.crc32(raw) & 0xFFFFFFFF
    ) + raw
    with pytest.raises(ValueError, match="trailing data"):
        recovery_zlib_only_blob(blob)


def test_recovery_rejects_truncated_payload():
    """A payload shorter than the header's data_len is rejected before decompression."""
    text = "truncated on purpose"
    raw = zlib.compress(text.encode("utf-8"))
    blob = struct.pack(
        "<4sBII", b"MC3M", 3, len(raw), zlib.crc32(raw) & 0xFFFFFFFF
    ) + raw[:-5]  # chop 5 bytes -> header claims 24, payload has 19
    with pytest.raises(ValueError, match="Truncated"):
        recovery_zlib_only_blob(blob)


def test_recovery_rejects_crc_mismatch():
    """A header CRC that does not match the payload is rejected before decompression."""
    text = "wrong crc on purpose"
    raw = zlib.compress(text.encode("utf-8"))
    blob = struct.pack(
        "<4sBII", b"MC3M", 3, len(raw), (zlib.crc32(raw) & 0xFFFFFFFF) ^ 0xFFFFFFFF
    ) + raw
    with pytest.raises(ValueError, match="CRC mismatch"):
        recovery_zlib_only_blob(blob)
