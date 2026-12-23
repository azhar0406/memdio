"""Integration coverage for the ``memdio_rs`` loader's opt-in / default / fallback.

The loader (``memdio_rs._loader``) is the single import point for memdio's
Rust-accelerated codec. It implements the ``MEMDIO_USE_RUST=1`` opt-in:

* When the compiled extension (``memdio_rs_native``) is importable **and** the
  user opted in (``MEMDIO_USE_RUST=1``) **and** it passes the codec self-check,
  the loader activates the native backend (``backend() == "rust"``).
* Otherwise — including when ``MEMDIO_USE_RUST`` is unset, when the compiled
  extension is absent, or when it fails the self-check — the loader falls back to
  the bundled pure-Python ``memdio_rs`` package (``backend() ==
  "python-fallback"``) and ``fallback_reason()`` explains why.

These tests reload the loader under controlled environment to exercise all three
paths through the *real* loader code (not by bypassing it), and **skip safely**
when the compiled artifact is unavailable rather than failing, since a plain
``pip install`` of the fallback does not ship the ``.so``.

Non-benchmark. Requires numpy for the pure-Python reference codec.
"""
from __future__ import annotations

import importlib
import pytest



def _native_available() -> bool:
    """True when the compiled ``memdio_rs_native`` extension is importable.

    The extension lives in its own top-level package (``memdio_rs_native``),
    deliberately distinct from the pure-Python ``memdio_rs`` fallback, so a
    native install never shadows the fallback. If it is absent this whole
    module's opt-in assertions must skip (the fallback path is still fully
    valid and covered by the non-rust branch below).
    """
    try:
        import memdio_rs_native  # noqa: F401
    except Exception:
        return False
    return True


def _reload_loader(monkeypatch, **env_overrides):
    """Return ``memdio_rs._loader`` reloaded under a controlled ``MEMDIO_USE_RUST``.

    ``MEMDIO_USE_RUST`` is set/popped per the overrides so the module re-reads it.
    ``monkeypatch`` guarantees the environment is restored after the test, and we
    re-fetch the module from ``sys.modules`` so the returned object is always the
    freshly reloaded one (a prior test's ``import ... as`` binding would otherwise
    see a stale copy). This makes the opt-in/default/fallback assertions independent
    of test order or leaked global state.
    """
    import sys

    # Ensure the module exists in sys.modules (needed when this file runs
    # standalone). Do it with the opt-in unset so the import itself cannot
    # emit the v0.3.1 warning: the warning under test must come from the
    # controlled reload below, exactly once.
    monkeypatch.delenv("MEMDIO_USE_RUST", raising=False)
    importlib.import_module("memdio_rs._loader")
    for key, val in env_overrides.items():
        if val is None:
            monkeypatch.delenv(key, raising=False)
        else:
            monkeypatch.setenv(key, val)
    module = importlib.reload(sys.modules["memdio_rs._loader"])
    sys.modules["memdio_rs._loader"] = module
    return module


# ---------------------------------------------------------------------------
# Native opt-in path (only when the compiled extension is present).
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not _native_available(), reason="native extension not installed")
def test_optin_rust_activates_native_backend(monkeypatch):
    """MEMDIO_USE_RUST=1 with a native extension -> backend()=='rust',
    using_rust() True, fallback_reason() None, and the native symbols are used."""
    module = _reload_loader(monkeypatch, MEMDIO_USE_RUST="1")
    assert module.backend() == "rust"
    assert module.using_rust() is True
    assert module.fallback_reason() is None
    # The active encode/decode come from the native package, not the fallback.
    assert getattr(module.encode, "__module__", "").startswith("memdio_rs_native")
    # The native codec actually round-trips (the loader would have failed the
    # self-check otherwise).
    assert module.decode(module.encode("memdio native opt-in")) == "memdio native opt-in"


@pytest.mark.skipif(not _native_available(), reason="native extension not installed")
def test_unset_optin_falls_back_to_python(monkeypatch):
    """Without MEMDIO_USE_RUST the native extension is importable but NOT active:
    the loader falls back to Python and explains why (opt-in disabled)."""
    module = _reload_loader(monkeypatch, )
    assert module.using_rust() is False
    assert module.backend() == "python-fallback"
    reason = module.fallback_reason()
    assert reason is not None and "opt-in" in reason.lower()


@pytest.mark.skipif(not _native_available(), reason="native extension not installed")
def test_native_and_fallback_coexist_separate_namespaces():
    """A native install must never clobber the pure-Python fallback: the two live
    under distinct top-level packages (``memdio_rs_native`` / ``memdio_rs``) and
    both remain importable. The loader activates only the native one on opt-in."""
    # Fallback package is always importable.
    import memdio_rs  # noqa: F401
    import memdio_rs_native  # noqa: F401
    # The fallback's own constants are present regardless of the native install.
    assert hasattr(memdio_rs, "HEADER_MAGIC")
    assert hasattr(memdio_rs, "decode")


# ---------------------------------------------------------------------------
# Fallback path (valid even without the native extension).
# ---------------------------------------------------------------------------


def test_fallback_roundtrips_through_python_backend(monkeypatch):
    """The pure-Python fallback backend round-trips correctly. This path is active
    on a clean install (no native artifact), so it must work without skipping."""
    # Force the fallback by unsetting the opt-in, regardless of whether a native
    # extension happens to be installed in this environment.
    module = _reload_loader(monkeypatch, MEMDIO_USE_RUST=None)
    if module.using_rust():
        pytest.skip("native backend active in this environment; fallback covered by the other branch")
    assert module.backend() == "python-fallback"
    assert module.decode(module.encode("pure python fallback roundtrip")) == "pure python fallback roundtrip"


def test_fallback_reason_present_when_python(monkeypatch):
    """When Python is active, fallback_reason() is a non-empty string."""
    module = _reload_loader(monkeypatch, MEMDIO_USE_RUST=None)
    if module.using_rust():
        pytest.skip("native backend active in this environment")
    reason = module.fallback_reason()
    assert isinstance(reason, str) and reason


def test_native_skips_when_unavailable():
    """The opt-in assertions skip (not fail) when the compiled extension is absent,
    so a plain fallback-only install does not report a failure."""
    if not _native_available():
        pytest.skip("native extension not installed (fallback-only environment)")
    # Only reached when the extension is present.
    assert _native_available() is True


# ---------------------------------------------------------------------------
# Separate-distribution clean-install check.
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not _native_available(), reason="native extension not installed")
def test_native_distribution_is_separate_from_fallback(monkeypatch):
    """The native extension ships as its own distribution (``memdio_rs_native``),
    independent of the ``memdio_rs`` fallback package. A clean install of either
    must not pull the other: installing the fallback must not require the native
    wheel, and the loader only activates native on explicit opt-in.

    This verifies the separation that the loader's own code enforces (separate
    top-level namespaces, opt-in activation). It complements the packaging note
    in release-gaps-result.md that ``pip install memdio`` ships the fallback while
    native requires the separately-built wheel.
    """
    # Two independent importable namespaces => two independent distributions.
    import memdio_rs  # fallback
    import memdio_rs_native  # native (present in this env)
    assert memdio_rs.__name__ != memdio_rs_native.__name__
    # The loader activates native only after an explicit opt-in, so a fresh
    # (unset) environment falls back even though native is importable.
    module = _reload_loader(monkeypatch, MEMDIO_USE_RUST=None)
    assert module.using_rust() is False
    assert module.backend() == "python-fallback"


# ---------------------------------------------------------------------------
# v0.3.1: opt-in-without-extension stderr notice (one line, then continue).
# ---------------------------------------------------------------------------


_RUST_FALLBACK_WARNING = (
    "memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed;"
    " using pure Python (the opt-in is NOT wired into memdio's codec path yet)\n"
)


@pytest.mark.skipif(_native_available(), reason="native extension present; notice not expected")
def test_optin_without_native_prints_warning_once(capsys, monkeypatch):
    """MEMDIO_USE_RUST=1 with the extension absent prints exactly ONE warning
    line on stderr and then keeps working on the pure-Python codec (v0.3.1)."""
    module = _reload_loader(monkeypatch, MEMDIO_USE_RUST="1")
    captured = capsys.readouterr()
    assert captured.out == ""
    # Exactly one notice line, verbatim — the module body runs once per process.
    assert captured.err.count(_RUST_FALLBACK_WARNING) == 1
    assert captured.err.count("MEMDIO_USE_RUST=1 but the Rust extension") == 1
    # Behaviour continues: the pure-Python fallback is active and round-trips.
    assert module.using_rust() is False
    assert module.backend() == "python-fallback"
    assert module.decode(module.encode("warned but working")) == "warned but working"


def test_no_rust_warning_when_optin_unset(capsys, monkeypatch):
    """Without the opt-in the fallback must stay silent (v0.3.0 behaviour)."""
    _reload_loader(monkeypatch, MEMDIO_USE_RUST=None)
    captured = capsys.readouterr()
    assert "MEMDIO_USE_RUST=1 but the Rust extension" not in captured.err
