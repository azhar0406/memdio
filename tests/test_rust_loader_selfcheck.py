"""Tests for the loader's native-codec self-check and fallback reporting.

The Phase-0 Rust codec is not yet verified against the reference implementation,
so the loader must refuse to activate an extension that imports successfully but
does not round-trip correctly. These tests exercise the self-check in isolation.
"""
from __future__ import annotations

from memdio_rs import _loader


def _identity_codec():
    def encode(text):
        return text.encode()

    def decode(signal):
        return signal.decode()

    return encode, decode


def test_selfcheck_accepts_correct_codec():
    encode, decode = _identity_codec()
    ok, reason = _loader._codec_selfcheck(encode, decode)
    assert ok is True
    assert reason is None


def test_selfcheck_rejects_wrong_roundtrip():
    def encode(text):
        return b""

    def decode(signal):
        return "not the same"

    ok, reason = _loader._codec_selfcheck(encode, decode)
    assert ok is False
    assert "mismatched" in reason


def test_selfcheck_rejects_raising_codec():
    def encode(text):
        raise RuntimeError("boom")

    def decode(signal):  # pragma: no cover - never reached
        return ""

    ok, reason = _loader._codec_selfcheck(encode, decode)
    assert ok is False
    assert "RuntimeError" in reason


def test_fallback_reason_matches_backend():
    reason = _loader.fallback_reason()
    if _loader.backend() == "rust":
        assert reason is None
    else:
        assert isinstance(reason, str) and reason
