#!/usr/bin/env python3
"""Phase 5 golden-vector generator (H1a: full C0–C6 + bench seed/order goldens).

Builds per-surface goldens (ruling B, decisions.md L127–142: per-surface exact
assertions, never a concatenated blob) for the C0 (empty), C1 (single byte /
one character), C2 (block/segment-aligned + MC3M 3-byte frames), C3 (fixed-seed
random), C4 (adversarial clean/corruption/malformed), C5 (unicode) and C6
(1 MiB byte-layer-only) vector classes and writes:

* ``tests/parity_vectors/codec_vectors.json`` — goldens + metadata
  (zlib_version, python_version, platform) + bench seed/order goldens
  (``bench_seed``, ``bench_order``, ``codec_order``, ``bench_gate_hex``).
* ``tests/parity_vectors/signals.bin`` — compact binary sidecar holding the
  peak-normalized float64 signals as raw little-endian f64 bytes, referenced
  from the JSON by ``offset``/``length`` (bytes) and protected by the JSON's
  ``signals_sha256``.
* ``memdio-rs/tests/parity_goldens.rs`` — ``pub const GOLDEN_<SURFACE>_<ID>:
  &[u8]`` + ``_SHA256: &str`` for every byte surface; signal surfaces are
  ``pub const GOLDEN_SIGNAL_<ID>_OFFSET: usize`` / ``_LEN: usize`` /
  ``_SHA256: &str`` against ``include_bytes!("../tests/parity_vectors/signals.bin")``
  resolved from the crate's ``tests/`` directory.

Size rules (review b6794ce0 blocking 1):
* C6 (1 MiB): **no signal golden at all** — plan §2.2/OQ-4 make it byte-layer
  only; the tests compare signals live, never golden-at-rest.
* All other signal pins live in ``signals.bin`` (raw f64 LE), not hex.

Bench goldens (review b6794ce0 blocking 2), mirroring
``tests/test_codec_determinism.py::test_bench_ordering_matches_h1_goldens``:

* ``bench_gate_hex``   — the pinned gate JSON bytes
  (``b'{"gate":"phase5","version":1}\\n'``, the test's ``DEFAULT_GATE_BYTES``).
* ``bench_seed``       — ``derive_seed(gate_bytes)`` = first 8 hex chars of
  sha256(gate) as int (mirrors ``run_repeats.py::derive_seed``).
* ``bench_order``      — ``shuffle_cells(["mac","agent37","local"], seed)``
  (deterministic Fisher–Yates, mirrors ``run_repeats.py::shuffle_cells``).
* ``codec_order``      — ``{"1": codec_order(1), "2": codec_order(2)}``
  (``["python","rust"]`` / ``["rust","python"]``).

Usage:
    python memdio-rs/tests/gen_parity_goldens.py           # (re)generate
    python memdio-rs/tests/gen_parity_goldens.py --check   # exit 1 on drift

Run from the repository root (or with the venv python) so the memdio package
resolves.
"""

from __future__ import annotations

import hashlib
import json
import re
import platform
import random
import struct
import sys
import zlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

import memdio_rs  # noqa: E402
from memdio.core.ecc import ReedSolomonECC  # noqa: E402
from memdio.core.encoder import (  # noqa: E402
    HEADER_FORMAT,
    HEADER_MAGIC,
    HEADER_VERSION,
)
from memdio.core.multichannel import MultiChannelEncoder  # noqa: E402

VECTORS_JSON = REPO_ROOT / "tests" / "parity_vectors" / "codec_vectors.json"
SIGNALS_BIN = REPO_ROOT / "tests" / "parity_vectors" / "signals.bin"
GOLDENS_RS = REPO_ROOT / "memdio-rs" / "tests" / "parity_goldens.rs"

# --- Vector classes (C0–C6) --------------------------------------------------


def _fixed_bytes(length: int, seed: int) -> bytes:
    """Committed-style fixed-seed vector (never ``os.urandom``).

    Mirrors ``tests/test_codec_parity_matrix.py::_fixed_bytes`` so the generator
    and the test suite derive byte-identical payloads.
    """
    return random.Random(seed).randbytes(length)


def _deterministic_1mib() -> bytes:
    return bytes(((i * 31 + 7) & 0xFF) for i in range(1 << 20))


TEXT_VECTORS = [
    ("C0_EMPTY", ""),
    ("C1_A", "A"),
]
BYTE_VECTORS = [
    ("C1_B00", b"\x00"),
    ("C1_BFF", b"\xff"),
]
# C2 — block/segment-aligned byte payloads (test derives them with seeds
# 20_000 + index over lengths 222/223/224/255/446/669; keep both in sync).
C2_LENGTHS = (222, 223, 224, 255, 446, 669)
C2_SEED_BASE = 20_000
# C2 MC3M slot-aligned texts (same corpus as the test's C2 MC3M cell).
C2_MC3M_TEXTS = [
    ("C2_MC3M_EMPTY", ""),
    ("C2_MC3M_A", "A"),
    ("C2_MC3M_AB", "AB"),
    ("C2_MC3M_ABC", "ABC"),
    ("C2_MC3M_ABCABC", "abcabc"),
    ("C2_MC3M_X60", "x" * 60),
    ("C2_MC3M_Y63", "y" * 63),
]
# C3 — fixed-seed random (lengths/seeds must mirror the test's C3 cell).
C3_VECTORS = [(64, 30_064), (4096, 34_096)]
# C4 — clean adversarial byte vectors (same payloads as the test's C4 cell).
C4_CLEAN_VECTORS = [
    ("C4_ALLBYTE_X8", bytes(range(256)) * 8),
    ("C4_ZERO_RUN", b"\x00" * 1024),
    ("C4_FF_RUN", b"\xff" * 1024),
    ("C4_ALTERNATING", b"\x00\xff" * 512),
    ("C4_TWO_BLOCKS", _fixed_bytes(400, seed=50_400)),
    ("C4_FOUR_BLOCKS", _fixed_bytes(800, seed=50_800)),
]
# C4 — corruption probes: errors injected into the first RS block of a clean
# frame (1/8/16 correctable, 17 uncorrectable; seeds mirror the test cell).
C4_CORRUPTION_VECTORS = [(400, 60_400), (800, 60_800), (800, 61_800)]
C4_CORRUPTION_ERRORS = (1, 8, 16, 17)
# C4 — malformed blobs derived from a probe frame (same recipe as the test).
C4_MALFORMED_PROBE_TEXT = "malformed-input-probe"
# C5 — unicode text corpus (same as the test's C5 tuple, plus a name tag).
C5_TEXTS = [
    ("C5_MEMOIRE", "mémoire"),
    ("C5_CJK", "日本語"),
    ("C5_EMOJI", "😀"),
    ("C5_COMBINING", "e\u0301"),
    ("C5_RTL", "مرحبا"),
    ("C5_EMBEDDED_NUL", "a\x00b"),
    ("C5_U1F3B6", "𝄞"),
]

# --- Bench seed/order goldens (plan §3.4 / H3b determinism contract) ---------

BENCH_GATE_BYTES = b'{"gate":"phase5","version":1}\n'  # test DEFAULT_GATE_BYTES
BENCH_CELLS = ["mac", "agent37", "local"]


def bench_seed(gate_bytes: bytes) -> int:
    """Mirror ``run_repeats.py::derive_seed``: first 8 hex of sha256(gate)."""
    return int(hashlib.sha256(gate_bytes).hexdigest()[:8], 16)


def bench_order(seed: int) -> list[str]:
    """Mirror ``run_repeats.py::shuffle_cells`` Fisher–Yates over the cells."""
    out = list(BENCH_CELLS)
    rnd = random.Random(int(seed))
    for i in range(len(out) - 1, 0, -1):
        j = rnd.randint(0, i)
        out[i], out[j] = out[j], out[i]
    return out


def codec_order(round_no: int) -> list[str]:
    """Mirror ``run_repeats.py::codec_order``: flips by round parity."""
    return ["python", "rust"] if round_no % 2 == 1 else ["rust", "python"]


# --- Codec golden builders ---------------------------------------------------


def mem3_header(payload: bytes) -> bytes:
    crc = zlib.crc32(payload) & 0xFFFFFFFF
    return struct.pack(HEADER_FORMAT, HEADER_MAGIC, HEADER_VERSION, len(payload), crc)


def mc3m_slots(framed: bytes) -> list[list[int]]:
    """3-byte chunks -> four 6-bit values (zero-padded final chunk).

    Mirrors ``MultiChannelEncoder._bytes_to_slots`` / Rust
    ``mc3m_bytes_to_slots``: the final short chunk is zero-padded to 3 bytes
    before packing, so slots are always valid for any framed length.
    """
    slots: list[list[int]] = []
    for i in range(0, len(framed), 3):
        chunk = framed[i : i + 3]
        full = chunk + b"\x00" * (3 - len(chunk))
        bits = (full[0] << 16) | (full[1] << 8) | full[2]
        slots.append([(bits >> 18) & 0x3F, (bits >> 12) & 0x3F, (bits >> 6) & 0x3F, bits & 0x3F])
    return slots


class SignalSidecar:
    """Accumulates little-endian f64 signal blobs; flushed to signals.bin."""

    def __init__(self) -> None:
        self._buf = bytearray()
        self.refs: dict[str, dict] = {}

    def add(self, vector_id: str, signal: list[float]) -> None:
        blob = struct.pack(f"<{len(signal)}d", *signal)
        offset = len(self._buf)
        self._buf.extend(blob)
        self.refs[vector_id] = {
            "offset": offset,
            "length": len(blob),
            "samples": len(signal),
            "sha256": hashlib.sha256(blob).hexdigest(),
        }

    @property
    def data(self) -> bytes:
        return bytes(self._buf)


def build_goldens() -> tuple[dict, SignalSidecar]:
    """Per-surface goldens for C0–C6, keyed ``<surface>_<id>``.

    Signal surfaces are NOT inlined: each vector that needs a pin gets
    ``SIGNAL_REF`` pointing into the sidecar; C6 gets none at all (§2.2).
    """
    ecc = ReedSolomonECC()
    mc = MultiChannelEncoder()
    sidecar = SignalSidecar()
    out: dict[str, dict] = {}

    def add_text_surface(vid: str, text: str) -> None:
        raw = text.encode("utf-8")
        compressed = zlib.compress(raw, level=6)
        rs = ecc.encode(compressed)
        header = mem3_header(rs)
        framed = header + rs
        mc3m_framed = mc._prepare_data(text)
        out[vid] = {
            "text": text,
            "HEADER": header.hex(),
            "ZLIB": compressed.hex(),
            "RS": rs.hex(),
            "FRAMED": framed.hex(),
            "MC3M_FRAMED": mc3m_framed.hex(),
            "MC3M_SLOTS": mc3m_slots(mc3m_framed),
        }

    def add_byte_surfaces(vid: str, payload: bytes, pin_signal: bool = False) -> dict:
        compressed = zlib.compress(payload, level=6)
        rs = ecc.encode(compressed)
        header = mem3_header(rs)
        framed = header + rs
        out[vid] = {
            "bytes": payload.hex(),
            "HEADER": header.hex(),
            "ZLIB": compressed.hex(),
            "RS": rs.hex(),
            "FRAMED": framed.hex(),
        }
        if pin_signal:
            # Compact binary pin: the normalized signal goes into the sidecar
            # (raw LE f64), referenced by offset/length — never hex-inlined,
            # and never at all for C6 (§2.2 byte-layer-only).
            signal = memdio_rs._encode_bytes(framed)
            sidecar.add(vid, signal)
            out[vid]["SIGNAL_REF"] = vid
        return {"framed": framed, "rs": rs}

    # C0 / C1 text vectors (existing ids unchanged).
    for vid, text in TEXT_VECTORS:
        add_text_surface(vid, text)

    # C1 byte vectors (existing ids unchanged; compact signal pins).
    for vid, payload in BYTE_VECTORS:
        add_byte_surfaces(vid, payload, pin_signal=True)

    # C2 — block/segment-aligned byte payloads (byte layer only in goldens).
    for index, length in enumerate(C2_LENGTHS):
        add_byte_surfaces(f"C2_B{length}", _fixed_bytes(length, seed=C2_SEED_BASE + index))

    # C2 — MC3M slot-aligned text frames.
    for vid, text in C2_MC3M_TEXTS:
        mc3m_framed = mc._prepare_data(text)
        out[vid] = {
            "text": text,
            "MC3M_FRAMED": mc3m_framed.hex(),
            "MC3M_SLOTS": mc3m_slots(mc3m_framed),
        }

    # C3 — fixed-seed random byte payloads.
    for length, seed in C3_VECTORS:
        add_byte_surfaces(f"C3_RAND{length}", _fixed_bytes(length, seed=seed))

    # C4 — clean adversarial vectors.
    for vid, payload in C4_CLEAN_VECTORS:
        add_byte_surfaces(vid, payload)

    # C4 — corrupted-first-RS-block probes: pin the clean RS frame, the
    # corrupted blob, and the exact corrected (original) bytes both decoders
    # must produce; 17-symbol corruption must be recorded as uncorrectable.
    for length, seed in C4_CORRUPTION_VECTORS:
        clean = _fixed_bytes(length, seed=seed)
        compressed = zlib.compress(clean, level=6)
        rs = ecc.encode(compressed)
        original = compressed
        for errors in C4_CORRUPTION_ERRORS:
            corrupted = _corrupt_first_block(rs, errors)
            vid = f"C4_CORRUPT_{length}_{errors}"
            out[vid] = {
                "RS_CLEAN": rs.hex(),
                "RS_CORRUPTED": corrupted.hex(),
                "CORRECTED_EXPECTED": original.hex(),
                "ERRORS": errors,
            }

    # C4 — malformed blobs (derived from a valid probe frame).
    probe_framed = mem3_header(
        ecc.encode(zlib.compress(C4_MALFORMED_PROBE_TEXT.encode("utf-8"), level=6))
    )
    for vid, blob in _malformed_variants(probe_framed).items():
        out[vid] = {"BLOB": blob.hex(), "MALFORMED": True}

    # C5 — unicode text corpus.
    for vid, text in C5_TEXTS:
        add_text_surface(vid, text)

    # C6 — 1 MiB deterministic byte payload: byte layer only, NO signal
    # golden at all (plan §2.2 / review b6794ce0 blocking 1).
    add_byte_surfaces("C6_1MIB", _deterministic_1mib())

    return out, sidecar


def _corrupt_first_block(clean_rs: bytes, errors: int) -> bytes:
    corrupted = bytearray(clean_rs)
    for index in range(errors):
        corrupted[index] ^= 0xFF
    return bytes(corrupted)


def _malformed_variants(base: bytes) -> dict[str, bytes]:
    header_size = struct.calcsize(HEADER_FORMAT)
    rs = base[header_size:]
    return {
        "C4_MALFORMED_TRUNC12": base[:12],
        "C4_MALFORMED_BAD_MAGIC": b"MEM4" + base[4:],
        "C4_MALFORMED_BAD_VERSION": base[:4] + bytes([3]) + base[5:],
        "C4_MALFORMED_LENGTH_OVERRUN": base[:5] + struct.pack("<I", len(rs) + 64) + base[9:],
        "C4_MALFORMED_CRC_FLIP": base[:9] + bytes([base[9] ^ 0xFF]) + base[10:],
    }


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rustfmt_text(text: str) -> str:
    """Format generated Rust with rustfmt (in-place via a temp file).

    Falls back to a deterministic internal wrapper (arrays chunked at 12
    elements per line) only when the rustfmt binary is unavailable.
    """
    import shutil
    import subprocess
    import tempfile

    if shutil.which("rustfmt"):
        with tempfile.NamedTemporaryFile("w", suffix=".rs", delete=False) as fh:
            fh.write(text)
            path = Path(fh.name)
        try:
            subprocess.run(
                ["rustfmt", "--edition", "2021", str(path)],
                check=True,
                capture_output=True,
            )
            return path.read_text()
        finally:
            path.unlink(missing_ok=True)
    # Deterministic fallback: wrap `= &[...]` array literals 12 elements/line.
    out_lines = []
    for line in text.splitlines():
        m = re.match(r"^(pub const \S+: &\[u8\] = &\[)(.*)(\];)$", line)
        if m and len(line) > 100:
            head, body, tail = m.groups()
            items = body.split(", ")
            for i in range(0, len(items), 12):
                chunk = ", ".join(items[i : i + 12])
                prefix = head if i == 0 else "    "
                suffix = tail if i + 12 >= len(items) else ","
                out_lines.append(f"{prefix}{chunk}{suffix}")
        else:
            out_lines.append(line)
    return "\n".join(out_lines) + "\n"


def render_rust(goldens: dict, sidecar: SignalSidecar) -> str:
    lines = [
        "// GENERATED by memdio-rs/tests/gen_parity_goldens.py — do not edit.",
        "// H1a: C0–C6 per-surface goldens (ruling B, per-surface assertions).",
        "// Signal surfaces reference tests/parity_vectors/signals.bin via OFFSET/LEN",
        '// + include_bytes!: no hex-inlined floats (review b6794ce0 blocking 1).',
        "",
        'pub const SIGNALS_BIN: &[u8] = include_bytes!("../../tests/parity_vectors/signals.bin");',
        "",
    ]
    for vid, surfaces in goldens.items():
        for surface, value in surfaces.items():
            if surface == "MALFORMED":
                continue  # flag, not a surface
            if surface == "MC3M_SLOTS":
                flat = [v for slot in value for v in slot]
                name = f"GOLDEN_MC3M_SLOTS_{vid}"
                lines.append(f"pub const {name}: &[u8] = &[{', '.join(map(str, flat))}];")
                lines.append(f"pub const {name}_SHA256: &str = \"{sha256_hex(bytes(flat))}\";")
            elif surface == "SIGNAL_REF":
                ref = sidecar.refs[value]
                lines.append(f"pub const GOLDEN_SIGNAL_{vid}_OFFSET: usize = {ref['offset']};")
                lines.append(f"pub const GOLDEN_SIGNAL_{vid}_LEN: usize = {ref['length']};")
                lines.append(f"pub const GOLDEN_SIGNAL_{vid}_SAMPLES: usize = {ref['samples']};")
                lines.append(f"pub const GOLDEN_SIGNAL_{vid}_SHA256: &str = \"{ref['sha256']}\";")
            elif surface in ("SIGNAL_LEN", "text", "bytes", "ERRORS"):
                continue
            elif surface in ("RS_CLEAN", "RS_CORRUPTED", "CORRECTED_EXPECTED", "BLOB"):
                # hex-valued auxiliary surfaces (corruption probes, malformed
                # blobs) rendered under their own surface names.
                blob = bytes.fromhex(value)
                name = f"GOLDEN_{surface}_{vid}"
                lines.append(f"pub const {name}: &[u8] = &[{', '.join(map(str, blob))}];")
                lines.append(f"pub const {name}_SHA256: &str = \"{sha256_hex(blob)}\";")
            else:
                blob = bytes.fromhex(value)
                name = f"GOLDEN_{surface}_{vid}"
                lines.append(f"pub const {name}: &[u8] = &[{', '.join(map(str, blob))}];")
                lines.append(f"pub const {name}_SHA256: &str = \"{sha256_hex(blob)}\";")
            lines.append("")
    return "\n".join(lines)


def build_document(goldens: dict, sidecar: SignalSidecar) -> dict:
    seed = bench_seed(BENCH_GATE_BYTES)
    return {
        "metadata": {
            "zlib_version": zlib.ZLIB_VERSION,
            "python_version": sys.version,
            "platform": platform.platform(),
            "generator": "memdio-rs/tests/gen_parity_goldens.py v2 (H1a-final, C0-C6 + bench)",
            "signal_sidecar": "tests/parity_vectors/signals.bin",
            "signals_sha256": sha256_hex(sidecar.data),
        },
        "bench": {
            "bench_gate_hex": BENCH_GATE_BYTES.hex(),
            "bench_seed": seed,
            "bench_order": bench_order(seed),
            "codec_order": {"1": codec_order(1), "2": codec_order(2)},
        },
        "signal_refs": sidecar.refs,
        "vectors": goldens,
    }


def stable_document(document: dict) -> dict:
    """Keep parity inputs while excluding host-dependent provenance metadata."""
    metadata = document.get("metadata", {})
    return {
        "vectors": document.get("vectors"),
        "signal_refs": document.get("signal_refs"),
        "bench": document.get("bench"),
        "metadata": {
            key: metadata[key]
            for key in ("generator", "signal_sidecar", "signals_sha256")
            if key in metadata
        },
    }


def rust_tokens(source: str) -> list[str]:
    """Lex generated Rust enough to ignore comments, whitespace and array commas.

    Token spellings, including contents of string/character/raw-string
    literals, are retained exactly so changes to constants remain observable.
    """
    tokens: list[str] = []
    i = 0
    length = len(source)
    while i < length:
        if source[i].isspace():
            i += 1
            continue
        if source.startswith("//", i):
            newline = source.find("\n", i + 2)
            i = length if newline < 0 else newline + 1
            continue
        if source.startswith("/*", i):
            depth = 1
            i += 2
            while i < length and depth:
                if source.startswith("/*", i):
                    depth += 1
                    i += 2
                elif source.startswith("*/", i):
                    depth -= 1
                    i += 2
                else:
                    i += 1
            if depth:
                raise ValueError("unterminated Rust block comment")
            continue

        # Raw strings: r"...", r#"..."#, and their byte-string forms.
        token_start = i
        if source.startswith("br", i):
            raw_start = i + 2
        elif source.startswith("r", i):
            raw_start = i + 1
        else:
            raw_start = -1
        if raw_start >= 0:
            quote = source.find('"', raw_start)
            if quote >= 0 and all(char == "#" for char in source[raw_start:quote]):
                hashes = source[raw_start:quote]
                closing = '"' + hashes
                end = source.find(closing, quote + 1)
                if end < 0:
                    raise ValueError("unterminated Rust raw string")
                i = end + len(closing)
                tokens.append(source[token_start:i])
                continue

        # Ordinary and byte string/character literals, retaining escapes.
        quote_index = i + 1 if source[i] == "b" and i + 1 < length and source[i + 1] in "\"'" else i
        if source[quote_index] in "\"'":
            quote = source[quote_index]
            end = quote_index + 1
            escaped = False
            while end < length:
                char = source[end]
                if char == "\n" and quote == "'":
                    break
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == quote:
                    end += 1
                    break
                end += 1
            if end <= length and end > quote_index + 1 and source[end - 1] == quote:
                tokens.append(source[i:end])
                i = end
                continue

        # Identifiers and numeric literals are retained as one spelling.
        if source[i].isalnum() or source[i] == "_":
            end = i + 1
            while end < length and (source[end].isalnum() or source[end] == "_"):
                end += 1
            tokens.append(source[i:end])
            i = end
            continue

        tokens.append(source[i])
        i += 1

    # Rust permits a trailing comma in array literals; normalize only the
    # comma immediately before a closing square bracket.
    return [
        token
        for index, token in enumerate(tokens)
        if not (token == "," and index + 1 < len(tokens) and tokens[index + 1] == "]")
    ]


def generate() -> None:
    goldens, sidecar = build_goldens()
    SIGNALS_BIN.parent.mkdir(parents=True, exist_ok=True)
    SIGNALS_BIN.write_bytes(sidecar.data)
    doc = build_document(goldens, sidecar)
    VECTORS_JSON.write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    GOLDENS_RS.write_text(rustfmt_text(render_rust(goldens, sidecar)), encoding="utf-8")


def check() -> int:
    """Regenerate in memory and compare only stable JSON/Rust-token content."""
    goldens, sidecar = build_goldens()
    want_json = build_document(goldens, sidecar)
    want_rs = rustfmt_text(render_rust(goldens, sidecar))
    drift = 0
    got_json = None
    if VECTORS_JSON.exists():
        try:
            got_json = json.loads(VECTORS_JSON.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            print(f"INVALID JSON: {VECTORS_JSON}: {error}", file=sys.stderr)
            drift = 1
    if got_json is None or stable_document(want_json) != stable_document(got_json):
        print(f"DRIFT: {VECTORS_JSON}", file=sys.stderr)
        drift = 1
    got_rs = GOLDENS_RS.read_text(encoding="utf-8") if GOLDENS_RS.exists() else "<missing>"
    try:
        rust_drift = rust_tokens(want_rs) != rust_tokens(got_rs)
    except ValueError as error:
        print(f"INVALID RUST GOLDENS: {GOLDENS_RS}: {error}", file=sys.stderr)
        rust_drift = True
    if rust_drift:
        print(f"DRIFT: {GOLDENS_RS}", file=sys.stderr)
        drift = 1
    got_bin = SIGNALS_BIN.read_bytes() if SIGNALS_BIN.exists() else b"<missing>"
    if sidecar.data != got_bin:
        print(f"DRIFT: {SIGNALS_BIN}", file=sys.stderr)
        drift = 1
    if drift:
        print(
            "--check FAILED: regenerate with gen_parity_goldens.py (never edit goldens by hand)",
            file=sys.stderr,
        )
    else:
        print("--check OK: no drift")
    return drift


def main() -> int:
    if "--check" in sys.argv[1:]:
        return check()
    generate()
    print(f"wrote {VECTORS_JSON}")
    print(f"wrote {SIGNALS_BIN}")
    print(f"wrote {GOLDENS_RS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
