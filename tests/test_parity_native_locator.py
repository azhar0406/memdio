"""Unit tests for the shared native parity locator's environment gate."""

from __future__ import annotations

import pytest

from tests import _parity_native as locator


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, False),
        ("", False),
        ("0", False),
        ("1", True),
        ("true", True),
        ("yes", True),
        ("on", True),
        ("foo", False),
    ],
)
def test_parity_required_truth_values(monkeypatch, value, expected):
    if value is None:
        monkeypatch.delenv(locator.PARITY_REQUIRE_ENV, raising=False)
    else:
        monkeypatch.setenv(locator.PARITY_REQUIRE_ENV, value)
    assert locator.parity_required() is expected


def test_require_native_fails_when_native_is_absent_and_required(monkeypatch):
    monkeypatch.setenv(locator.PARITY_REQUIRE_ENV, "1")

    def missing_native():
        raise locator.NativeExtensionRequired("native extension unavailable")

    monkeypatch.setattr(locator, "load_native", missing_native)
    with pytest.raises(locator.NativeExtensionRequired, match="native extension unavailable"):
        locator.require_native()


def test_require_native_skips_when_absent_and_not_required(monkeypatch):
    monkeypatch.delenv(locator.PARITY_REQUIRE_ENV, raising=False)

    def missing_native():
        raise locator.NativeExtensionRequired("native extension unavailable")

    monkeypatch.setattr(locator, "load_native", missing_native)
    with pytest.raises(pytest.skip.Exception, match="native extension unavailable"):
        locator.require_native()


def test_wheel_less_import_failure_is_never_skipped(monkeypatch):
    """An installed but unloadable wheel is broken and must fail, never skip."""
    monkeypatch.delenv(locator.PARITY_REQUIRE_ENV, raising=False)

    def import_failure():
        raise ImportError("simulated wheel-less import failure")

    monkeypatch.setattr(locator, "load_native", import_failure)
    with pytest.raises(ImportError, match="simulated wheel-less import failure"):
        locator.require_native()
