"""Shared native-extension locator and parity gate for the Phase 5 parity suite.

Owner: Phase 5 chunk H1b (source plan P5-0b, ``plans/phase5-rust-parity-plan.md``).
Consumers: ``tests/test_native_python_byte_parity.py``,
``tests/test_codec_parity_matrix.py``, ``tests/test_codec_determinism.py``,
``tests/test_loader_pipeline_parity.py``.

The locator finds the compiled ``memdio_rs_native`` extension installed for
the *active interpreter* (its ordinary ``sys.path`` package locations) and
validates the filename ABI suffix against that interpreter. It targets *only*
the renamed ``memdio_rs_native`` artifact and deliberately has **no fallback**
to the stale pre-rename ``memdio_rs`` .so — binding a legacy artifact would be
a false "interop verified" against the wrong extension.

Gate semantics (plan §3.5 rule 3, R5): when ``MEMDIO_PARITY_REQUIRE`` is set to a
truthy value (``1/true/yes/on``, same vocabulary as ``MEMDIO_USE_RUST`` in
``memdio_rs/_loader.py``), a missing or unloadable native extension is a hard
failure — ``require_native()`` raises ``NativeExtensionRequired`` and never
skips. Without the flag, ``require_native()`` skips clearly via ``pytest.skip``,
matching the existing cross-language suite's behaviour on un-built hosts.

Importing this module has no side effects: the gate runs only when
``require_native()`` is called (at collection/import time of a parity test
module, or inside a fixture), so ``python -c 'import tests._parity_native'``
succeeds on any host.
"""

from __future__ import annotations

import importlib
import importlib.machinery
import importlib.util
import os
import sys
import sysconfig
from pathlib import Path
from typing import Optional

import pytest

# The compiled extension lives under its own top-level package (see
# ``memdio-rs/Cargo.toml`` ``[lib] name``); the pure-Python ``memdio_rs``
# fallback package must never shadow or replace it here.
NEW_EXT_PKG = "memdio_rs_native"

# Bindings the parity suite needs from the compiled extension. The DSP pair is
# asserted by the mirrored fixture (L136-138 of the cross-language suite); the
# codec surface is what the byte-parity tests exercise.
REQUIRED_ATTRS = ("dsp_encode_py", "dsp_decode_py")
CODEC_ATTRS = (
    "HEADER_MAGIC",
    "HEADER_SIZE",
    "SAMPLE_RATE",
    "SEGMENT_LENGTH",
    "crc32",
    "zlib_compress",
    "zlib_decompress",
    "ecc_encode",
    "ecc_decode",
    "encode",
    "decode",
    "encode_to_signal_py",
    "decode_from_signal_py",
)

# Environment flag turning "native absent" from a skip into a hard failure.
PARITY_REQUIRE_ENV = "MEMDIO_PARITY_REQUIRE"
_TRUTHY = ("1", "true", "yes", "on")


class NativeExtensionRequired(RuntimeError):
    """The native extension is required (MEMDIO_PARITY_REQUIRE) but unavailable.

    Raised instead of skipping so a wheel-less host fails the parity gate loudly
    (plan R5: the intentional-red leg must exit non-zero, never report skips).
    """


def parity_required() -> bool:
    """Return True when ``MEMDIO_PARITY_REQUIRE`` demands the native extension."""
    return os.environ.get(PARITY_REQUIRE_ENV, "").strip().lower() in _TRUTHY


def _compatible_extension_suffixes() -> tuple[str, ...]:
    """Return the extension filename suffixes valid for this interpreter's ABI.

    Uses the active interpreter's ``sysconfig`` ``EXT_SUFFIX`` (for example
    ``.cpython-311-x86_64-linux-gnu.so``) plus any stable-ABI suffix it
    advertises (``.abi3.so``). Generic untagged suffixes such as ``.so`` are
    not accepted: a foreign or stale ABI-tagged artifact could otherwise match
    them and be bound by mistake.
    """
    ext_suffix = sysconfig.get_config_var("EXT_SUFFIX")
    suffixes: list[str] = []
    if ext_suffix:
        suffixes.append(str(ext_suffix))
    for suffix in importlib.machinery.EXTENSION_SUFFIXES:
        if suffix == ext_suffix:
            continue
        if ".abi3." in suffix:
            suffixes.append(suffix)
    if not suffixes:
        suffixes = [
            suffix
            for suffix in importlib.machinery.EXTENSION_SUFFIXES
            if suffix not in (".so", ".pyd", ".dylib")
        ]
    return tuple(dict.fromkeys(suffixes))


def _is_compatible_extension(path) -> bool:
    """True iff *path* is ``memdio_rs_native`` + an ABI suffix for this interpreter."""
    name = os.path.basename(str(path))
    return any(name == f"{NEW_EXT_PKG}{suffix}" for suffix in _compatible_extension_suffixes())


def _iter_active_interpreter_search_dirs():
    """Yield unique search directories visible to the active interpreter.

    Only ``sys.path`` is consulted. Fixed ``.venv`` paths, uv-managed trees,
    and unpacked ``target/wheels`` directories belong to some other interpreter
    and may contain stale or foreign-ABI artifacts; they are intentionally not
    candidate locations for the active interpreter's parity run.
    """
    seen: set[str] = set()
    for entry in sys.path:
        directory = entry or os.getcwd()
        try:
            key = os.path.normcase(os.path.abspath(directory))
        except OSError:
            continue
        if key in seen:
            continue
        seen.add(key)
        yield Path(directory)


def _iter_candidates():
    """Yield compatible ``memdio_rs_native`` extensions installed for this interpreter.

    Searches every directory on the active interpreter's ``sys.path`` for a
    package child (``memdio_rs_native/memdio_rs_native<EXT_SUFFIX>``) or a
    top-level extension module (``memdio_rs_native<EXT_SUFFIX>``). Only
    filenames whose ABI suffix matches the active interpreter are yielded; the
    legacy pre-rename ``memdio_rs`` package is intentionally never a candidate.
    """
    suffixes = _compatible_extension_suffixes()
    for search_dir in _iter_active_interpreter_search_dirs():
        for base in (search_dir / NEW_EXT_PKG, search_dir):
            for suffix in suffixes:
                candidate = base / f"{NEW_EXT_PKG}{suffix}"
                if candidate.is_file():
                    yield str(candidate)


def find_extension() -> Optional[str]:
    """Return the newest compatible ``memdio_rs_native`` extension path, or None.

    Candidates come only from the active interpreter's installed package
    locations (``sys.path``), filtered to its ABI suffix. De-duplicated,
    newest mtime wins. Returns None when no compatible renamed build is
    installed for this interpreter (stale/foreign-ABI artifacts are ignored).
    """
    candidates = [
        candidate
        for candidate in _iter_candidates()
        if _is_compatible_extension(candidate) and os.path.isfile(candidate)
    ]
    seen = set()
    for candidate in sorted(candidates, key=os.path.getmtime, reverse=True):
        if candidate not in seen:
            seen.add(candidate)
    return max(seen, key=os.path.getmtime) if seen else None


# Private alias matching the cross-language suite's internal name.
_find_extension = find_extension


def load_native(so: Optional[str] = None):
    """Load the compiled extension directly, bypassing the shadowing package.

    Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale
    artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and
    the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /
    ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to
    ``require_native()``.
    """
    if so is None:
        so = find_extension()
    if so is None:
        raise NativeExtensionRequired(
            "compiled memdio_rs_native extension not found (run 'maturin build' in "
            "memdio-rs or pip install the wheel); parity cannot be verified"
        )
    # The loaded .so must come from the renamed ``memdio_rs_native`` package.
    # There is intentionally no legacy ``memdio_rs`` fallback: binding a stale
    # pre-rename artifact would be a false "interop verified" against the wrong
    # .so (cross-language suite L118-128).
    base_pkg = os.path.basename(str(so)).split(".", 1)[0]
    if base_pkg != NEW_EXT_PKG:
        raise NativeExtensionRequired(
            f"extension path {so} is not the renamed '{NEW_EXT_PKG}' artifact "
            f"(found '{base_pkg}'); refusing to test a stale .so"
        )
    if not _is_compatible_extension(so):
        raise NativeExtensionRequired(
            f"extension path {so} is not ABI-compatible with this interpreter "
            f"(expected program name + one of {_compatible_extension_suffixes()}); "
            "refusing to bind a stale/foreign ABI artifact"
        )
    # Module name must match the PyInit_<name> symbol the extension exports.
    spec = importlib.util.spec_from_file_location(base_pkg, so)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    missing = [a for a in REQUIRED_ATTRS if not hasattr(mod, a)]
    if missing:
        raise RuntimeError(
            f"extension {so} does not expose the DSP bindings {missing} (rebuild with maturin)"
        )
    return mod


def require_native():
    """Return the loaded native module, honouring ``MEMDIO_PARITY_REQUIRE``.

    * Flag set (truthy): every failure path raises — missing .so, stale
      basename, load error, missing bindings. Never skips (plan §3.5 rule 3).
    * Flag unset: an absent extension skips clearly via ``pytest.skip`` with
      the same guidance as the cross-language suite; a present-but-broken
      extension still raises (a corrupt build is an error, not an absence).

    Usable at module import/collection time (the R5 red leg fails hard there)
    and inside fixtures/tests.
    """
    try:
        return load_native()
    except NativeExtensionRequired as exc:
        if parity_required():
            raise
        pytest.skip(str(exc))
    # Any other exception (load failure, missing bindings) propagates: a broken
    # build must fail loudly regardless of the flag.


def python_reference():
    """Import the pure-Python reference package ``memdio_rs`` explicitly.

    Family A authority per plan §0.5: ``memdio_rs/__init__.py``. Imported by
    name so the result is the fallback reference even when a native wheel is
    installed (the two packages live in distinct namespaces).
    """
    return importlib.import_module("memdio_rs")


def binary_encoder_class():
    """Return the production ``BinaryEncoder`` consumer (``memdio/core/encoder.py``)."""
    from memdio.core.encoder import BinaryEncoder

    return BinaryEncoder


def multichannel_encoder_class():
    """Return the production MC3M encoder (``memdio/core/multichannel.py``).

    MC3M framing authority per plan §0.5 / N5: ``_PyMC`` in the cross-language
    suite is a DSP sub-reference only and never defines framing bytes.
    """
    from memdio.core.multichannel import MultiChannelEncoder

    return MultiChannelEncoder


# ---------------------------------------------------------------------------
# Signal-invariant helpers (structural checks only — never numeric tolerances).
# Acceptance for signal surfaces is exact equality or exact recovery elsewhere;
# these helpers pin the documented invariants (plan §0.4, N1): finite samples,
# exact segment-multiple length, and the normalized peak bound.
# ---------------------------------------------------------------------------


def assert_finite(signal) -> None:
    """Assert every sample is finite (no NaN/Inf). Structural, not a tolerance."""
    import math

    for i, s in enumerate(signal):
        if not math.isfinite(float(s)):
            raise AssertionError(f"signal sample {i} is not finite: {s!r}")


def assert_segment_multiple(signal, segment_length: int) -> None:
    """Assert the signal length is an exact multiple of the slot segment length."""
    n = len(signal)
    if segment_length <= 0 or n % segment_length != 0:
        raise AssertionError(
            f"signal length {n} is not a multiple of segment length {segment_length}"
        )


def assert_normalized_peak(signal) -> None:
    """Assert the documented normalization invariant: peak == 1, or all zeros.

    Both encode paths normalize by peak when peak > 0 (guard shared by
    ``memdio/core/multichannel.py`` L203-206 and ``dsp.rs``); an all-zero input
    stays all-zero. Exact comparisons only.
    """
    peak = max((abs(float(s)) for s in signal), default=0.0)
    if peak == 0.0:
        if any(float(s) != 0.0 for s in signal):
            raise AssertionError("zero-peak signal contains non-zero samples")
        return
    if peak != 1.0:
        raise AssertionError(f"normalized signal peak is {peak!r}, expected exactly 1.0")
