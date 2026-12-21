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

# --- discovery semantics (review phase5-ci-workflow-s23 item 2) ---------------
#
# The locator must (1) find the extension actually installed for the active
# interpreter, (2) ignore stale, foreign-ABI or pre-rename artifacts, and
# (3) return None when the extension is genuinely absent.

import importlib.util
import sys
import sysconfig

EXT_SUFFIX = str(sysconfig.get_config_var("EXT_SUFFIX") or ".so")


def _write_extension(root, relative, content=b"\x7fELF fake artifact"):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    return path


def test_find_extension_finds_installed_package_child(monkeypatch, tmp_path):
    """Installed-present: package layout on the active interpreter sys.path."""
    installed = _write_extension(
        tmp_path, "memdio_rs_native/memdio_rs_native" + EXT_SUFFIX
    )
    monkeypatch.setattr(sys, "path", [str(tmp_path)])
    assert locator.find_extension() == str(installed)


def test_find_extension_finds_top_level_extension(monkeypatch, tmp_path):
    """Installed-present: bare extension module (no package dir) on sys.path."""
    installed = _write_extension(tmp_path, "memdio_rs_native" + EXT_SUFFIX)
    monkeypatch.setattr(sys, "path", [str(tmp_path)])
    assert locator.find_extension() == str(installed)



def test_find_extension_ignores_stale_foreign_abi_and_pre_rename(
    monkeypatch, tmp_path
):
    """Only active-ABI renamed artifacts count; everything else is ignored."""
    _write_extension(
        tmp_path, "memdio_rs_native/memdio_rs_native.cpython-399-phantom.so"
    )
    _write_extension(tmp_path, "memdio_rs_native/memdio_rs_native.so")
    _write_extension(tmp_path, "memdio_rs/memdio_rs" + EXT_SUFFIX)
    monkeypatch.setattr(sys, "path", [str(tmp_path)])
    assert locator.find_extension() is None


def test_find_extension_none_when_genuinely_absent(monkeypatch, tmp_path):
    empty = tmp_path / "empty-site"
    empty.mkdir()
    monkeypatch.setattr(sys, "path", [str(empty)])
    assert locator.find_extension() is None
    with pytest.raises(locator.NativeExtensionRequired, match="not found"):
        locator.load_native()



def test_load_native_refuses_foreign_abi_path(tmp_path):
    so = _write_extension(
        tmp_path, "memdio_rs_native.cpython-399-phantom-arch" + ".so"
    )
    with pytest.raises(locator.NativeExtensionRequired, match="ABI-compatible"):
        locator.load_native(str(so))


def test_load_native_refuses_pre_rename_so(tmp_path):
    so = _write_extension(tmp_path, "memdio_rs" + EXT_SUFFIX)
    with pytest.raises(locator.NativeExtensionRequired, match="stale"):
        locator.load_native(str(so))


def test_installed_extension_is_discovered_for_active_interpreter():
    """Real-environment check: if the wheel is installed for this interpreter,
    find_extension() must return an ABI-compatible path (no false absence)."""
    try:
        spec = importlib.util.find_spec("memdio_rs_native")
    except (ImportError, ValueError):
        pytest.skip("memdio_rs_native not installed for this interpreter")
    if spec is None:
        # find_spec returns None (does NOT raise) for an absent module, so the
        # try/except above never fires in a pure-Python env (CI Pytest job:
        # wheel installed WITHOUT the native extension). Skip explicitly.
        pytest.skip("memdio_rs_native not installed for this interpreter")
    so = locator.find_extension()
    assert so is not None
    assert locator._is_compatible_extension(so)
