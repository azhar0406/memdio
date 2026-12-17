"""Unit tests for the strict Phase-0 benchmark gate decision logic.

The gate must be provably strict: every condition individually flips PASS ->
FAIL, and all conditions together produce PASS. These tests exercise the pure
``evaluate_gate`` / ``parse_tolerance`` functions with synthetic reports, so they
do not depend on whether Rust/``sqlite_vector``/``fastembed`` are installed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_bench  # noqa: E402


def _native_available() -> bool:
    """True when the compiled ``memdio_rs_native`` extension is importable.

    The Python CI job installs only the Python extras and does not build the
    Rust extension; the tests that assert a ``rust`` backend therefore only
    apply where the native module is present.
    """
    try:
        import memdio_rs_native  # noqa: F401
    except Exception:
        return False
    return True


requires_native = pytest.mark.skipif(
    not _native_available(),
    reason="memdio_rs_native not installed (pure-Python CI job)",
)


def base_report() -> dict:
    """A report in which every gate condition is satisfied."""
    return {
        "backend": {"active": "rust", "rust_active": True, "rust_reason": None},
        "tolerance": {"explicit": True, "value": 0.0, "reason": None},
        "codec": {
            "python": {"mean_ms": 3.0, "wrong_fraction": 0.0},
            "rust": {"mean_ms": 1.0, "wrong_fraction": 0.0},
        },
        "semantic": {
            "python": {"available": True, "mean_ms": 0.50},
            "rust": {"available": True, "mean_ms": 0.25},
        },
    }


def test_all_conditions_met_passes():
    report = base_report()
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is True
    assert result["failures"] == []
    assert report["semantic"]["speedup"] == pytest.approx(2.0)
    assert report["codec"]["speedup"] == pytest.approx(3.0)


def test_inactive_rust_fails():
    report = base_report()
    report["backend"] = {"active": "python-fallback", "rust_active": False,
                         "rust_reason": "loader reported 'python-fallback'"}
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("active Rust" in f for f in result["failures"])
    assert result["checks"]["active_rust"] is False


def test_undefined_tolerance_fails():
    report = base_report()
    report["tolerance"] = run_bench.parse_tolerance(None)
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("tolerance" in f for f in result["failures"])


def test_explicit_zero_tolerance_is_allowed():
    assert run_bench.parse_tolerance("0.0") == {
        "explicit": True, "value": 0.0, "reason": None
    }


@pytest.mark.parametrize("raw", ["", "   ", "abc", "1.5", "-0.1"])
def test_invalid_tolerance_is_not_explicit(raw):
    parsed = run_bench.parse_tolerance(raw)
    assert parsed["explicit"] is False
    assert parsed["reason"]


def test_semantic_speedup_below_threshold_fails():
    report = base_report()
    report["semantic"]["rust"]["mean_ms"] = 0.50  # 1.0x
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("semantic speedup" in f for f in result["failures"])


def test_missing_semantic_data_fails_even_with_fast_codec():
    report = base_report()
    report["semantic"]["rust"] = {
        "available": False,
        "reason": "no Rust semantic backend exists",
    }
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("data missing" in f for f in result["failures"])
    # A 3x codec speedup must NOT compensate for missing semantic data.
    assert report["codec"]["speedup"] == pytest.approx(3.0)


def test_missing_python_semantic_data_fails():
    report = base_report()
    report["semantic"]["python"] = {"available": False, "reason": "sqlite_vector unavailable"}
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("real Python measurement missing" in f for f in result["failures"])


def test_accuracy_beyond_tolerance_fails():
    report = base_report()
    report["tolerance"] = {"explicit": True, "value": 0.1, "reason": None}
    report["codec"]["rust"]["wrong_fraction"] = 0.25
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("accuracy rust" in f for f in result["failures"])


def test_accuracy_within_tolerance_passes():
    report = base_report()
    report["tolerance"] = {"explicit": True, "value": 0.25, "reason": None}
    report["codec"]["rust"]["wrong_fraction"] = 0.25
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is True


def test_missing_codec_data_fails():
    report = base_report()
    report["codec"]["rust"] = {}
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert any("codec: Rust measurement missing" in f for f in result["failures"])


def test_summarize_and_percentiles_shape():
    stats = run_bench.summarize([0.001, 0.002, 0.003])
    assert stats["n_ops"] == 3
    assert stats["mean_ms"] == pytest.approx(2.0)
    assert stats["ops_per_sec"] == pytest.approx(500.0)
    assert "p50" in stats and "p95" in stats
    assert run_bench.percentiles([]) == {}


def test_cosine_top_k_returns_nearest_indices():
    # Two clearly-different clusters; query matches cluster A.
    vectors = [
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 0.0001],
        [0.0, -1.0],
    ]
    query = [1.0, 0.0]
    top = run_bench._cosine_top_k(vectors, query, top_k=2)
    assert len(top) == 2
    # Indices 0 and 2 are nearest (cosine distance ~0); they must be present.
    assert 0 in top and 2 in top
    # Exactly two results.
    assert len(set(top)) == 2


def test_cosine_top_k_respects_top_k_and_determinism():
    vecs = run_bench._make_vectors(200, run_bench.SEMANTIC_VECTOR_DIM, seed=3)
    q = run_bench._make_vectors(1, run_bench.SEMANTIC_VECTOR_DIM, seed=41)[0]
    first = run_bench._cosine_top_k(vecs, q, top_k=5)
    second = run_bench._cosine_top_k(vecs, q, top_k=5)
    assert first == second  # deterministic
    assert len(first) == 5


def test_make_vectors_is_deterministic_and_unit_norm():
    import math
    a = run_bench._make_vectors(10, 8, seed=123)
    b = run_bench._make_vectors(10, 8, seed=123)
    assert a == b
    for v in a:
        norm = math.sqrt(sum(x * x for x in v))
        assert abs(norm - 1.0) < 1e-9


def test_semantic_probe_cannot_pass_gate():
    # A cosine-scan PROBE on both sides records a real latency but is NOT the
    # production `StorageManager.semantic_search` path. Per the strict contract,
    # proxy measurements can never satisfy `semantic_python_measured` /
    # `semantic_rust_measured` or drive the `>= 1.3x` speedup check.
    report = base_report()
    report["semantic"]["python"] = {
        "available": True, "proxy": True, "mean_ms": 0.50,
        "reason": "cosine-scan probe",
    }
    report["semantic"]["rust"] = {
        "available": True, "proxy": True, "mean_ms": 0.30,
        "reason": "cosine-scan probe",
    }
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert result["checks"]["semantic_python_measured"] is False
    assert result["checks"]["semantic_rust_measured"] is False
    assert result["checks"]["semantic_speedup"] is False
    assert any("real Python measurement missing" in f for f in result["failures"])
    assert any("real Rust measurement missing" in f for f in result["failures"])
    # proxy notes are still recorded (informational) even though they don't pass.
    assert "proxy_note" in report["semantic"]["python"]
    assert "proxy_note" in report["semantic"]["rust"]


def test_probe_on_one_side_still_fails_semantic_gate():
    # Even a fast probe on the Rust side cannot rescue the gate when the Python
    # side is real but Rust is only a probe (or vice versa).
    report = base_report()
    report["semantic"]["python"] = {"available": True, "proxy": False, "mean_ms": 0.50}
    report["semantic"]["rust"] = {"available": True, "proxy": True, "mean_ms": 0.01}
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is False
    assert result["checks"]["semantic_rust_measured"] is False
    assert report["semantic"]["speedup"] is None  # no speedup from a probe


def test_real_semantics_on_both_sides_pass():
    # Sanity: genuine (non-proxy) real measurements with a big speedup DO pass.
    report = base_report()
    report["semantic"]["python"] = {"available": True, "proxy": False, "mean_ms": 0.50}
    report["semantic"]["rust"] = {"available": True, "proxy": False, "mean_ms": 0.10}
    result = run_bench.evaluate_gate(report)
    assert result["passed"] is True
    assert report["semantic"]["speedup"] == pytest.approx(5.0)


def test_proxy_flag_records_proxy_note():
    report = base_report()
    report["semantic"]["python"] = {
        "available": True, "proxy": True, "mean_ms": 0.50,
        "reason": "cosine-scan probe",
    }
    run_bench.evaluate_gate(report)  # should not raise; note recorded
    assert "proxy_note" in report["semantic"]["python"]


# ---------------------------------------------------------------------------
# Backend-state isolation / no-env-leak regression tests
#
# These pin the shared-loader-state fix (see gate-isolation-review.md and the
# gate/harness owner fix). The loader's backend is an import-time module global
# (``_MODE`` in ``memdio_rs/_loader.py``); the harness used to re-read that
# shared global inside the ``measure_*_rust()`` functions, so loading Rust then
# Python clobbered it and the Rust measurements falsely reported "Rust backend
# not active". The fix captures the backend name up-front via ``_load_backend``
# and threads it into the measurements instead of re-reading the global.
# ---------------------------------------------------------------------------

import os


@requires_native
def test_rust_measurements_bound_to_native_functions_not_shared_global():
    """The Rust measurements use the *bound* functions, not the shared global.

    This is the exact defect from the review: ``_load_backend(use_rust=True)``
    followed by ``_load_backend(use_rust=False)`` leaves the process-wide
    ``memdio_rs._loader`` in python mode. A measurement that re-reads the shared
    global would then see ``python-fallback`` and report "Rust backend not
    active" even though the gate observed ``active == rust``. The caller captures
    the bound ``(encode, decode)`` at detection time and threads *them* in.

    Now that the full MC3M text<->signal codec (``encode_to_signal`` /
    ``decode_from_signal``) is wired to the native binding, a genuine native
    binding *measures* (``available`` True, ``mean_ms`` present) rather than
    reporting the old "nothing to measure" fallback — the binding is trusted, not
    mislabeled.
    """
    # Capture the real native-bound functions exactly as main() does at detection.
    _enc, _dec, backend = run_bench._load_backend(use_rust=True)
    assert backend == "rust"
    # The bound symbols must come from the native extension, never the fallback.
    assert getattr(_enc, "__module__", "").startswith("memdio_rs_native")
    # A native binding is accepted: the MC3M codec *measures* (no raise, no
    # "nothing to measure"). The measurement never reports the ordering-defect
    # reason "Rust backend not active".
    codec = run_bench.measure_storage_codec_rust(_enc, _dec, backend)
    assert codec.get("available") is True
    assert codec.get("mean_ms") is not None
    assert codec.get("codec") == "MC3M (encode_to_signal/decode_from_signal)"
    # The measurement honors the captured native binding; it does not report the
    # shared-global defect reason anywhere in the result.
    blob = json.dumps(codec)
    assert "Rust backend not active" not in blob


def test_binding_fails_when_bound_functions_are_fallback(monkeypatch):
    """A fallback module masquerading under a 'rust' label must hard-fail.

    Impersonation scenario: the captured symbols are the pure-Python
    ``memdio_rs`` fallback (module ``memdio_rs``), but the label says ``rust``.
    ``_require_native_binding`` must raise so the gate aborts instead of timing
    the fallback under a Rust name.
    """
    # Make the fallback look like a valid (non-native) pair of symbols.
    def fake_encode(x):
        return x

    def fake_decode(x):
        return x

    fake_encode.__module__ = "memdio_rs"
    fake_decode.__module__ = "memdio_rs"
    with pytest.raises(run_bench._BindingError):
        run_bench.measure_storage_codec_rust(fake_encode, fake_decode, "rust")
    with pytest.raises(run_bench._BindingError):
        run_bench.measure_semantic_rust(10, fake_encode, fake_decode, "rust")
    with pytest.raises(run_bench._BindingError):
        run_bench.measure_standalone_codec_rust(20, fake_encode, fake_decode, "rust")


@requires_native
def test_binding_hard_fails_on_wrong_backend_label():
    """A native binding labelled with a non-rust backend must also hard-fail.

    Consistency is bidirectional: the symbols may be genuinely native, but if the
    captured backend label is not ``"rust"``, the measurement is inconsistent and
    must refuse rather than silently run under the wrong label.
    """
    _enc, _dec, backend = run_bench._load_backend(use_rust=True)
    assert backend == "rust"
    # Native symbols, but the label is the opposite backend.
    with pytest.raises(run_bench._BindingError):
        run_bench.measure_storage_codec_rust(_enc, _dec, "python-fallback")
    with pytest.raises(run_bench._BindingError):
        run_bench.measure_semantic_rust(10, _enc, _dec, "python-fallback")
    with pytest.raises(run_bench._BindingError):
        run_bench.measure_standalone_codec_rust(20, _enc, _dec, "python-fallback")


@requires_native
def test_native_binding_accepted_when_symbols_are_native(monkeypatch):
    """Genuine native symbols under a 'rust' label are accepted (no false fail)."""
    _enc, _dec, backend = run_bench._load_backend(use_rust=True)
    assert backend == "rust"
    # Native binding verified; the full MC3M text<->signal codec is now wired and
    # *measured* (available True, mean_ms present) rather than the old
    # "nothing to measure" result. It does NOT raise.
    codec = run_bench.measure_storage_codec_rust(_enc, _dec, backend)
    assert codec["available"] is True
    assert codec["mean_ms"] is not None
    # The standalone informational codec also accepts the binding (returns info).
    standalone = run_bench.measure_standalone_codec_rust(1, _enc, _dec, backend)
    # Either it is informational-available, or it reports an honest reason.
    assert "available" in standalone
    # Semantic scan: no Rust semantic scan is wired yet, so honest unavailability
    # (does NOT raise, does NOT report the shared-global defect).
    sem = run_bench.measure_semantic_rust(10, _enc, _dec, backend)
    assert sem["available"] is False
    assert "no Rust semantic scan" in sem["reason"]


@requires_native
def test_rust_codec_measures_real_roundtrip(monkeypatch):
    """The wired MC3M codec is not a proxy: it round-trips real text at accuracy 1.0."""
    _enc, _dec, backend = run_bench._load_backend(use_rust=True)
    codec = run_bench.measure_storage_codec_rust(_enc, _dec, backend)
    assert codec["available"] is True
    assert codec["accuracy"] == 1.0
    assert codec["decode_errors"] == 0
    assert codec["samples"] == len(run_bench.SAMPLE_TEXTS)


def test_no_env_leak_when_var_absent(monkeypatch):
    """``_load_backend`` restores the var to absent when it was absent beforehand."""
    monkeypatch.delenv("MEMDIO_USE_RUST", raising=False)
    # Detect rust (sets it), then python (pops it); the var must end up absent.
    run_bench._load_backend(use_rust=True)
    run_bench._load_backend(use_rust=False)
    assert "MEMDIO_USE_RUST" not in os.environ


def test_no_env_leak_when_var_present(monkeypatch):
    """``_load_backend`` restores the var to its original value when it was set."""
    monkeypatch.setenv("MEMDIO_USE_RUST", "0")
    run_bench._load_backend(use_rust=True)
    run_bench._load_backend(use_rust=False)
    assert os.environ.get("MEMDIO_USE_RUST") == "0"


def test_preserve_env_keeps_var(monkeypatch):
    """``preserve_env=True`` intentionally leaves the opt-in var in place."""
    monkeypatch.setenv("MEMDIO_USE_RUST", "1")
    before = os.environ.get("MEMDIO_USE_RUST")
    run_bench._load_backend(use_rust=True, preserve_env=True)
    # The opt-in var survives this call (not torn down by the finally block).
    assert os.environ.get("MEMDIO_USE_RUST") == before == "1"
    # The next non-preserve call restores to whatever it was before that call.
    run_bench._load_backend(use_rust=False)
    # Whatever the value was when we started this test is what remains, since
    # non-preserve restores the pre-call value (here, '1' from the monkeypatch).
    assert os.environ.get("MEMDIO_USE_RUST") == "1"


@requires_native
def test_capture_after_opposite_load_is_stable():
    """A captured native binding survives an opposite detection and still agrees."""
    # First clobber the shared global into rust mode, then into python.
    run_bench._load_backend(use_rust=True)
    run_bench._load_backend(use_rust=False)
    # Re-capture the native-bound functions exactly as the caller would at detection.
    _enc, _dec, backend = run_bench._load_backend(use_rust=True)
    assert backend == "rust"
    assert getattr(_enc, "__module__", "").startswith("memdio_rs_native")
    # A measurement with those captured values agrees (does not raise, no mislabel).
    codec = run_bench.measure_storage_codec_rust(_enc, _dec, backend)
    assert codec.get("available") is True
    assert "Rust backend not active" not in json.dumps(codec)
    # Reset to python so we leave the shared state clean for other tests.
    run_bench._load_backend(use_rust=False)
