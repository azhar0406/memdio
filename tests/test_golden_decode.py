"""Golden decode fixtures: recorded v3 FLAC blobs must decode to exact text.

The fixtures under ``tests/fixtures/golden/`` are encoded audio blobs
recorded from the memdio 0.3.0 golden-vectors corpus (214 memories generated
from the released PyPI ``memdio==0.3.0`` package; every one verified to
decode back to its exact original UTF-8 text). Each test decodes one
recorded blob with the pure-Python v3 decoder -- the same
``_flac_blob_to_signal`` + ``MultiChannelEncoder.decode`` path that
``StorageManager.retrieve()`` uses -- and asserts the exact expected text
and the golden SHA-256 of the decoded text.

No network access and no embedding model: decode only.
"""

import hashlib
import json
from pathlib import Path

import pytest

from memdio.core.multichannel import MultiChannelEncoder
from memdio.core.storage import _flac_blob_to_signal

FIXTURE_DIR = Path(__file__).parent / "fixtures" / "golden"
MANIFEST_PATH = FIXTURE_DIR / "manifest.json"

MAX_ENTRIES = 60  # fixture budget agreed for Task V
MAX_TOTAL_BYTES = 300_000  # "under 300 KB" interpreted as the strictest reading

with MANIFEST_PATH.open(encoding="utf-8") as fh:
    MANIFEST = json.load(fh)

ENTRIES = MANIFEST["entries"]


def fixture_total_bytes() -> int:
    """Sum of all fixture file bytes (manifest, README, blobs)."""
    total = 0
    for p in sorted(FIXTURE_DIR.rglob("*")):
        if p.is_file():
            total += p.stat().st_size
    return total


def test_manifest_budget() -> None:
    """Fixture stays inside its agreed budget (<=60 entries, <300 KB)."""
    assert MANIFEST["schema"] == "memdio-golden-decode-fixture/1"
    assert 0 < len(ENTRIES) <= MAX_ENTRIES
    assert fixture_total_bytes() < MAX_TOTAL_BYTES
    # every entry points at an existing blob file inside the fixture dir
    for e in ENTRIES:
        blob = (FIXTURE_DIR / e["file"]).resolve()
        assert blob.is_file()
        assert FIXTURE_DIR in blob.parents


def test_fixture_covers_required_text_kinds() -> None:
    """Short, long, non-ASCII and punctuation-heavy text must all be covered."""
    texts = {e["vector_id"]: e["expected_text"] for e in ENTRIES}
    assert any(len(t) <= 40 for t in texts.values()), "short text missing"
    assert any(len(t) >= 200 for t in texts.values()), "long text missing"
    assert any(any(ord(c) > 127 for c in t) for t in texts.values()), "non-ASCII text missing"
    # Punctuation coverage: at least one multi-character entry whose text is
    # punctuation-dense (>= 4 punctuation chars, >= 15 % of the text), and at
    # least one pure-punctuation micro entry.
    punct = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")

    def pstats(t: str) -> tuple[int, float]:
        n = sum(1 for c in t if c in punct)
        return n, (n / len(t) if t else 0.0)

    dense = [
        t for t in texts.values() if len(t) >= 10 and pstats(t)[0] >= 4 and pstats(t)[1] >= 0.15
    ]
    assert dense, "punctuation-heavy text missing"
    assert any(t and all(c in punct for c in t) and len(t) < 10 for t in texts.values()), (
        "pure-punctuation entry missing"
    )


@pytest.mark.parametrize(
    "entry",
    ENTRIES,
    ids=[e["vector_id"] for e in ENTRIES],
)
def test_golden_blob_decodes_to_exact_text(entry: dict) -> None:
    """Each recorded blob decodes to its golden text, byte for byte."""
    blob = (FIXTURE_DIR / entry["file"]).read_bytes()

    # Blob integrity: bytes must be the recorded golden FLAC blob.
    assert hashlib.sha256(blob).hexdigest() == entry["flac_sha256"]
    assert len(blob) == entry["flac_bytes"]

    # Decode with the pure-Python v3 decoder (StorageManager.retrieve path).
    assert entry["encoder_version"] == 3
    signal, sample_rate = _flac_blob_to_signal(blob)
    decoded = MultiChannelEncoder(sample_rate=sample_rate).decode(signal)

    # Exact expected text and golden hash of the decoded text.
    assert decoded == entry["expected_text"]
    assert hashlib.sha256(decoded.encode("utf-8")).hexdigest() == (entry["expected_sha256"])
