"""C16 ECC-decode contract tests (reissue of the postfix-recipe item).

Pins the Reed-Solomon fallback/native contract documented in ``PARITY.md``:

* S4 (PARITY.md L31): ``ecc_encode``/``ecc_decode`` byte-identical between the
  pure-Python fallback (``memdio_rs``) and the compiled ``memdio_rs_native``
  extension, including which inputs raise.
* S7 (PARITY.md L34): full-pipeline ``encode``/``decode`` agree on the same
  signals (accept/reject at the same stage, identical output when accepted).
* N2 (PARITY.md L43): exception *text* is not wire format; the contract is the
  exception class (``ValueError``) and the stage at which it surfaces.

Block semantics mirrored from Rust ``ReedSolomonECC::decode`` (lib.rs L160-198):
full 255-B blocks correct up to 16 symbols or raise; a trailing partial block
of [33, 254] bytes is corrected when repairable else stripped verbatim; a
trailing remainder of <= 32 bytes carries no parity and is dropped.

Gating: native comparisons use ``tests/_parity_native.require_native()`` —
with ``MEMDIO_PARITY_REQUIRE=1`` a missing extension fails hard, otherwise it
skips. reedsolo comparisons self-skip via ``pytest.importorskip``.
"""

from __future__ import annotations

import random
import struct
import string
import zlib

import pytest

import memdio_rs
from tests._parity_native import require_native

NSYM = memdio_rs.RS_NSYM      # 32 parity symbols
K = memdio_rs.RS_DATA_SIZE    # 223 data bytes per full block
BLOCK = K + NSYM              # 255

# Round-trip length ladder from the C16 task brief (task item a).
ROUNDTRIP_LENGTHS = (0, 1, 15, 31, 32, 33, 100, 222, 223, 224, 254, 255, 256, 446, 447, 500)


@pytest.fixture()
def native():
    return require_native()


def det(n: int, seed: int = 7) -> bytes:
    """Deterministic pseudo-random payload of exactly ``n`` bytes."""
    return bytes(random.Random(seed + 1000 * n).randrange(256) for _ in range(n))


def corrupt(block: bytes, positions, mask: int = 0x5A) -> bytes:
    """XOR ``mask`` into ``block`` at ``positions`` (mask != 0 => byte changes)."""
    b = bytearray(block)
    for p in positions:
        b[p] ^= mask
    return bytes(b)


def outcome(fn, data):
    """Contract-level result: ('ok', bytes) or ('ValueError',) — N2 pins class only."""
    try:
        return ("ok", fn(data))
    except ValueError:
        return ("ValueError",)


def frame_bytes(text: str) -> bytes:
    """MEM3 frame bytes (header + ECC payload) for ``text``, fallback side."""
    payload = memdio_rs.ecc_encode(memdio_rs.zlib_compress(text.encode("utf-8")))
    return memdio_rs._build_header(payload) + payload


def reframe(payload: bytes) -> bytes:
    """Header rebuilt so the CRC stays *valid* over a corrupted ``payload``."""
    header = struct.pack(
        memdio_rs.HEADER_FORMAT,
        memdio_rs.HEADER_MAGIC,
        memdio_rs.HEADER_VERSION,
        len(payload),
        memdio_rs.crc32(payload),
    )
    return header + payload


def last_block_bounds(n: int) -> tuple[int, int]:
    """(start, end) of the trailing RS block within an ``n``-byte ECC payload."""
    start = max(0, ((n - 1) // BLOCK) * BLOCK)
    return start, n


# ---------------------------------------------------------------------------
# (a) round-trip ladder: fallback == native bytes, decode restores original
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("length", ROUNDTRIP_LENGTHS)
def test_roundtrip_ladder_matches_native(native, length):
    msg = det(length)
    enc_py = memdio_rs.ecc_encode(msg)
    enc_native = native.ecc_encode(msg)
    assert enc_py == enc_native, f"ecc_encode diverges at len={length} (S4)"
    assert memdio_rs.ecc_decode(enc_py) == msg
    assert native.ecc_decode(enc_native) == msg
    # Same bytes in => same bytes out across implementations.
    assert native.ecc_decode(enc_py) == msg
    assert memdio_rs.ecc_decode(enc_native) == msg


def test_reedsolo_full_block_agreement():
    """reedsolo (when installed) agrees on full-block encode/decode.

    Only full 223-B chunks are compared: reedsolo zero-pads a SHORT final
    message to 223 before adding parity, memdio does not (see the
    ``ecc_encode`` docstring), so short-input byte equality is not a
    cross-library contract, only a within-memdio one.
    """
    reedsolo = pytest.importorskip("reedsolo")
    rs = reedsolo.RSCodec(NSYM)
    for length in (K, 2 * K, 2 * K + K):  # 223 / 446 / 669 whole blocks
        msg = det(length, seed=length)
        assert bytes(rs.encode(msg)) == memdio_rs.ecc_encode(msg)
        corrupted = corrupt(memdio_rs.ecc_encode(msg), [3, 40, 120, 230][: 1 + (length // K)])
        decoded = rs.decode(corrupted)
        payload = bytes(decoded[0]) if isinstance(decoded, tuple) else bytes(decoded)
        assert payload[: len(msg)] == msg, f"reedsolo failed to correct len={length}"


def test_reedsolo_rejects_17_symbol_errors():
    reedsolo = pytest.importorskip("reedsolo")
    rs = reedsolo.RSCodec(NSYM)
    msg = det(K)
    pos17 = list(range(0, BLOCK, 15))[:17]
    with pytest.raises(reedsolo.ReedSolomonError):
        rs.decode(corrupt(memdio_rs.ecc_encode(msg), pos17))


# ---------------------------------------------------------------------------
# (b) full 255-B block: correctable classes, hard reject, miscorrection parity
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "label,positions",
    [
        ("1-data-byte", [137]),
        ("1-parity-byte", [240]),
        ("10-parity-bytes", list(range(223, 233))),
        ("16-parity-bytes", list(range(239, 255))),
    ],
)
def test_full_block_correctable_both_sides(native, label, positions):
    msg = det(K, seed=31)
    encoded = memdio_rs.ecc_encode(msg)
    assert len(encoded) == BLOCK
    damaged = corrupt(encoded, positions)
    assert memdio_rs.ecc_decode(damaged) == msg, label
    assert native.ecc_decode(damaged) == msg, label


def test_full_block_17_symbol_errors_reject_both_sides(native):
    msg = det(K, seed=31)
    pos17 = list(range(0, BLOCK, 15))[:17]  # straddles data and parity
    damaged = corrupt(memdio_rs.ecc_encode(msg), pos17)
    with pytest.raises(ValueError):
        memdio_rs.ecc_decode(damaged)
    with pytest.raises(ValueError):
        native.ecc_decode(damaged)


def test_full_block_40_errors_accept_reject_agreement(native):
    """Beyond the correction radius outcomes must still AGREE (S4/N2).

    Beyond 16 symbol errors RS may miscorrect deterministically; the contract
    is that both implementations take the same branch and return the same
    bytes (or both raise), not that the result is the original message.
    """
    msg = det(K, seed=31)
    pos40 = list(range(0, BLOCK, 6))[:40]
    damaged = corrupt(memdio_rs.ecc_encode(msg), pos40, mask=0x9E)
    assert outcome(memdio_rs.ecc_decode, damaged) == outcome(native.ecc_decode, damaged)


# ---------------------------------------------------------------------------
# (c) trailing partial block (100-B message -> 132-B block)
# ---------------------------------------------------------------------------

PARTIAL_LEN = 100


@pytest.mark.parametrize(
    "label,positions",
    [
        ("1-data-byte", [42]),
        ("1-parity-byte", [110]),
        ("16-mixed", list(range(2, 130, 8))),  # 16 spread positions
    ],
)
def test_partial_block_correctable_both_sides(native, label, positions):
    msg = det(PARTIAL_LEN, seed=53)
    encoded = memdio_rs.ecc_encode(msg)
    assert len(encoded) == PARTIAL_LEN + NSYM  # short chunk is NOT padded
    damaged = corrupt(encoded, positions)
    assert memdio_rs.ecc_decode(damaged) == msg, label
    assert native.ecc_decode(damaged) == msg, label


def test_partial_block_unrepairable_verbatim_prefix_both_sides(native):
    """Unrepairable partial block: BOTH strip the 32-B parity suffix verbatim.

    Matches the Rust loop (lib.rs L160-198): a short block that will not
    decode is passed through minus its parity tail so the caller's CRC/zlib
    step surfaces the corruption instead of the decode hard-failing.
    """
    msg = det(PARTIAL_LEN, seed=53)
    encoded = memdio_rs.ecc_encode(msg)
    pos20 = list(range(1, 132, 7))[:20]
    damaged = corrupt(encoded, pos20, mask=0x77)
    expected = damaged[: PARTIAL_LEN]  # block[:-32], corruption left visible
    assert memdio_rs.ecc_decode(damaged) == expected
    assert native.ecc_decode(damaged) == expected


# ---------------------------------------------------------------------------
# (d) raw input <= 32 bytes: no parity present -> dropped to b""
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("length", [0, 1, 16, 31, 32])
def test_raw_short_input_dropped_both_sides(native, length):
    raw = det(length, seed=101)
    assert memdio_rs.ecc_decode(raw) == b"", f"len={length}"
    assert native.ecc_decode(raw) == b"", f"len={length}"


# ---------------------------------------------------------------------------
# (e) full-frame pipeline: signal parity, round-trip, corrupted final block
# ---------------------------------------------------------------------------

RANDOM_TEXT = "".join(
    random.Random(99).choices(string.ascii_letters + string.digits, k=1600)
)  # compresses poorly -> payload spans several full blocks
FRAME_TEXTS = (
    "",
    "hi",
    "\u03c0=3.14159 \u2014 memdio",
    "The quick brown fox jumps over the lazy dog. " * 20,
    RANDOM_TEXT,
)


@pytest.mark.parametrize("text", FRAME_TEXTS, ids=lambda t: f"len{len(t)}")
def test_frame_roundtrip_signal_parity(native, text):
    sig_py = memdio_rs.encode(text)
    sig_native = native.encode(text)
    assert sig_py == sig_native, "full-pipeline signals differ (S7)"
    assert memdio_rs.decode(sig_py) == text
    assert native.decode(sig_native) == text
    assert memdio_rs.decode(sig_native) == text  # cross-decode
    assert native.decode(sig_py) == text


@pytest.mark.parametrize("text", ["hi", RANDOM_TEXT], ids=["small", "multi-block"])
def test_frame_repairable_last_block_corruption(native, text):
    """2 flipped parity bytes in the final RS block, CRC-valid header: both
    decoders repair and return the original text."""
    frame = frame_bytes(text)
    payload = frame[memdio_rs.HEADER_SIZE :]
    damaged = corrupt(payload, [len(payload) - 2, len(payload) - 1])
    sig = memdio_rs._encode_bytes(reframe(damaged))
    assert memdio_rs.decode(sig) == text
    assert native.decode(sig) == text



@pytest.mark.parametrize("text", ["hi", RANDOM_TEXT], ids=["small", "multi-block"])
def test_frame_unrepairable_last_block_agreement(native, text):
    """25 flipped bytes in the final RS block (CRC-valid header): both
    decoders must reach the SAME verdict (S7/N2: same stage, same result).

    Live-verified outcome for this seed set is None on both sides (ECC
    failure falls back to the raw payload, zlib then rejects the garbage);
    the binding contract asserted here is the agreement itself.
    """
    frame = frame_bytes(text)
    payload = frame[memdio_rs.HEADER_SIZE :]
    start, end = last_block_bounds(len(payload))
    span = end - start
    pos = [start + (i * (span // 25 + 1)) % span for i in range(25)]
    damaged = corrupt(payload, pos, mask=0x41)
    sig = memdio_rs._encode_bytes(reframe(damaged))
    py_res = memdio_rs.decode(sig)
    native_res = native.decode(sig)
    assert py_res == native_res, "frame decode accept/reject diverged (S7)"
    assert py_res is None, "live-verified expected outcome changed: investigate"
