"""Phase 5 H3/P5-B — three-way native/Python byte parity and R1 authority guard.

Every serialised surface is pinned in three places and compared with ``==`` only:

* ``memdio_rs`` — the pure-Python fallback reference (family A authority);
* ``BinaryEncoder`` / ``ReedSolomonECC`` / ``MultiChannelEncoder`` — the production
  Python codecs in ``memdio/core/`` (family A/B authorities);
* ``memdio_rs_native`` — the compiled Rust extension (loaded through the shared
  ``tests._parity_native.require_native`` gate).

Surfaces (ruling B: per-surface exact assertions, no concatenated-blob predicate):
S1 MEM3 header, S2 zlib stream, S3 CRC32, S4 RS(255,223) blocks, S5 MC3M framing
and slots, S6 normalized signal array. C0–C6 payload classes come from
``plans/phase5-rust-parity-plan.md`` §2.

Determinism (R6) lives in ``tests/test_codec_determinism.py``; the MEM3
normalization acceptance pin (R3) lives in ``tests/test_codec_parity_matrix.py``
(H4). This module asserts the same equality as part of the three-way byte
surface, but owns neither of those acceptance decisions.

Golden data: ``tests/parity_vectors/codec_vectors.json`` and its
``signals.bin`` sidecar are owned by H1 (``memdio-rs/tests/gen_parity_goldens.py``)
and are required: a missing or drifted golden/sidecar fails, never skips. The
native value is never used as its own expected value.
"""

from __future__ import annotations

import hashlib
import json
import random
import string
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
)
from memdio.core.multichannel import MultiChannelEncoder
from tests._parity_native import require_native

ROOT = Path(__file__).resolve().parent.parent
GOLDENS_PATH = ROOT / "tests" / "parity_vectors" / "codec_vectors.json"


# ---------------------------------------------------------------------------
# R1 — single format authority per surface, never the test-local DSP shim
# ---------------------------------------------------------------------------
# Each row is (surface id, authority file, exact token that must exist on a live
# line). The test resolves the line number from the current file every run; a
# moved/renamed symbol fails instead of silently leaving a stale citation.
AUTHORITY_REGISTER = (
    ("S1", "memdio/core/encoder.py", 'HEADER_FORMAT = "<4sBII"'),
    ("S2", "memdio/core/encoder.py", "zlib.compress(raw, level=6)"),
    ("S3", "memdio/core/encoder.py", "zlib.crc32(payload) & 0xFFFFFFFF"),
    ("S4", "memdio/core/ecc.py", "RSCodec(nsym)"),
    ("S5", "memdio/core/multichannel.py", "def _prepare_data"),
    ("S6", "memdio/core/encoder.py", "_sincos_poly(2.0 * math.pi * freq * t_j)[0]"),
)


# ---------------------------------------------------------------------------
# C0–C6 vectors (fixed-seed; never os.urandom)
# ---------------------------------------------------------------------------
def _fixed_bytes(length: int, seed: int) -> bytes:
    return random.Random(seed).randbytes(length)


def _deterministic_1mib() -> bytes:
    return bytes(((i * 31 + 7) & 0xFF) for i in range(1 << 20))


C5_TEXTS = (
    "mémoire",
    "日本語",
    "😀",
    "e\u0301",
    "مرحبا",
    "a\x00b",
)


def _class_payloads() -> dict[str, list[bytes]]:
    return {
        "C0": [b""],
        "C1": [b"\x00", b"\xff", b"A"],
        "C2": [
            _fixed_bytes(length, seed=1200 + index)
            for index, length in enumerate((222, 223, 224, 255, 446, 669))
        ],
        "C3": [_fixed_bytes(64, seed=1301), _fixed_bytes(4096, seed=1302)],
        "C4": [bytes(range(256)) * 8, b"\x00" * 1024, b"\xff" * 1024],
        "C5": [text.encode("utf-8") for text in C5_TEXTS],
        "C6": [_deterministic_1mib()],
    }


def _flatten(classes: dict[str, list[bytes]]):
    for label, payloads in classes.items():
        for index, payload in enumerate(payloads):
            yield label, index, payload


TEXT_VECTORS = (
    "",
    "A",
    "AB",
    "ABC",
    "abcabc",
    "mémoire",
    "日本語",
    "😀",
    "a\x00b",
)


# ---------------------------------------------------------------------------
# Native fixture and shared byte helpers
# ---------------------------------------------------------------------------
@pytest.fixture(scope="module")
def rust():
    """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
    module = require_native()
    for name in (
        "encode",
        "decode",
        "ecc_encode",
        "ecc_decode",
        "crc32",
        "zlib_compress",
        "zlib_decompress",
        "mc3m_encode_py",
        "dsp_encode_py",
    ):
        assert hasattr(module, name), f"extension does not expose {name}"
    return module


def _fallback_frame(payload: bytes) -> bytes:
    """MEM3 frame from the pure-Python reference pieces."""
    compressed = memdio_rs.zlib_compress(payload)
    rs = memdio_rs.ecc_encode(compressed)
    return memdio_rs._build_header(rs) + rs


def _production_frame(payload: bytes) -> bytes:
    """MEM3 frame from the production Python codec pieces."""
    compressed = zlib.compress(payload, level=6)
    rs = ReedSolomonECC().encode(compressed)
    crc = zlib.crc32(rs) & 0xFFFFFFFF
    header = struct.pack(HEADER_FORMAT, HEADER_MAGIC, HEADER_VERSION, len(rs), crc)
    return header + rs


# ---------------------------------------------------------------------------
# Golden book (H1); fail-closed when the file exists
# ---------------------------------------------------------------------------
def _load_goldens():
    if not GOLDENS_PATH.is_file():
        pytest.fail(
            f"H1 golden book is required but is absent: {GOLDENS_PATH} "
            f"(run `python memdio-rs/tests/gen_parity_goldens.py`)"
        )
    with GOLDENS_PATH.open("r", encoding="utf-8") as handle:
        book = json.load(handle)
    assert "vectors" in book, f"{GOLDENS_PATH} has no 'vectors' section"
    return book


@pytest.fixture(scope="module")
def goldens():
    return _load_goldens()


def _entry(book, name: str) -> dict:
    assert name in book["vectors"], f"golden vector {name!r} missing"
    return book["vectors"][name]


def _names(book, prefix: str) -> list[str]:
    return sorted(name for name in book["vectors"] if name.startswith(prefix))


def _golden_bytes(book, name: str, surface: str) -> bytes:
    entry = _entry(book, name)
    assert surface in entry, f"{name}: golden surface {surface!r} missing"
    return bytes.fromhex(entry[surface])


def _require_golden_framed(book, name: str, framed: bytes) -> None:
    expected = _golden_bytes(book, name, "FRAMED")
    assert framed == expected, f"{name}: framed bytes differ from the golden"


def _golden_text_names(book) -> list[str]:
    return ["C0_EMPTY", "C1_A"] + _names(book, "C5_")


def _signal_sidecar(book) -> bytes:
    metadata = book.get("metadata", {})
    sidecar_name = metadata.get("signal_sidecar", "tests/parity_vectors/signals.bin")
    path = ROOT / sidecar_name
    assert path.is_file(), f"signal sidecar {path} is absent (fail closed)"
    data = path.read_bytes()
    expected_sha = metadata.get("signals_sha256")
    assert expected_sha, f"{GOLDENS_PATH}: metadata.signals_sha256 missing"
    assert hashlib.sha256(data).hexdigest() == expected_sha, (
        f"signal sidecar drift: {path} does not match metadata.signals_sha256"
    )
    return data


def _golden_signal(book, name: str):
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
    offset, length, samples = ref["offset"], ref["length"], ref["samples"]
    assert offset >= 0 and length >= 0, f"{name}: negative offset/length"
    assert offset + length <= len(data), f"{name}: slice out of bounds"
    assert length == samples * 8, f"{name}: length != samples*8"
    blob = data[offset : offset + length]
    assert hashlib.sha256(blob).hexdigest() == ref["sha256"], (
        f"{name}: sidecar slice sha256 drift"
    )
    return blob, samples


# ---------------------------------------------------------------------------
# S2 — zlib stream
# ---------------------------------------------------------------------------
def test_zlib_stream_c0_c5(rust):
    for label, index, payload in _flatten(_class_payloads()):
        if label == "C6":
            continue
        expected = zlib.compress(payload, level=6)
        assert memdio_rs.zlib_compress(payload) == expected, f"{label}[{index}] fallback"
        assert rust.zlib_compress(payload) == expected, f"{label}[{index}] native"
        assert rust.zlib_decompress(expected) == payload, f"{label}[{index}] native decode"


def test_zlib_stream_c6_1mib(rust, goldens):
    assert "SIGNAL_REF" not in _entry(goldens, "C6_1MIB"), (
        "C6_1MIB must be signal-free (byte layer only, plan §2.2)"
    )
    payload = _deterministic_1mib()
    expected = zlib.compress(payload, level=6)
    assert memdio_rs.zlib_compress(payload) == expected
    assert rust.zlib_compress(payload) == expected
    assert rust.zlib_decompress(expected) == payload


# ---------------------------------------------------------------------------
# S3 — CRC32
# ---------------------------------------------------------------------------
def test_crc32_c0_c6(rust):
    for label, index, payload in _flatten(_class_payloads()):
        expected = zlib.crc32(payload) & 0xFFFFFFFF
        assert memdio_rs.crc32(payload) == expected, f"{label}[{index}] fallback"
        assert rust.crc32(payload) == expected, f"{label}[{index}] native"


# ---------------------------------------------------------------------------
# S4 — RS(255,223) blocks (three-way) and R2 reedsolo/hand-rolled equality
# ---------------------------------------------------------------------------
RS_LENGTHS = (0, 1, 222, 223, 224, 255, 300, 445, 446, 669, 1000)


def test_rs_blocks_three_way(rust):
    vectors = [_fixed_bytes(length, seed=1400 + index) for index, length in enumerate(RS_LENGTHS)]
    vectors.append(_fixed_bytes(4096, seed=1499))
    for index, payload in enumerate(vectors):
        expected = ReedSolomonECC().encode(payload)
        assert memdio_rs.ecc_encode(payload) == expected, f"fallback[{index}]"
        assert rust.ecc_encode(payload) == expected, f"native[{index}]"
        blocks = -(-len(payload) // 223) if payload else 0
        assert len(expected) == len(payload) + 32 * blocks
    # C6 at the byte layer: RS over the compressed 1 MiB payload.
    compressed = zlib.compress(_deterministic_1mib(), level=6)
    expected = ReedSolomonECC().encode(compressed)
    assert memdio_rs.ecc_encode(compressed) == expected
    assert rust.ecc_encode(compressed) == expected


def test_ecc_reedsolo_equals_handrolled():
    """R2: the hand-rolled encoder is byte-identical to reedsolo."""
    vectors = [
        b"",
        b"\x00",
        bytes(range(223)),
        bytes(range(224)),
        b"A" * 300,
        b"B" * 1000,
        _fixed_bytes(777, seed=1500),
    ]
    for index, payload in enumerate(vectors):
        assert memdio_rs.ecc_encode(payload) == ReedSolomonECC().encode(payload), (
            f"ecc mismatch at vector {index} (len={len(payload)})"
        )
    assert len(ReedSolomonECC().encode(b"x" * 300)) == 364
    assert len(memdio_rs.ecc_encode(b"x" * 300)) == 364


# ---------------------------------------------------------------------------
# S1 — MEM3 header
# ---------------------------------------------------------------------------
def test_header_surface_c0_c6(rust):
    assert rust.HEADER_MAGIC == HEADER_MAGIC == memdio_rs.HEADER_MAGIC
    assert rust.HEADER_SIZE == HEADER_SIZE == memdio_rs.HEADER_SIZE == 13
    for label, index, payload in _flatten(_class_payloads()):
        compressed = zlib.compress(payload, level=6)
        rs = ReedSolomonECC().encode(compressed)
        expected = struct.pack(
            HEADER_FORMAT,
            HEADER_MAGIC,
            HEADER_VERSION,
            len(rs),
            zlib.crc32(rs) & 0xFFFFFFFF,
        )
        assert memdio_rs._build_header(rs) == expected, f"{label}[{index}] fallback"
        magic, version, data_len, crc = struct.unpack(HEADER_FORMAT, expected)
        assert (magic, version, data_len) == (HEADER_MAGIC, HEADER_VERSION, len(rs))
        assert crc == zlib.crc32(rs) & 0xFFFFFFFF


# ---------------------------------------------------------------------------
# S1–S4 three-way framing over the C0/C1/C2/C5 text classes
# ---------------------------------------------------------------------------
def test_mem3_frame_three_way_text(rust, goldens):
    for name in _golden_text_names(goldens):
        text = _entry(goldens, name)["text"]
        payload = text.encode("utf-8")
        expected = _golden_bytes(goldens, name, "FRAMED")
        reference = BinaryEncoder()._prepare_data(text)
        assert reference == expected, f"{name}: production frame vs golden"
        assert _fallback_frame(payload) == expected, f"{name}: fallback frame"
        assert _production_frame(payload) == expected, f"{name}: production frame"
        native_frame = memdio_rs._decode_bytes(rust.encode(text))
        assert native_frame == expected, f"{name}: native frame"
        _require_golden_framed(goldens, name, reference)


# ---------------------------------------------------------------------------
# S5 — MC3M framing and slot packing
# ---------------------------------------------------------------------------
MC3M_TEXTS = TEXT_VECTORS + ("x" * 60, "x" * 200, "y" * 500, "z" * 3)


def test_mc3m_framing_and_slots(rust):
    encoder = MultiChannelEncoder()
    for text in MC3M_TEXTS:
        python_frame = encoder._prepare_data(text)
        native_frame = rust.mc3m_encode_py(text)
        assert native_frame == python_frame, f"MC3M framing differs for {text!r}"
        python_slots = encoder._bytes_to_slots(python_frame)
        native_slots = encoder._bytes_to_slots(native_frame)
        assert native_slots == python_slots, f"MC3M slots differ for {text!r}"
        assert all(0 <= value < 64 for slot in native_slots for value in slot)


# ---------------------------------------------------------------------------
# S6 — normalized signal array (three-way; R3 acceptance pin stays in H4)
# ---------------------------------------------------------------------------
def test_normalized_signal_three_way(rust, goldens):
    ref_names = sorted(
        name for name, entry in goldens["vectors"].items() if "SIGNAL_REF" in entry
    )
    assert ref_names, "golden book has no SIGNAL_REF vectors"
    for name in ref_names:
        framed = _golden_bytes(goldens, name, "FRAMED")
        signal = memdio_rs._encode_bytes(framed)
        blob = struct.pack(f"<{len(signal)}d", *signal)
        expected, samples = _golden_signal(goldens, name)
        assert len(signal) == samples, f"{name}: signal length"
        assert blob == expected, f"{name}: signal bytes differ from sidecar"

    for name in _golden_text_names(goldens):
        text = _entry(goldens, name)["text"]
        fallback = memdio_rs.encode(text)
        production = BinaryEncoder().encode(text).tolist()
        native = rust.encode(text)
        assert fallback == production, f"{name}: fallback vs production {text!r}"
        assert fallback == native, f"{name}: fallback vs native {text!r}"
        assert max(abs(value) for value in fallback) == 1.0


# ---------------------------------------------------------------------------
# R1 — authority register guard
# ---------------------------------------------------------------------------
def test_r1_authority_register_rows_are_live():
    seen = set()
    for surface, rel, needle in AUTHORITY_REGISTER:
        path = ROOT / rel
        assert path.is_file(), f"{surface}: authority file missing: {rel}"
        lines = path.read_text(encoding="utf-8").splitlines()
        hits = [number for number, line in enumerate(lines, start=1) if needle in line]
        assert hits, f"{surface}: {needle!r} no longer exists in {rel}"
        line_number = hits[0]
        assert needle in lines[line_number - 1], f"{surface}: stale file:line"
        assert surface not in seen, f"duplicate authority row for {surface}"
        seen.add(surface)
    assert seen == {"S1", "S2", "S3", "S4", "S5", "S6"}


def test_r1_pymc_is_never_a_format_authority():
    # Assembled so this guard does not match its own source text.
    forbidden = "_" + "PyMC"
    for _, rel, _ in AUTHORITY_REGISTER:
        assert forbidden not in rel
    for rel in (
        "tests/test_native_python_byte_parity.py",
        "tests/test_codec_parity_matrix.py",
        "tests/test_loader_pipeline_parity.py",
    ):
        path = ROOT / rel
        if not path.is_file():
            continue
        source = path.read_text(encoding="utf-8")
        assert forbidden not in source, (
            f"{rel} cites the test-local DSP shim as a format authority"
        )
