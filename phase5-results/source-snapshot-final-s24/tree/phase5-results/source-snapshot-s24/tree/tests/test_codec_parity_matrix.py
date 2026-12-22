"""Phase 5 P5-C — cross-language codec parity matrix (C0–C6).

Every row is driven by the committed H1 golden book
``tests/parity_vectors/codec_vectors.json`` (owner
``memdio-rs/tests/gen_parity_goldens.py``): the expected surface bytes are read
from the file, never recomputed as the acceptance baseline. The production
Python codec and the compiled ``memdio_rs_native`` extension are then required
to reproduce those bytes in both directions with exact equality.

Surfaces (decisions.md ruling B — per-surface exact assertions, never a
concatenated blob): S1 MEM3 header, S2 zlib stream, S3 CRC32, S4 RS(255,223)
blocks, S5 MC3M framing/slots, S6 normalized signal array (golden sidecar).

No numeric tolerance exists in this file (R4). Structural checks use the
accept/reject stage, never exception text.

Rows (``plans/phase5-parity-test-matrix.md`` §2.1 / P5-C):
P-C01 C0 · P-C02 C1 · P-C03 C2 · P-C04 C3 · P-C05 C4-clean ·
P-C06 C4-corrupt/malformed · P-C07 C5 · P-C08 C6 ·
R8 MC3M framing vs production ``MultiChannelEncoder`` ·
R3 MEM3 signal normalization pin.
"""

from __future__ import annotations

import hashlib
import json
import struct
import zlib
from pathlib import Path

import pytest

import numpy as np

import memdio_rs
from memdio.core.ecc import ReedSolomonECC
from memdio.core.encoder import (
    HEADER_FORMAT,
    HEADER_MAGIC,
    HEADER_SIZE,
    HEADER_VERSION,
    BinaryEncoder,
    DecodeError,
)
from memdio.core.multichannel import MultiChannelEncoder
from reedsolo import ReedSolomonError

from tests._parity_native import require_native

REPO_ROOT = Path(__file__).resolve().parent.parent
GOLDENS_PATH = REPO_ROOT / "tests" / "parity_vectors" / "codec_vectors.json"

SEGMENT_LENGTH = 960  # 48000 Hz * 0.02 s, matching BinaryEncoder / lib.rs


# ---------------------------------------------------------------------------
# Native extension and golden book
# ---------------------------------------------------------------------------
@pytest.fixture(scope="module")
def rust():
    """Return the compiled extension through the shared H1b gate."""
    module = require_native()
    assert hasattr(module, "mc3m_encode_py"), (
        "extension does not expose mc3m_encode_py (rebuild with maturin)"
    )
    return module


@pytest.fixture(scope="module")
def goldens():
    """Load the H1 golden book; absence is a failure, never a skip."""
    if not GOLDENS_PATH.is_file():
        pytest.fail(
            f"H1 golden book is required for the parity matrix but is absent: "
            f"{GOLDENS_PATH} (run `python memdio-rs/tests/gen_parity_goldens.py`)"
        )
    with GOLDENS_PATH.open("r", encoding="utf-8") as handle:
        book = json.load(handle)
    assert "vectors" in book, f"{GOLDENS_PATH} has no 'vectors' section"
    return book


def _entry(book, name: str) -> dict:
    vectors = book["vectors"]
    assert name in vectors, f"golden vector {name!r} missing from {GOLDENS_PATH}"
    return vectors[name]


def _golden_bytes(book, name: str, surface: str) -> bytes:
    entry = _entry(book, name)
    assert surface in entry, f"{name}: golden surface {surface!r} missing"
    return bytes.fromhex(entry[surface])


def _require_golden_framed(book, name: str, framed: bytes) -> None:
    """Assert ``framed`` is byte-identical to the committed C0–C6 golden."""
    expected = _golden_bytes(book, name, "FRAMED")
    assert framed == expected, f"{name}: framed bytes differ from the golden"


def _names(book, prefix: str) -> list[str]:
    return sorted(name for name in book["vectors"] if name.startswith(prefix))


def _names_with(book, surface: str) -> list[str]:
    return sorted(
        name for name, entry in book["vectors"].items() if surface in entry
    )


def _signal_sidecar(book) -> bytes:
    """Read and verify ``signals.bin`` against ``metadata.signals_sha256``."""
    metadata = book.get("metadata", {})
    sidecar_name = metadata.get("signal_sidecar", "tests/parity_vectors/signals.bin")
    sidecar_path = REPO_ROOT / sidecar_name
    assert sidecar_path.is_file(), (
        f"signal sidecar {sidecar_path} is absent (fail closed, no skip)"
    )
    data = sidecar_path.read_bytes()
    expected_sha = metadata.get("signals_sha256")
    assert expected_sha, f"{GOLDENS_PATH}: metadata.signals_sha256 missing"
    assert hashlib.sha256(data).hexdigest() == expected_sha, (
        f"signal sidecar drift: {sidecar_path} does not match metadata.signals_sha256"
    )
    return data


def _golden_signal(book, name: str):
    """Return ``(signal_bytes, samples)`` from the real H1 sidecar schema.

    ``signal_refs`` maps ``id -> {offset, length, samples, sha256}`` and the
    vector carries ``SIGNAL_REF`` with that id. The slice is validated by
    length, sample count and its own sha256; any missing or drifted piece fails
    closed. ``SIGNAL_F64_LE``/``SIGNAL_LEN`` are stale pre-sidecar keys and are
    not accepted.
    """
    entry = _entry(book, name)
    assert "SIGNAL_REF" in entry, f"{name}: no SIGNAL_REF"
    assert "SIGNAL_F64_LE" not in entry, f"{name}: stale SIGNAL_F64_LE key present"
    ref_id = entry["SIGNAL_REF"]
    refs = book.get("signal_refs")
    assert isinstance(refs, dict), f"{GOLDENS_PATH}: signal_refs missing"
    assert ref_id in refs, f"{name}: SIGNAL_REF {ref_id!r} not in signal_refs"
    ref = refs[ref_id]
    for key in ("offset", "length", "samples", "sha256"):
        assert key in ref, f"{name}: signal_refs[{ref_id!r}] has no {key}"
    data = _signal_sidecar(book)
    offset = ref["offset"]
    length = ref["length"]
    samples = ref["samples"]
    assert offset >= 0 and length >= 0, f"{name}: negative sidecar offset/length"
    assert offset + length <= len(data), f"{name}: sidecar slice out of bounds"
    assert length == samples * 8, f"{name}: length {length} != samples*8"
    blob = data[offset : offset + length]
    assert hashlib.sha256(blob).hexdigest() == ref["sha256"], (
        f"{name}: sidecar slice sha256 drift"
    )
    return blob, samples


# ---------------------------------------------------------------------------
# Production byte helpers
# ---------------------------------------------------------------------------
def _rs_encode(data: bytes) -> bytes:
    return ReedSolomonECC().encode(data)


def _rs_decode(data: bytes) -> bytes:
    return ReedSolomonECC().decode(data)


def _header(payload: bytes) -> bytes:
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return struct.pack(HEADER_FORMAT, HEADER_MAGIC, HEADER_VERSION, len(payload), crc)


def _frame_payload(payload: bytes) -> bytes:
    """Reproduce ``BinaryEncoder._prepare_data`` for an arbitrary byte payload."""
    compressed = zlib.compress(payload, level=6)
    rs = _rs_encode(compressed)
    return _header(rs) + rs


def _unframe_payload(framed: bytes) -> bytes:
    assert len(framed) >= HEADER_SIZE
    magic, version, data_len, expected_crc = struct.unpack(
        HEADER_FORMAT, framed[:HEADER_SIZE]
    )
    assert (magic, version) == (HEADER_MAGIC, HEADER_VERSION)
    rs = framed[HEADER_SIZE : HEADER_SIZE + data_len]
    assert len(rs) == data_len
    assert zlib.crc32(rs) & 0xFFFFFFFF == expected_crc
    return zlib.decompress(_rs_decode(rs))


# ---------------------------------------------------------------------------
# Row helpers
# ---------------------------------------------------------------------------
def _assert_text_four_legs(rust, text: str) -> None:
    """py→py, rs→rs, py→rs and rs→py must recover ``text`` exactly."""
    py_signal = memdio_rs.encode(text)
    rs_signal = rust.encode(text)

    assert memdio_rs.decode(py_signal) == text, "py→py"
    assert BinaryEncoder().decode(np.asarray(py_signal)) == text, "py(pure)→py(prod)"
    assert rust.decode(rs_signal) == text, "rs→rs"
    assert rust.decode(py_signal) == text, "py→rs"
    assert memdio_rs.decode(rs_signal) == text, "rs→py"


def _assert_golden_text_row(rust, book, name: str) -> None:
    """Assert S1–S4 (and S5 when present) for one golden text vector."""
    entry = _entry(book, name)
    text = entry["text"]
    payload = text.encode("utf-8")
    expected_zlib = _golden_bytes(book, name, "ZLIB")
    expected_rs = _golden_bytes(book, name, "RS")
    expected_header = _golden_bytes(book, name, "HEADER")
    expected_framed = _golden_bytes(book, name, "FRAMED")

    compressed = zlib.compress(payload, level=6)
    assert compressed == expected_zlib, f"{name}: zlib golden"
    rs = _rs_encode(compressed)
    assert rs == expected_rs, f"{name}: RS golden"
    assert _header(rs) == expected_header, f"{name}: header golden"
    _require_golden_framed(book, name, _frame_payload(payload))
    assert BinaryEncoder()._prepare_data(text) == expected_framed, (
        f"{name}: production frame golden"
    )
    _assert_text_four_legs(rust, text)

    if "MC3M_FRAMED" in entry:
        encoder = MultiChannelEncoder()
        expected_mc3m = _golden_bytes(book, name, "MC3M_FRAMED")
        assert encoder._prepare_data(text) == expected_mc3m, f"{name}: MC3M golden"
        assert [list(slot) for slot in encoder._bytes_to_slots(expected_mc3m)] == entry["MC3M_SLOTS"], (
            f"{name}: MC3M slots golden"
        )
        assert rust.mc3m_encode_py(text) == expected_mc3m, f"{name}: native MC3M"


def _assert_golden_byte_row(rust, book, name: str) -> None:
    """Assert S1–S4 for one golden byte vector; native zlib is the OQ-3 surface."""
    entry = _entry(book, name)
    payload = bytes.fromhex(entry["bytes"])
    expected_zlib = _golden_bytes(book, name, "ZLIB")
    expected_rs = _golden_bytes(book, name, "RS")
    expected_header = _golden_bytes(book, name, "HEADER")
    expected_framed = _golden_bytes(book, name, "FRAMED")

    compressed = zlib.compress(payload, level=6)
    assert compressed == expected_zlib, f"{name}: zlib golden"
    assert memdio_rs.zlib_compress(payload) == expected_zlib, f"{name}: fallback zlib"
    assert rust.zlib_compress(payload) == expected_zlib, f"{name}: native zlib"

    rs = _rs_encode(compressed)
    assert rs == expected_rs, f"{name}: RS golden"
    assert memdio_rs.ecc_encode(compressed) == expected_rs, f"{name}: fallback RS"
    assert rust.ecc_encode(compressed) == expected_rs, f"{name}: native RS"
    assert _header(rs) == expected_header, f"{name}: header golden"
    _require_golden_framed(book, name, _frame_payload(payload))

    crc = zlib.crc32(rs) & 0xFFFFFFFF
    assert memdio_rs.crc32(rs) == crc, f"{name}: fallback CRC"
    assert rust.crc32(rs) == crc, f"{name}: native CRC"
    assert _unframe_payload(expected_framed) == payload, f"{name}: byte roundtrip"
    assert rust.ecc_decode(expected_rs) == compressed, f"{name}: native ECC decode"
    assert rust.zlib_decompress(expected_zlib) == payload, f"{name}: native zlib decode"


def _assert_golden_mc3m_row(rust, book, name: str) -> None:
    entry = _entry(book, name)
    text = entry["text"]
    expected_mc3m = _golden_bytes(book, name, "MC3M_FRAMED")
    encoder = MultiChannelEncoder()
    assert encoder._prepare_data(text) == expected_mc3m, f"{name}: production MC3M"
    slots = [list(slot) for slot in encoder._bytes_to_slots(expected_mc3m)]
    assert slots == entry["MC3M_SLOTS"], f"{name}: MC3M slots golden"
    assert [list(slot) for slot in encoder._bytes_to_slots(_golden_bytes(book, name, "MC3M_FRAMED"))] == slots
    assert rust.mc3m_encode_py(text) == expected_mc3m, f"{name}: native MC3M"


# ---------------------------------------------------------------------------
# P-C01 (row 14) — C0 empty
# ---------------------------------------------------------------------------
def test_p_c01_c0_empty(rust, goldens):
    _assert_golden_text_row(rust, goldens, "C0_EMPTY")
    framed = _golden_bytes(goldens, "C0_EMPTY", "FRAMED")
    assert len(memdio_rs.encode("")) == SEGMENT_LENGTH * len(framed)
    assert len(rust.encode("")) == SEGMENT_LENGTH * len(framed)
    assert memdio_rs.decode(memdio_rs.encode("")) == ""
    assert rust.decode(rust.encode("")) == ""
    assert rust.decode(memdio_rs.encode("")) == ""
    assert memdio_rs.decode(rust.encode("")) == ""


# ---------------------------------------------------------------------------
# P-C02 (row 15) — C1 one byte
# ---------------------------------------------------------------------------
def test_p_c02_c1_single_byte(rust, goldens):
    _assert_golden_text_row(rust, goldens, "C1_A")
    for name in ("C1_B00", "C1_BFF"):
        _assert_golden_byte_row(rust, goldens, name)


# ---------------------------------------------------------------------------
# P-C03 (row 16) — C2 block / segment-aligned
# ---------------------------------------------------------------------------
def test_p_c03_c2_block_aligned(rust, goldens):
    for name in _names(goldens, "C2_B"):
        _assert_golden_byte_row(rust, goldens, name)
    for name in _names(goldens, "C2_MC3M_"):
        _assert_golden_mc3m_row(rust, goldens, name)

    one_byte = memdio_rs._encode_bytes(b"\x00")
    assert len(one_byte) == SEGMENT_LENGTH


# ---------------------------------------------------------------------------
# P-C04 (row 17) — C3 fixed-seed random
# ---------------------------------------------------------------------------
def test_p_c04_c3_random(rust, goldens):
    names = _names(goldens, "C3_RAND")
    assert names, "golden book has no C3 vectors"
    for name in names:
        _assert_golden_byte_row(rust, goldens, name)
        framed = _golden_bytes(goldens, name, "FRAMED")
        assert memdio_rs._decode_bytes(memdio_rs._encode_bytes(framed)) == framed


# ---------------------------------------------------------------------------
# P-C05 (row 18) — C4 clean adversarial inputs
# ---------------------------------------------------------------------------
def test_p_c05_c4_clean(rust, goldens):
    names = [
        name
        for name in _names(goldens, "C4_")
        if "FRAMED" in _entry(goldens, name)
    ]
    assert names, "golden book has no clean C4 vectors"
    for name in names:
        _assert_golden_byte_row(rust, goldens, name)


# ---------------------------------------------------------------------------
# P-C06 (row 19) — C4 corruption (1/8/16 correctable, 17 rejected) + malformed
# ---------------------------------------------------------------------------
def test_p_c06_c4_corruption(rust, goldens):
    names = _names_with(goldens, "RS_CORRUPTED")
    assert names, "golden book has no corruption vectors"
    for name in names:
        entry = _entry(goldens, name)
        corrupted = bytes.fromhex(entry["RS_CORRUPTED"])
        expected = bytes.fromhex(entry["CORRECTED_EXPECTED"])
        errors = entry["ERRORS"]
        if errors <= 16:
            assert _rs_decode(corrupted) == expected, (
                f"{name}: reedsolo did not correct {errors} symbol(s)"
            )
            assert rust.ecc_decode(corrupted) == expected, (
                f"{name}: Rust RS did not correct {errors} symbol(s)"
            )
        else:
            with pytest.raises(ReedSolomonError):
                _rs_decode(corrupted)
            with pytest.raises(Exception):
                rust.ecc_decode(corrupted)


def test_p_c06_c4_malformed_rejected(rust, goldens):
    names = _names_with(goldens, "MALFORMED")
    assert names, "golden book has no malformed vectors"
    for name in names:
        entry = _entry(goldens, name)
        assert entry["MALFORMED"] is True, f"{name}: golden flag"
        blob = bytes.fromhex(entry["BLOB"])
        signal = memdio_rs._encode_bytes(blob)
        with pytest.raises((ValueError, DecodeError)):
            BinaryEncoder().decode(np.asarray(signal))
        assert rust.decode(signal) is None, f"{name}: Rust accepted a malformed blob"


# ---------------------------------------------------------------------------
# P-C07 (row 20) — C5 unicode
# ---------------------------------------------------------------------------
def test_p_c07_c5_unicode(rust, goldens):
    names = _names(goldens, "C5_")
    assert names, "golden book has no C5 vectors"
    for name in names:
        _assert_golden_text_row(rust, goldens, name)


# ---------------------------------------------------------------------------
# P-C08 (row 21) — C6 large 1 MiB (byte layer only)
# ---------------------------------------------------------------------------
def test_p_c08_c6_1mib(rust, goldens):
    _assert_golden_byte_row(rust, goldens, "C6_1MIB")
    payload = bytes.fromhex(_entry(goldens, "C6_1MIB")["bytes"])
    assert len(payload) == 1 << 20
    framed = _golden_bytes(goldens, "C6_1MIB", "FRAMED")
    assert _unframe_payload(framed) == payload
    assert memdio_rs._decode_bytes(memdio_rs._encode_bytes(framed)) == framed


# ---------------------------------------------------------------------------
# R8 — MC3M framing parity against production MultiChannelEncoder
# ---------------------------------------------------------------------------
def test_mc3m_framing_byte_identical(rust, goldens):
    names = _names_with(goldens, "MC3M_FRAMED")
    names = [name for name in names if "text" in _entry(goldens, name)]
    assert names, "golden book has no MC3M text vectors"
    for name in names:
        _assert_golden_mc3m_row(rust, goldens, name)


# ---------------------------------------------------------------------------
# R3 — MEM3 signal normalization + golden sidecar (exact; no tolerance)
# ---------------------------------------------------------------------------
def _binary_encoder_signal_for_framed(encoder, framed: bytes) -> np.ndarray:
    """Run ``BinaryEncoder.encode`` itself over a committed framed byte string.

    ``BinaryEncoder.encode`` is text-only, so the instance's ``_prepare_data`` is
    bound to the committed framed bytes and the real production synthesis method
    is invoked unchanged. This is not a replica of the encoder loop.
    """
    encoder._prepare_data = lambda _text, _framed=framed: _framed
    return encoder.encode("")


def _assert_signals_byte_equal(label, fallback, production, golden) -> None:
    """Exact byte-for-byte signal equality; print float.hex() on first mismatch."""
    if not (len(fallback) == len(production) == len(golden)):
        raise AssertionError(
            f"{label}: signal lengths differ: fallback={len(fallback)} "
            f"production={len(production)} golden={len(golden)}"
        )
    for index, (a, b, c) in enumerate(zip(fallback, production, golden)):
        if not (a == b == c):
            raise AssertionError(
                f"{label}: first signal mismatch at sample {index}: "
                f"fallback={float(a).hex()} production={float(b).hex()} "
                f"golden={float(c).hex()}"
            )
    fallback_bytes = struct.pack(f"<{len(fallback)}d", *fallback)
    production_bytes = struct.pack(f"<{len(production)}d", *production)
    golden_bytes = struct.pack(f"<{len(golden)}d", *golden)
    assert fallback_bytes == production_bytes == golden_bytes, (
        f"{label}: packed signal bytes differ"
    )


def test_mem3_signal_normalization_pinned(rust, goldens):
    """S6: fallback == production BinaryEncoder == golden sidecar, byte-exact.

    For every committed ``SIGNAL_REF`` vector the fallback signal, the
    ``BinaryEncoder`` encode-side signal over the same framed bytes, and the
    ``signals.bin`` golden slice must be byte-for-byte identical. On the first
    differing sample the test prints all three ``float.hex()`` values. C6 stays
    signal-free. Zero tolerance: this test must never acquire an approximate
    comparison.
    """
    assert "SIGNAL_REF" not in _entry(goldens, "C6_1MIB"), (
        "C6_1MIB must be signal-free (byte layer only, plan §2.2)"
    )
    sidecar_names = _names_with(goldens, "SIGNAL_REF")
    assert sidecar_names, "golden book has no SIGNAL_REF vectors"
    reference = BinaryEncoder()
    for name in sidecar_names:
        framed = _golden_bytes(goldens, name, "FRAMED")
        expected, samples = _golden_signal(goldens, name)
        golden = list(struct.unpack(f"<{len(expected) // 8}d", expected))

        fallback = memdio_rs._encode_bytes(framed)
        production = _binary_encoder_signal_for_framed(BinaryEncoder(), framed).tolist()
        assert len(fallback) == samples, f"{name}: fallback signal length"
        assert len(production) == samples, f"{name}: production signal length"
        _assert_signals_byte_equal(name, fallback, production, golden)

    for name in ["C0_EMPTY", "C1_A"] + _names(goldens, "C5_"):
        text = _entry(goldens, name)["text"]
        fallback = memdio_rs.encode(text)
        production = reference.encode(text).tolist()
        native = rust.encode(text)
        _assert_signals_byte_equal(name, fallback, production, native)
        peak = max(abs(value) for value in fallback)
        assert peak == 1.0, f"{name}: signal is not peak-normalized (peak={peak})"


# ---------------------------------------------------------------------------
# R4 — no numeric tolerance predicates in this matrix
# ---------------------------------------------------------------------------
def test_no_numeric_tolerance_predicates():
    """This file and the sibling parity files must contain no tolerance accept.

    Patterns are assembled from fragments so this guard does not match itself.
    """
    import re

    forbidden = (
        ("pytest." + "approx", False),
        ("np." + "isclose", False),
        ("np." + "allclose", False),
        ("math." + "isclose", False),
        ("max_" + r"diff\s*<", True),
        ("1e" + r"-[0-9]", True),
    )
    candidates = [Path(__file__)]
    for extra in (
        "tests/test_native_python_byte_parity.py",
        "tests/test_codec_determinism.py",
        "tests/test_loader_pipeline_parity.py",
        "memdio-rs/tests/byte_parity.rs",
    ):
        path = REPO_ROOT / extra
        if path.exists():
            candidates.append(path)
    for path in candidates:
        source = path.read_text(encoding="utf-8")
        for needle, is_regex in forbidden:
            if is_regex:
                assert re.search(needle, source) is None, (
                    f"tolerance predicate /{needle}/ found in {path}"
                )
            else:
                assert needle not in source, f"{needle!r} found in {path}"
