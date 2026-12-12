"""Byte parity and determinism guards for the Python codec implementations."""

from __future__ import annotations

import hashlib
import json
import os
import random
import subprocess
import sys
from pathlib import Path

import pytest

from memdio.core.ecc import ReedSolomonECC
from memdio_rs import ecc_encode as handrolled_ecc_encode

from tests._parity_native import require_native

ROOT = Path(__file__).resolve().parents[1]
GOLDENS_PATH = ROOT / "tests" / "parity_vectors" / "codec_vectors.json"
sys.path.insert(0, str(ROOT / "memdio-rs" / "bench"))
from run_repeats import codec_order, derive_seed, shuffle_cells  # noqa: E402

# Gate document used by the Phase 4 seed derivation. Overridden when the H1
# golden file pins its own `bench_gate_hex` input.
DEFAULT_GATE_BYTES = b'{"gate":"phase5","version":1}\n'
_MISSING = object()


def _native_module():
    """Load the compiled extension through the shared H1b gate.

    ``require_native`` owns the ``MEMDIO_PARITY_REQUIRE`` vocabulary
    (``1/true/yes/on``): a required-but-absent extension raises, never skips.
    """
    native = require_native()
    for name in ("ecc_encode", "ecc_decode", "crc32", "zlib_compress"):
        assert hasattr(native, name), f"native extension does not expose {name}"
    return native


def _load_bench_goldens() -> dict:
    """Read the H1 golden book; fail closed while H1a is in flight."""
    if not GOLDENS_PATH.is_file():
        pytest.fail(
            f"H1 golden file is required for bench-ordering determinism but is "
            f"absent: {GOLDENS_PATH}. Fail-closed by design (no hardcoded "
            f"fallback, no skip): run `python memdio-rs/tests/gen_parity_goldens.py` "
            f"first."
        )
    with GOLDENS_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _find_golden(obj, key: str):
    """Return the first value for ``key`` anywhere in the golden book."""
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for value in obj.values():
            found = _find_golden(value, key)
            if found is not _MISSING:
                return found
    elif isinstance(obj, list):
        for value in obj:
            found = _find_golden(value, key)
            if found is not _MISSING:
                return found
    return _MISSING


def _require_golden(book: dict, key: str):
    value = _find_golden(book, key)
    if value is _MISSING:
        pytest.fail(
            f"{GOLDENS_PATH} has no {key!r} entry; the bench-ordering golden "
            f"contract (plan §3.4) is not satisfied"
        )
    return value


def _golden_gate_bytes(book: dict) -> bytes:
    raw = _find_golden(book, "bench_gate_hex")
    if isinstance(raw, str) and raw:
        return bytes.fromhex(raw[2:] if raw.startswith("0x") else raw)
    raw = _find_golden(book, "bench_gate")
    if isinstance(raw, str):
        return raw.encode("utf-8")
    return DEFAULT_GATE_BYTES


def _golden_codec_orders(book: dict):
    """Return the golden ``codec_order(1)`` and ``codec_order(2)`` lists."""
    raw = _require_golden(book, "codec_order")
    if isinstance(raw, dict):
        first = raw.get("1", raw.get(1, raw.get("round1")))
        second = raw.get("2", raw.get(2, raw.get("round2")))
        if isinstance(first, list) and isinstance(second, list):
            return first, second
    if isinstance(raw, list):
        if len(raw) == 2 and all(isinstance(item, list) for item in raw):
            return raw[0], raw[1]
    pytest.fail(
        f"{GOLDENS_PATH} codec_order entry is not a pair of round orders: {raw!r}"
    )


def test_ecc_reedsolo_equals_handrolled():
    """Pin reedsolo and the hand-rolled RS(255,223) encoder byte for byte."""
    rng = random.Random(0x5EED)
    inputs = [
        b"",
        b"\xa5",
        bytes(range(223)),
        bytes((i * 13) % 256 for i in range(224)),
        bytes((i * 29 + 7) % 256 for i in range(300)),
        bytes((i * 37 + 11) % 256 for i in range(1000)),
        rng.randbytes(64),
    ]
    reedsolo = ReedSolomonECC()
    for payload in inputs:
        assert reedsolo.encode(payload) == handrolled_ecc_encode(payload)

    payload = bytes((i * 17 + 3) % 256 for i in range(300))
    assert len(reedsolo.encode(payload)) == 364
    assert len(handrolled_ecc_encode(payload)) == 364


def _fresh_process_digest(payload: bytes) -> str:
    """Hash the complete codec chain for ``payload`` in a clean interpreter."""
    script = r'''
import hashlib
import struct
import sys
import zlib
from memdio.core.ecc import ReedSolomonECC
from memdio.core.multichannel import MultiChannelEncoder
from memdio.core.encoder import BinaryEncoder
from memdio_rs import _decode_bytes, _encode_bytes

payload = bytes.fromhex(sys.argv[1])
compressed = zlib.compress(payload, level=6)
ecc = ReedSolomonECC().encode(compressed)
header = struct.pack("<4sBII", b"MEM3", 2, len(ecc), zlib.crc32(ecc) & 0xffffffff)
framed = header + ecc
assert zlib.decompress(ReedSolomonECC().decode(ecc)) == payload
# MEM3 encode/decode at the framed-byte layer (works for arbitrary bytes).
mem_signal = _encode_bytes(framed)
assert _decode_bytes(mem_signal) == framed
# Production text encoder + MC3M framing determinism on a stable text form.
text = payload.hex()
encoder = BinaryEncoder()
signal = encoder.encode(text)
assert encoder.decode(signal) == text
mc3m = MultiChannelEncoder()._prepare_data(text)
mem_signal_bytes = struct.pack(f"<{len(mem_signal)}d", *mem_signal)
print(hashlib.sha256(
    header + compressed + ecc + framed + mem_signal_bytes + signal.tobytes() + mc3m
).hexdigest())
'''
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    completed = subprocess.run(
        [sys.executable, "-c", script, payload.hex()],
        cwd=ROOT,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


DETERMINISM_PAYLOADS = {
    "C1": b"\xa5",
    "C2": random.Random(0xC2).randbytes(222),
    "C3": random.Random(0xC3).randbytes(64),
}


def test_codec_fresh_processes_have_identical_sha256():
    """R6: two fresh processes produce identical hashes for C1/C2/C3."""
    for label, payload in DETERMINISM_PAYLOADS.items():
        first = _fresh_process_digest(payload)
        second = _fresh_process_digest(payload)
        assert first == second, f"{label}: fresh-process sha256 differs"


def test_bench_ordering_matches_h1_goldens():
    """Plan §3.4: seed/order/codec_order compare against the H1 golden file."""
    book = _load_bench_goldens()

    gate_bytes = _golden_gate_bytes(book)
    seed = derive_seed(gate_bytes)
    assert seed == _require_golden(book, "bench_seed")

    cells = ["mac", "agent37", "local"]
    assert shuffle_cells(cells, seed) == _require_golden(book, "bench_order")

    round1, round2 = _golden_codec_orders(book)
    assert codec_order(1) == round1
    assert codec_order(2) == round2


def test_native_ecc_matches_both_python_implementations():
    native = _native_module()
    rng = random.Random(0x5EED)
    inputs = [
        b"",
        b"\xa5",
        bytes(range(223)),
        bytes((i * 13) % 256 for i in range(224)),
        bytes((i * 29 + 7) % 256 for i in range(300)),
        bytes((i * 37 + 11) % 256 for i in range(1000)),
        rng.randbytes(64),
    ]
    for payload in inputs:
        expected = handrolled_ecc_encode(payload)
        assert native.ecc_encode(payload) == expected
        assert ReedSolomonECC().encode(payload) == expected
    payload = bytes((i * 17 + 3) % 256 for i in range(300))
    assert len(native.ecc_encode(payload)) == 364
