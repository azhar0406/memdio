"""Loader opt-in contract and golden framed-byte parity for ``MEMDIO_USE_RUST``.

This is the H4/P5-E deliverable. It exercises the single import point for
memdio's Rust-accelerated codecs, ``memdio_rs._loader`` (see
``plans/phase5-rust-parity-plan.md`` §1.3, row **N3**): the loader selects the
compiled ``memdio_rs_native`` extension only when the user opts in *and* the
extension is importable and passes its own round-trip self-check, and otherwise
falls back to the bundled pure-Python ``memdio_rs`` package.

The suite asserts, for every documented value of the opt-in
(``unset``/``0``/``1``/``true``/``yes``/``on``/``foo``):

* ``backend()`` is structurally exactly ``"rust"`` or ``"python-fallback"``;
* ``using_rust()`` is a bool consistent with ``backend()``;
* ``fallback_reason()`` is ``None`` when Rust is active and a non-empty string
  otherwise;
* the active backend produces the same golden MEM3 frame as the pure-Python
  reference (both paths byte-identical, contract **N3**);
* when ``memdio_rs_native`` *is* importable in the test interpreter, an opt-in
  run must actually **select** the Rust backend (``backend() == "rust"``) in the
  same interpreter/environment — a silent fallback is a failure there, not an
  allowed outcome (``test_native_present_opt_in_selects_rust_and_frames_match``);

and proves the cases do not leak environment into one another: each case is
evaluated in an isolated subprocess with a controlled environment, and neither
the subprocesses nor the parent process leave ``MEMDIO_USE_RUST`` (or any
helper variable) mutated behind them.

Only this file is produced by H4b; ``tests/test_codec_parity_matrix.py`` is out
of scope for this task.
"""

from __future__ import annotations

import json
import os
import struct
import subprocess
import sys

import pytest

# ---------------------------------------------------------------------------
# The opt-in contract
# ---------------------------------------------------------------------------

# ``_loader`` reads ``MEMDIO_USE_RUST`` at import time and treats these as the
# canonical "opt in" spellings (case/space-insensitive, via ``strip().lower()``).
OPT_IN_VALUES = ("1", "true", "yes", "on")
# Everything else falls back to Python regardless of whether the extension
# exists. ``foo`` is an intentionally bogus value; ``0`` and the unset
# environment are the ordinary opt-out spellings.
NON_OPT_IN_VALUES = ("0", "foo")

# (label, value-under-test) pairs. ``None`` means the variable is absent.
_CASES = [
    ("unset", None),
    ("0", "0"),
    ("1", "1"),
    ("true", "true"),
    ("yes", "yes"),
    ("on", "on"),
    ("foo", "foo"),
]

# Payloads spanning the empty string, plain ASCII, multibyte UTF-8 and a longer
# run so the header (fixed 13 B) and the zlib/ECC body are all exercised.
FRAME_TEXTS = ["", "hello memdio", "café ☕ 123", "x" * 500]

HEADER_FORMAT = "<4sBII"  # little-endian: magic(4s) version(B) len(I) crc(I)


# ---------------------------------------------------------------------------
# Probe programs (run in a child interpreter so the loader's import-time opt-in
# logic is re-evaluated cleanly for every case)
# ---------------------------------------------------------------------------

# Builds the golden MEM3 frame straight from the *pure-Python* ``memdio_rs``
# package (never through the loader), so the reference is independent of the
# active backend. Returned as ``{text: hex}``.
_GOLDEN_PROBE = r"""
import json
import os
import struct

import memdio_rs as ref

TEXTS = json.loads(os.environ["_MEMDIO_TEXTS"])
out = {}
for text in TEXTS:
    raw = text.encode("utf-8")
    ecc = ref.ecc_encode(ref.zlib_compress(raw))
    header = struct.pack(
        "<4sBII", ref.HEADER_MAGIC, ref.HEADER_VERSION, len(ecc), ref.crc32(ecc)
    )
    out[text] = (header + ecc).hex()
print(json.dumps({"ok": True, "frames": out}))
"""

# Reports the active backend/using_rust/fallback_reason *and* builds the frame
# from the *active* backend's own primitives, so the parity claim is that the
# active path reproduces the golden.
_CASE_PROBE = r"""
import json
import os
import struct
import sys


def _main():
    try:
        import memdio_rs._loader as loader

        text = os.environ["_MEMDIO_FRAME_TEXT"]
        raw = text.encode("utf-8")
        ecc = loader.ecc_encode(loader.zlib_compress(raw))
        header = struct.pack(
            "<4sBII", loader.HEADER_MAGIC, 2, len(ecc), loader.crc32(ecc)
        )
        frame = header + ecc
        return {
            "ok": True,
            "backend": loader.backend(),
            "using_rust": loader.using_rust(),
            "fallback_reason": loader.fallback_reason(),
            "frame_hex": frame.hex(),
            "exe": sys.executable,
            "prefix": sys.prefix,
            "env_use_rust": os.environ.get("MEMDIO_USE_RUST"),
        }
    except Exception as exc:  # noqa: BLE001 - surfaced to the test as a failure
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}


print(json.dumps(_main()))
"""

# Reports whether the compiled extension is importable in *this* interpreter and
# which interpreter that is, so the native-present test below can prove it ran in
# the same interpreter/environment as the test suite (P5-E native-vs-fallback).
_NATIVE_PROBE = r"""
import json
import sys

try:
    import memdio_rs_native as native
except Exception as exc:  # noqa: BLE001 - absence is a fact, not an error here
    report = {
        "ok": True,
        "native": False,
        "error": f"{type(exc).__name__}: {exc}",
        "exe": sys.executable,
        "prefix": sys.prefix,
    }
else:
    report = {
        "ok": True,
        "native": True,
        "module": getattr(native, "__file__", None),
        "exe": sys.executable,
        "prefix": sys.prefix,
    }
print(json.dumps(report))
"""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

# Keys the test controls and must never inherit across cases.
_CONTROLLED_KEYS = ("MEMDIO_USE_RUST", "_MEMDIO_FRAME_TEXT", "_MEMDIO_TEXTS")


def _clean_env(extra: dict | None = None) -> dict:
    """A full copy of the parent environment with the test's own keys reset.

    ``MEMDIO_USE_RUST`` is stripped and then re-injected with *only* the value
    under test, so a case's outcome depends solely on that injected value — not
    on anything the parent process happened to have set.
    """

    env = {
        key: value
        for key, value in os.environ.items()
        if key not in _CONTROLLED_KEYS
    }
    if extra:
        env.update(extra)
    return env


def _run_probe(code: str, *, rust_value=None, text=None, extra=None) -> dict:
    merged: dict = {}
    if rust_value is not None:
        merged["MEMDIO_USE_RUST"] = rust_value
    if text is not None:
        merged["_MEMDIO_FRAME_TEXT"] = text
    if extra:
        merged.update(extra)
    proc = subprocess.run(
        [sys.executable, "-c", code],
        env=_clean_env(merged),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, (
        f"probe failed: rc={proc.returncode}\nSTDOUT={proc.stdout}\nSTDERR={proc.stderr}"
    )
    result = json.loads(proc.stdout)
    assert result.get("ok", False) is True, result
    return result


_GOLDEN: dict | None = None


def _golden_frames() -> dict:
    """Golden ``{text: hex frame}`` from the pure-Python reference (memoised)."""

    global _GOLDEN
    if _GOLDEN is None:
        raw = _run_probe(
            _GOLDEN_PROBE, text=None, extra={"_MEMDIO_TEXTS": json.dumps(FRAME_TEXTS)}
        )
        _GOLDEN = raw["frames"]
    return _GOLDEN


_NATIVE: dict | None = None


def _native_state() -> dict:
    """Was ``memdio_rs_native`` importable in the same interpreter as the tests?"""

    global _NATIVE
    if _NATIVE is None:
        _NATIVE = _run_probe(_NATIVE_PROBE)
    return _NATIVE


def _case(value, text: str) -> dict:
    """Run one loader case for one payload and return its report."""

    return _run_probe(
        _CASE_PROBE,
        rust_value=value if value is not None else None,
        text=text,
    )


# ---------------------------------------------------------------------------
# Structural contract: backend / using_rust / fallback_reason
# ---------------------------------------------------------------------------

def test_backend_identity_is_contractual():
    """``backend()`` must be exactly one of the two documented identifiers."""

    for label, value in _CASES:
        report = _case(value, "hello memdio")
        assert report["backend"] in ("rust", "python-fallback"), (
            f"{label}: backend={report['backend']!r}"
        )


def test_using_rust_consistent_with_backend():
    """``using_rust()`` is a bool equal to ``backend() == 'rust'``."""

    for label, value in _CASES:
        report = _case(value, "hello memdio")
        using = report["using_rust"]
        assert isinstance(using, bool), f"{label}: using_rust not a bool"
        assert using == (report["backend"] == "rust"), (
            f"{label}: using_rust={using} but backend={report['backend']!r}"
        )


def test_fallback_reason_matches_mode():
    """Reason is ``None`` exactly when Rust is active; a string otherwise."""

    for label, value in _CASES:
        report = _case(value, "hello memdio")
        reason = report["fallback_reason"]
        if report["using_rust"]:
            assert report["backend"] == "rust"
            assert reason is None, f"{label}: reason={reason!r} while rust active"
        else:
            assert isinstance(reason, str) and reason != "", (
                f"{label}: fallback reason must be a non-empty string, got {reason!r}"
            )


def test_non_opt_in_values_always_fallback():
    """Unset / ``0`` / ``foo`` never activate Rust and explain the fallback."""

    non_opt_in = [(label, value) for label, value in _CASES if label in ("0", "foo")]
    for label, value in [("unset", None), *non_opt_in]:
        report = _case(value, "hello memdio")
        assert report["using_rust"] is False, f"{label}: opt-out activated Rust"
        assert report["backend"] == "python-fallback", (
            f"{label}: backend={report['backend']!r}"
        )
        assert isinstance(report["fallback_reason"], str) and report[
            "fallback_reason"
        ], f"{label}: expected an explanatory fallback reason"


def test_opt_in_values_use_native_when_available():
    """``1``/``true``/``yes``/``on`` opt in; Rust appears iff it is usable."""

    for label, value in _CASES:
        if label not in OPT_IN_VALUES:
            continue
        report = _case(value, "hello memdio")
        assert isinstance(report["using_rust"], bool)
        # Opt-in never forces Rust on when the extension is missing/failing:
        # the two fields stay consistent and the golden frame is still correct.
        assert report["using_rust"] == (report["backend"] == "rust"), label
        if report["using_rust"]:
            assert report["fallback_reason"] is None, label


def test_native_present_opt_in_selects_rust_and_frames_match():
    """A native-present opt-in run must *select* Rust — fallback is a failure.

    ``test_opt_in_values_use_native_when_available`` only keeps backend and
    using_rust consistent, so it would also pass if the loader silently fell
    back while the extension was importable. This test closes that gap for the
    native-present case, in the same interpreter/environment the suite uses:

    * the probe interpreter must be this test interpreter (``sys.executable``)
      with the same ``sys.prefix``, carrying exactly the injected opt-in value;
    * when ``memdio_rs_native`` imports, every opt-in spelling must report
      ``backend() == "rust"``, ``using_rust() is True``, ``fallback_reason() is
      None``, and the framed MEM3 bytes must equal the pure-Python golden;
    * when the extension cannot be imported at all, the opt-in is asserted to
      fall back honestly and only then is the test skipped.
    """

    native = _native_state()
    assert native["exe"] == sys.executable, (
        f"native probe ran in {native['exe']!r}, tests run in {sys.executable!r}"
    )
    assert native["prefix"] == sys.prefix, (
        f"native probe prefix {native['prefix']!r} != test prefix {sys.prefix!r}"
    )
    golden = _golden_frames()

    for label, value in _CASES:
        if label not in OPT_IN_VALUES:
            continue
        for text in FRAME_TEXTS:
            report = _case(value, text)
            context = f"{label}/{text!r}"
            # Same interpreter and same injected-environment contract per probe.
            assert report["exe"] == sys.executable, context
            assert report["prefix"] == sys.prefix, context
            assert report["env_use_rust"] == value, (
                f"{context}: probe saw MEMDIO_USE_RUST={report['env_use_rust']!r}"
            )
            if not native["native"]:
                assert report["backend"] == "python-fallback", context
                assert isinstance(report["fallback_reason"], str) and report[
                    "fallback_reason"
                ], f"{context}: missing fallback reason without native"
                continue
            assert report["backend"] == "rust", (
                f"{context}: memdio_rs_native is importable but the loader chose "
                f"{report['backend']!r} (reason={report['fallback_reason']!r})"
            )
            assert report["using_rust"] is True, context
            assert report["fallback_reason"] is None, context
            assert report["frame_hex"] == golden[text], (
                f"{context}: native-selected frame differs from the pure-Python golden"
            )

    if not native["native"]:
        pytest.skip(
            "memdio_rs_native is not importable in this interpreter: "
            f"{native.get('error')}"
        )


def test_opt_in_aliases_share_backend_outcome():
    """Every opt-in spelling maps to the same backend as ``1``."""

    baseline = _case("1", "hello memdio")
    for label, value in _CASES:
        if label not in OPT_IN_VALUES:
            continue
        report = _case(value, "hello memdio")
        assert report["backend"] == baseline["backend"], (
            f"{label} vs 1: {report['backend']!r} != {baseline['backend']!r}"
        )
        assert report["using_rust"] == baseline["using_rust"], label


def test_non_opt_in_aliases_share_backend_outcome():
    """``0``/``foo``/unset all fall back identically to the unset baseline."""

    baseline = _case(None, "hello memdio")
    for label, value in _CASES:
        if label not in ("0", "foo"):
            continue
        report = _case(value, "hello memdio")
        assert report["backend"] == baseline["backend"], label
        assert report["using_rust"] == baseline["using_rust"], label


# ---------------------------------------------------------------------------
# Golden framed-byte parity (N3 — both paths byte-identical)
# ---------------------------------------------------------------------------

def test_framed_bytes_match_golden_for_every_case_and_payload():
    """Each active backend reproduces the golden MEM3 frame, byte for byte."""

    golden = _golden_frames()
    for label, value in _CASES:
        for text in FRAME_TEXTS:
            report = _case(value, text)
            assert report["frame_hex"] == golden[text], (
                f"{label}/{text}: "
                f"{report['frame_hex'][:24]}... != {golden[text][:24]}..."
            )


def test_frame_is_a_real_mem3_header():
    """The golden frame carries the MEM3 magic and the right body length."""

    golden = _golden_frames()
    import memdio_rs as ref

    for text in ("hello memdio", "café ☕ 123"):
        frame = bytes.fromhex(golden[text])
        assert frame[:4] == b"MEM3"
        version, = struct.unpack_from("B", frame, 4)
        assert version == ref.HEADER_VERSION
        body_len, = struct.unpack_from("<I", frame, 5)
        expected_body = ref.ecc_encode(ref.zlib_compress(text.encode("utf-8")))
        assert body_len == len(expected_body)
        assert len(frame) == 13 + len(expected_body)


# ---------------------------------------------------------------------------
# No environment leakage between cases
# ---------------------------------------------------------------------------

def test_parent_environment_is_not_polluted():
    """Running every case leaves the parent's env (MEMDIO_USE_RUST) as found."""

    before = os.environ.get("MEMDIO_USE_RUST")
    before_keys = set(os.environ)
    try:
        for label, value in _CASES:
            _case(value, "hello memdio")
    finally:
        assert os.environ.get("MEMDIO_USE_RUST") == before, (
            "MEMDIO_USE_RUST leaked into the parent environment"
        )
        assert "MEMDIO_USE_RUST" not in {
            k for k in set(os.environ) - before_keys
        } or before is not None, "a stray MEMDIO_USE_RUST key appeared in the parent"


def test_subprocess_does_not_inherit_parent_opt_in():
    """A subprocess with the variable unset falls back even if the parent opted in."""

    saved = os.environ.get("MEMDIO_USE_RUST")
    try:
        os.environ["MEMDIO_USE_RUST"] = "1"  # parent opted in...
        # ...but this case explicitly strips and does not re-inject it.
        report = _case(None, "hello memdio")
        assert report["using_rust"] is False, (
            "case inherited the parent's opt-in: environment leaked across cases"
        )
        assert report["backend"] == "python-fallback"

        # With the same variable injected, the identical interpreter opts in.
        opt_in = _case("1", "hello memdio")
        assert opt_in["using_rust"] == (opt_in["backend"] == "rust")
    finally:
        if saved is None:
            os.environ.pop("MEMDIO_USE_RUST", None)
        else:
            os.environ["MEMDIO_USE_RUST"] = saved
