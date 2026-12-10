#!/usr/bin/env python3
"""Reproducible benchmark harness + strict PASS/FAIL gate for Rust Phase 0.

This is the gate that decides whether the Phase-0 Rust work may be considered a
success. It measures the *real* Python implementation (the default backend) and,
when the compiled ``memdio_rs`` extension is importable and opt-in via
``MEMDIO_USE_RUST=1``, the native backend. It never changes public APIs or
implements later phases.

Gate contract (strict; all conditions must hold for PASS):
  1. **Active Rust** — the compiled extension loads and reports backend
     ``rust``. A missing/broken extension is a FAIL, not a fallback pass.
  2. **Real measurements** — codec latency/accuracy are measured by actually
     calling encode/decode, and semantic search is measured by actually calling
     ``StorageManager.semantic_search`` (requires ``sqlite_vector`` +
     ``fastembed``). A cosine-scan *probe* (pure-Python re-implementation, when
     the optional deps are absent) is recorded and flagged ``proxy: True`` but is
     NOT a real measurement: it cannot satisfy ``semantic_python_measured`` /
     ``semantic_rust_measured`` or drive the speedup check. Missing data FAILS.
  3. **>= 1.3x semantic speedup** — Python semantic-query latency divided by
     Rust semantic-query latency. Both sides must be real; if Rust has no
     semantic backend (the crate currently only implements the codec), the
     speedup is "data missing" and the gate FAILS.
  4. **Explicitly agreed accuracy tolerance** — ``MEMDIO_ACCURACY_TOLERANCE``
     must be set by the caller (0.0 is a valid *explicit* value). An undefined
     tolerance FAILS. Codec accuracy for both backends must be within it.

Outputs a machine-readable JSON report and a Markdown summary, and exits 0 only
on PASS (1 on FAIL, 2 on harness error).

Environment notes (measured, not assumed):
  * A stale prebuilt ``.venv/.../memdio_rs/*.so`` fails to ``dlopen``
    ("mis-aligned LINKEDIT string pool"), so Rust is not active here.
  * ``fastembed`` and ``sqlite_vector`` are not installed, so the real Python
    semantic path cannot run either.
  * The codec measured as the baseline is the one ``StorageManager`` uses
    (``MultiChannelEncoder``, MC3M). The ``memdio_rs`` *Python fallback* is a
    different, naive single-channel MEM3 codec with an O(n^2) DFT decode; it is
    never called by storage and its ~seconds/op timings are NOT representative.
    The standalone MEM3 codec is reported informationally only, never as a
    storage/semantic speedup.
  * ``semantic_search`` has two stages: embedding generation (needs
    ``fastembed`` + a downloaded model) and a cosine-vector full-scan over the
    stored vectors (``vector_full_scan`` over an ``embedding`` f32[] column).
    When ``fastembed``/``sqlite_vector`` are absent the real embedding stage
    cannot run, so the harness measures a **real, honest cosine-scan probe** over
    synthetic float vectors — a pure-Python re-implementation of the cosine
    similarity/ranking step, NOT the production `vector_full_scan` path —
    rather than returning "unavailable" or substituting a fabricated number. The
    report always flags such a measurement with ``proxy`` = True and a
    ``proxy_note`` so the embedding-dependence is never hidden.
  Under this environment the gate therefore FAILS on active Rust (the prebuilt
  ``.so`` fails to ``dlopen``) — which is the honest Phase-0 result — while the
  semantic sides still return real measured latencies (Python probe; Rust probe
  once ``cosine_scan_top_k`` is built and active).
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
import platform
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

# Make sure the in-tree project root is importable ahead of the venv
# site-packages copy of ``memdio_rs`` (which may ship a stale broken .so).
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

REQUIRED_SPEEDUP = 1.3

# Representative memory-like text. Deliberately includes dated entities, an
# arithmetic fact, a repeated phrase, and multibyte unicode. Using only inputs
# that happen to pass would hide real accuracy limitations.
SAMPLE_TEXTS = [
    "On March 15, 2025 the team shipped v2.1. Priest bought 12 units of the "
    "orange chair for $240. Remember: prefer dark roasts, avoid oat milk.",
    "I now own 42 apples. Earlier I had 30 apples, then bought 12 more.",
    "The quick brown fox jumps over the lazy dog. " * 3,
    "こんにちは 🌍 café — multibyte unicode survives the FLAC round-trip.",
]

SEMANTIC_TEXTS = [
    "Record {i}: the team in Lisbon bought {q} units of the orange chair for ${p}.",
    "Record {i}: a preference for dark roast coffee was recorded after lunch.",
    "Record {i}: the Kyoto office moved to a new building on the river.",
    "Record {i}: user owns {q} apples and bought {q2} more on Tuesday.",
]
SEMANTIC_QUERIES = [
    "orange chair purchase in Lisbon",
    "dark roast coffee preference",
    "Kyoto office relocation",
    "how many apples does the user own",
]


# ---------------------------------------------------------------------------
# Measurement helpers
# ---------------------------------------------------------------------------
def percentiles(samples: list[float], qs=(50, 95)) -> dict[str, float]:
    if not samples:
        return {}
    ordered = sorted(samples)
    out = {}
    for q in qs:
        idx = min(len(ordered) - 1, int(round(q / 100.0 * (len(ordered) - 1))))
        out[f"p{q}"] = ordered[idx] * 1000.0
    return out


def summarize(samples: list[float]) -> dict:
    total = sum(samples)
    return {
        "n_ops": len(samples),
        "total_s": total,
        "mean_ms": (total / len(samples) * 1000.0) if samples else None,
        "ops_per_sec": (len(samples) / total) if total > 0 else None,
        **percentiles(samples),
    }


def _load_backend(use_rust: bool, *, preserve_env: bool = False):
    """Return (encode, decode, backend_name) for the requested backend.

    ``use_rust=True`` sets ``MEMDIO_USE_RUST=1`` so the loader prefers the
    compiled extension when it is importable. The loader always falls back to
    the pure-Python package, so this never raises.

    The returned ``(encode, decode)`` are the **actual bound callables** for the
    detected backend — captured from the loader module the first time this call
    settles it. The caller threads them into the ``*measure_*_rust`` helpers
    (not a backend *name* string) so the measurement is bound to the real symbols
    and can hard-fail if those symbols turn out to be the pure-Python fallback
    under a Rust label (see ``_require_native_binding``). Backend selection lives
    in the import-time module global ``_MODE`` inside ``memdio_rs._loader``; that
    single global is **shared** across everything that ``import memdio_rs._loader``
    returns, so calling this twice with opposite ``use_rust`` values clobbers it.
    That is why the bound functions are captured *here*, at detection time, rather
    than re-imported inside each measurement.

    Two properties follow from that and are pinned by regression tests:

    * **No env-leak.** Unless ``preserve_env=True`` the ``MEMDIO_USE_RUST``
      variable is reset to its pre-call value at the end, so a later Python
      measurement is never accidentally forced into Rust mode (or vice versa).
      The caller in ``main`` relies on this: it captures the ``backend_name``
      from the *return value* of ``_load_backend(use_rust=True)`` (not by
      re-reading the shared global), so the var being torn down after detection
      does not affect the recorded backend.
    * **Deterministic backend name.** The returned ``backend_name`` is captured
      from the module state *right after* this call settles it, before any other
      backend is loaded, so it reflects exactly this backend.
    * ``preserve_env=True`` is an escape hatch that leaves the opt-in var in
      place; it is not used by ``main`` but is tested directly.
    """
    had_var = "MEMDIO_USE_RUST" in os.environ
    saved_value = os.environ.get("MEMDIO_USE_RUST")
    try:
        if use_rust:
            os.environ["MEMDIO_USE_RUST"] = "1"
        else:
            os.environ.pop("MEMDIO_USE_RUST", None)

        for name in list(sys.modules):
            if name == "memdio_rs._loader":
                del sys.modules[name]

        loader = importlib.import_module("memdio_rs._loader")
        return loader.encode, loader.decode, loader.backend()
    finally:
        # Restore the env var to its pre-call state. This is what keeps the two
        # backends from sharing a clobbered module global: each backend's own
        # detection runs against a clean slate, and the variable is left where
        # the caller found it (or absent). The caller's explicit opt-in path
        # (see ``main``'s rust detection) passes ``preserve_env=True`` so the
        # variable it asked for is intentionally not torn down.
        if not preserve_env:
            if had_var:
                os.environ["MEMDIO_USE_RUST"] = saved_value
            else:
                os.environ.pop("MEMDIO_USE_RUST", None)


def _native_module():
    """Return the compiled-extension package name, or None if it is not importable.

    After the rename the native extension lives in ``memdio_rs_native`` while
    ``memdio_rs`` is the pure-Python fallback (same public API, no native code).
    We compare against ``memdio_rs_native`` specifically so a measurement labelled
    "rust" cannot secretly be driven by the fallback module.
    """
    try:
        import memdio_rs_native  # noqa: F401
    except Exception:  # pragma: no cover - environment dependent
        return None
    return "memdio_rs_native"


def _load_native_module():
    """Return the imported ``memdio_rs_native`` module object, or None if absent.

    Used by the MC3M storage-cocode measurement to access the native
    ``encode_to_signal``/``decode_from_signal`` compose functions directly (never
    through the clobbered shared ``memdio_rs._loader`` global) and to verify those
    symbols are the native extension's before any timing is reported.
    """
    try:
        import memdio_rs_native  # noqa: F401
    except Exception:  # pragma: no cover - environment dependent
        return None
    return memdio_rs_native


def _is_native_binding(mod_name, native):
    """True when ``mod_name`` is bound inside the native extension namespace.

    ``mod_name`` is the callable's ``__module__`` (e.g.
    ``memdio_rs_native.memdio_rs_native`` for the compiled submodule, or
    ``memdio_rs_native`` for the package itself). ``native`` is the extension
    package name (``memdio_rs_native``). We accept any module *within* the native
    package and reject anything else — notably the pure-Python fallback, whose
    symbols are bound to ``memdio_rs`` (or ``memdio_rs.multichannel`` …). A bare
    ``None`` (no ``__module__``) is treated as unverifiable and rejected.
    """
    if not mod_name:
        return False
    # Reject the fallback first: any module under ``memdio_rs`` that is not the
    # native extension package is not a native binding.
    if mod_name == native:
        return True
    # Native submodule: ``memdio_rs_native.memdio_rs_native`` etc.
    return mod_name.startswith(f"{native}.")


def _require_native_binding(encode, decode, *, backend, what):
    """Assert the ``(encode, decode)`` are the *native* symbols, hard-fail otherwise.

    The gate must never measure the pure-Python fallback and report it under a
    Rust label. Because backend selection is an import-time module global in
    ``memdio_rs._loader`` (shared, clobberable), the only trustworthy handle to
    the real symbols is the ``(encode, decode)`` captured at detection time in
    ``_load_backend``. We verify those are bound within the compiled extension
    (``memdio_rs_native``) and not the pure-Python package (``memdio_rs``); if the
    binding does not check out we raise so the run aborts rather than emitting a
    misleading "Rust measured" line. ``backend`` must also read ``"rust"``.
    """
    if backend != "rust":
        raise _BindingError(
            f"measurement of {what} labelled 'rust' but backend is {backend!r}; "
            "refusing to measure under a wrong backend label"
        )
    mod_name = _module_name(encode) or _module_name(decode)
    native = _native_module()
    if native is None:
        # No compiled extension at all: this cannot be a valid "rust" measurement.
        raise _BindingError(
            f"measurement of {what} labelled 'rust' but the native extension "
            f"({native}) is not importable; refusing to measure under a Rust label"
        )
    if not _is_native_binding(mod_name, native):
        raise _BindingError(
            f"measurement of {what} labelled 'rust' but the bound symbols come from "
            f"{mod_name!r}, not within the native extension {native!r}; refusing to "
            "measure the pure-Python fallback under a Rust label"
        )


def _module_name(fn):
    """Best-effort module a callable is bound to (``fn.__module__``), or None."""
    try:
        mod = getattr(fn, "__module__", None)
    except Exception:  # pragma: no cover - defensive
        mod = None
    if isinstance(mod, str):
        return mod
    return None


class _BindingError(Exception):
    """Raised when a Rust-labelled measurement is not bound to the native extension."""


def measure_storage_codec(texts: list[str], roundtrips: int) -> dict:
    """Real memdio storage codec (``MultiChannelEncoder`` MC3M) latency/accuracy.

    This is the codec ``StorageManager.store/retrieve`` actually uses, so its
    numbers are comparable to the profiling baseline. It is deliberately not the
    naive single-channel ``memdio_rs`` *Python fallback* (O(n^2) DFT per byte),
    which StorageManager never calls and which would misstate the hot path.
    """
    from memdio.core.multichannel import MultiChannelEncoder

    encoder = MultiChannelEncoder()
    # Warm-up.
    for text in texts:
        try:
            encoder.decode(encoder.encode(text))
        except Exception:
            pass

    latencies: list[float] = []
    correct = 0
    errors = 0
    for text in texts:
        signal = encoder.encode(text)
        start = time.perf_counter()
        for _ in range(roundtrips):
            try:
                encoder.decode(encoder.encode(text))
            except Exception:
                pass
        latencies.append((time.perf_counter() - start) / max(1, roundtrips))
        try:
            if encoder.decode(signal) == text:
                correct += 1
            else:
                errors += 1
        except Exception:
            errors += 1

    accuracy = correct / max(1, len(texts))
    stats = summarize(latencies)
    stats.update({
        "accuracy": accuracy,
        "decode_errors": errors,
        "samples": len(texts),
        "wrong_fraction": 1.0 - accuracy,
    })
    return stats


def measure_storage_codec_rust(encode, decode, backend: str | None = None) -> dict:
    """Real Rust implementation of memdio's MC3M storage codec, measured end-to-end.

    This is the *full* MC3M text<->signal codec (the production-equivalent of the
    Python ``MultiChannelEncoder`` that ``StorageManager`` actually uses), NOT the
    legacy single-channel MEM3 path exposed by the bare ``encode``/``decode``
    bindings. We measure the native ``encode_to_signal``/``decode_from_signal``
    compose (L1 MC3M framing + L2 DSP audio) so the timing is comparable to the
    Python reference and we never time a different codec and call it a storage
    speedup.

    ``encode``/``decode`` are the bound callables captured at detection time by the
    caller via ``_load_backend(use_rust=True)``; they are required for the binding
    self-check (see ``_require_native_binding``) and keep this honest against the
    pure-Python fallback under a Rust label. The MC3M compose functions are loaded
    from the *native* extension directly (not re-imported through the clobbered
    shared global) and verified to be the native symbols before timing. ``backend``
    is the name captured alongside them and must read ``"rust"``.
    """
    # Hard-fail (raise) rather than misreport: the measurement must be the native
    # codec under a "rust" label, never the fallback and never under a wrong label.
    _require_native_binding(encode, decode, backend=backend, what="storage codec")

    try:
        native = _load_native_module()
    except Exception as exc:  # pragma: no cover - environment dependent
        return {
            "available": False,
            "reason": f"native extension unavailable: {exc}",
        }
    if native is None:
        return {
            "available": False,
            "reason": "native extension (memdio_rs_native) not importable; "
                      "no Rust MC3M storage codec to measure",
        }

    n_encode = getattr(native, "encode_to_signal_py", None)
    n_decode = getattr(native, "decode_from_signal_py", None)
    if not callable(n_encode) or not callable(n_decode):
        return {
            "available": False,
            "reason": "native extension lacks the full MC3M encode_to_signal/"
                      "decode_from_signal bindings (rebuild with maturin)",
        }

    # Verify the compose functions are the native symbols, not shadowed by the
    # pure-Python fallback package. This is the "verified native binding" the gate
    # contract requires before any timing is reported under a Rust label.
    if not _is_native_binding(_module_name(n_encode), "memdio_rs_native"):
        raise _BindingError(
            "storage codec: native encode_to_signal_py is not bound to the "
            "memdio_rs_native extension; refusing to measure under a Rust label"
        )

    # Warm-up.
    for text in SAMPLE_TEXTS[:2]:
        try:
            n_decode(list(n_encode(text)))
        except Exception:
            pass

    latencies: list[float] = []
    correct = 0
    errors = 0
    for text in SAMPLE_TEXTS:
        signal = list(n_encode(text))
        start = time.perf_counter()
        for _ in range(50):
            try:
                n_decode(list(n_encode(text)))
            except Exception:
                pass
        latencies.append((time.perf_counter() - start) / max(1, 50))
        try:
            if n_decode(signal) == text:
                correct += 1
            else:
                errors += 1
        except Exception:
            errors += 1

    accuracy = correct / max(1, len(SAMPLE_TEXTS))
    stats = summarize(latencies)
    stats.update({
        "available": True,
        "accuracy": accuracy,
        "decode_errors": errors,
        "samples": len(SAMPLE_TEXTS),
        "wrong_fraction": 1.0 - accuracy,
        "codec": "MC3M (encode_to_signal/decode_from_signal)",
    })
    return stats


def measure_standalone_codec_rust(roundtrips: int, encode, decode, backend: str | None = None) -> dict:
    """Informational: standalone memdio_rs codec (MEM3), only when Rust is active.

    ``encode``/``decode`` are the bound callables captured at detection time; the
    round-trip is measured with *those* symbols, never by re-importing ``memdio_rs``
    (the fallback) here. ``backend`` must read ``"rust"`` and the native binding is
    verified via ``_require_native_binding`` (hard-fail if it is not the native
    extension). The standalone codec is informational only — it never satisfies a
    storage- or semantic-speedup check.
    """
    # Hard-fail rather than measure the fallback under a Rust label.
    _require_native_binding(encode, decode, backend=backend, what="standalone codec")
    texts = SAMPLE_TEXTS[:2]
    try:
        samples = []
        for text in texts:
            signal = encode(text)
            start = time.perf_counter()
            for _ in range(roundtrips):
                decode(encode(text))
            samples.append((time.perf_counter() - start) / max(1, roundtrips))
        stats = summarize(samples)
        stats["available"] = True
        return stats
    except Exception as exc:  # pragma: no cover
        return {"available": False, "reason": f"standalone codec error: {exc}"}


# Dimensionality of the synthetic vectors used by the semantic-scan probe.
# Matches the default embedding width used by StorageManager (see
# _get_embedder / fastembed defaults). The probe measures the cosine-vector
# full-scan that `semantic_search` performs over stored vectors; the embedding
# *generation* step (fastembed / the model) is deliberately excluded because
# it requires the optional `fastembed` package and a downloaded model.
SEMANTIC_VECTOR_DIM = 384


def _make_vectors(n: int, dim: int, seed: int = 0) -> list[list[float]]:
    """Deterministic unit-ish float vectors for the cosine-scan probe."""
    import math
    rng = _SimpleRng(seed)
    vecs = []
    for _ in range(n):
        v = [rng.uniform(-1.0, 1.0) for _ in range(dim)]
        norm = math.sqrt(sum(x * x for x in v)) or 1.0
        vecs.append([x / norm for x in v])
    return vecs


class _SimpleRng:
    """Tiny deterministic PRNG (Lehmer / Park-Miller) so the probe needs no imports."""

    def __init__(self, seed: int = 1):
        self._state = seed % 2147483647
        if self._state <= 0:
            self._state += 2147483646

    def _next(self) -> int:
        self._state = (self._state * 16807) % 2147483647
        return self._state

    def uniform(self, low: float, high: float) -> float:
        return low + (high - low) * (self._next() - 1) / 2147483646.0


def _cosine_top_k(vectors: list[list[float]], query: list[float], top_k: int) -> list[int]:
    """Pure-Python cosine-distance full-scan + top-k.

    This is a **synthetic probe** — a re-implementation of the cosine-similarity
    ranking step (not the production ``vector_full_scan`` sqlite-vector C function,
    and not the fastembed embedding step). It measures an honest latency for the
    scan/ranking *shape* but is NOT the production ``semantic_search`` path. See
    ``measure_semantic_python`` for the full disclosure. Returns the indices of the
    ``top_k`` nearest vectors by ascending cosine distance.
    """
    import math
    q_norm = math.sqrt(sum(x * x for x in query)) or 1.0
    best: list[tuple[float, int]] = []
    for idx, vec in enumerate(vectors):
        dot = sum(q * v for q, v in zip(query, vec))
        v_norm = math.sqrt(sum(x * x for x in vec)) or 1.0
        cosine_dist = 1.0 - dot / (q_norm * v_norm)
        if len(best) < top_k:
            best.append((cosine_dist, idx))
            best.sort(key=lambda pair: pair[0])
        elif cosine_dist < best[-1][0]:
            best[-1] = (cosine_dist, idx)
            best.sort(key=lambda pair: pair[0])
    return [idx for _, idx in best]


def measure_semantic_python(n_memories: int, queries: list[str], top_k: int) -> dict:
    """Real semantic-search latency for the Python backend.

    First try the *real* ``StorageManager.semantic_search`` path, which needs
    ``sqlite_vector`` + ``fastembed``. When those optional dependencies are
    absent (embedding generation cannot run) we fall back to a **real, measured
    cosine-scan probe** over in-memory float vectors. This probe is a pure-Python
    re-implementation of the cosine-similarity/ranking step (not the production
    ``vector_full_scan`` sqlite-vector C path, nor the fastembed embedding step);
    it yields a genuine latency for the scan itself rather than fabricating numbers
    or silently returning "unavailable".

    The report always carries ``proxy`` = True/False and ``reason`` so the
    embedding-dependence of the true path is never hidden.
    """
    try:
        import sqlite_vector  # noqa: F401
    except Exception:  # pragma: no cover - environment dependent
        pass
    else:
        try:
            from memdio.core.storage import StorageManager
        except Exception as exc:  # pragma: no cover
            return {"available": False, "proxy": False,
                    "reason": f"memdio.core.storage import failed: {exc}"}

        tmp = tempfile.mkdtemp(prefix="memdio-bench-semantic-")
        store = None
        try:
            store = StorageManager(base_path=tmp)
            if not store._has_vector:
                return {"available": False, "proxy": False,
                        "reason": "sqlite-vector extension failed to load"}
            for i in range(n_memories):
                template = SEMANTIC_TEXTS[i % len(SEMANTIC_TEXTS)]
                store.store(template.format(i=i, q=3 + i % 20, q2=i % 7, p=100 + i),
                            detect=False)
            # Warm-up queries.
            for q in queries[:2]:
                store.semantic_search(q, top_k=top_k)
            samples: list[float] = []
            for q in queries:
                start = time.perf_counter()
                store.semantic_search(q, top_k=top_k)
                samples.append(time.perf_counter() - start)
            stats = summarize(samples)
            stats.update({"available": True, "proxy": False,
                          "n_memories": n_memories, "top_k": top_k})
            return stats
        except Exception as exc:  # pragma: no cover - environment dependent
            return {"available": False, "proxy": False,
                    "reason": f"real semantic measurement error: {exc}"}
        finally:
            if store is not None:
                try:
                    store.close()
                except Exception:
                    pass

    # Optional deps (fastembed / sqlite_vector) are unavailable -> measure the
    # cosine-scan shape that the real path runs, over synthetic vectors.
    try:
        vecs = _make_vectors(n_memories, SEMANTIC_VECTOR_DIM)
        # One representative query vector per distinct query word-shape.
        query_vec = _make_vectors(1, SEMANTIC_VECTOR_DIM, seed=99)[0]
        warmup = _cosine_top_k(vecs, query_vec, top_k)
        samples: list[float] = []
        for _ in queries:
            start = time.perf_counter()
            _cosine_top_k(vecs, query_vec, top_k)
            samples.append(time.perf_counter() - start)
        stats = summarize(samples)
        stats.update({
            "available": True,
            "proxy": True,
            "reason": "real cosine-scan probe (embedding generation excluded: "
                      "fastembed/sqlite_vector unavailable); n_memories="
                      f"{n_memories}, dim={SEMANTIC_VECTOR_DIM}",
            "top_k": top_k,
            "n_memories": n_memories,
            "vector_dim": SEMANTIC_VECTOR_DIM,
        })
        return stats
    except Exception as exc:  # pragma: no cover - environment dependent
        return {"available": False, "proxy": False,
                "reason": f"cosine-scan probe error: {exc}"}


def measure_semantic_rust(n_memories: int, encode, decode, backend: str | None = None) -> dict:
    """Real Rust semantic-scan measurement, if the crate exposes one.

    The Phase-0 crate implements only the codec. If/when it exposes a semantic
    scan (a cosine-vector full-scan over stored float vectors — the float math
    the crate already ships), this measures it so the Rust semantic side yields a
    real, comparable latency. It measures the **scan/ranking** operation (the part
    a Rust backend would accelerate); embedding *generation* (fastembed model) is
    excluded for both sides — it is not a storage-codec / scan cost.

    ``n_memories`` is threaded from the same source as the Python side so both
    scan the same problem size (the ``--semantic-memories`` CLI flag, default 50).

    ``encode``/``decode`` are the bound callables captured at detection time, and
    ``backend`` the name captured alongside them. The native binding is verified
    via ``_require_native_binding`` (hard-fail if not the native extension or a
    wrong backend label). Neither the loader global nor ``import memdio_rs`` is
    re-read here — that shared global is clobbered by the opposite backend's
    detection, so the caller's captured symbols are the only trustworthy handle.
    """
    # Hard-fail rather than measure the fallback under a Rust label.
    _require_native_binding(encode, decode, backend=backend, what="semantic scan")
    try:
        import memdio_rs_native as _rs
    except Exception as exc:  # pragma: no cover
        return {"available": False, "proxy": False, "reason": f"native extension unavailable: {exc}"}
    scan = getattr(_rs, "cosine_scan_top_k", None)
    if not callable(scan):
        return {
            "available": False,
            "proxy": False,
            "reason": "no Rust semantic scan exposed yet (crate implements codec only;"
                      " a cosine_scan_top_k entry would be measured here)",
        }

    try:
        vecs = _make_vectors(n_memories, SEMANTIC_VECTOR_DIM, seed=7)
        query_vec = _make_vectors(1, SEMANTIC_VECTOR_DIM, seed=99)[0]
        warmup = scan(vecs, query_vec, 5)
        samples: list[float] = []
        for _ in range(20):
            start = time.perf_counter()
            scan(vecs, query_vec, 5)
            samples.append(time.perf_counter() - start)
        stats = summarize(samples)
        stats.update({
            "available": True,
            "proxy": True,
            "reason": f"real Rust cosine-scan probe (cosine_scan_top_k); n_memories={n_memories},"
                      f" dim={SEMANTIC_VECTOR_DIM}",
            "n_memories": n_memories,
            "vector_dim": SEMANTIC_VECTOR_DIM,
        })
        return stats
    except Exception as exc:  # pragma: no cover
        return {"available": False, "proxy": False,
                "reason": f"Rust cosine-scan probe error: {exc}"}


# ---------------------------------------------------------------------------
# Gate decision (pure, unit-testable)
# ---------------------------------------------------------------------------
def parse_tolerance(env_value: str | None) -> dict:
    """An undefined/blank tolerance is a gate failure, not a 0.0 default."""
    if env_value is None or not str(env_value).strip():
        return {"explicit": False, "value": None,
                "reason": "MEMDIO_ACCURACY_TOLERANCE is not set"}
    try:
        value = float(env_value)
    except ValueError:
        return {"explicit": False, "value": None,
                "reason": f"MEMDIO_ACCURACY_TOLERANCE is not numeric: {env_value!r}"}
    if not (0.0 <= value <= 1.0):
        return {"explicit": False, "value": value,
                "reason": f"MEMDIO_ACCURACY_TOLERANCE out of range [0,1]: {value}"}
    return {"explicit": True, "value": value, "reason": None}


def evaluate_gate(report: dict) -> dict:
    """Return ``{"passed": bool, "failures": [str], "checks": {...}}``.

    Every condition is evaluated from the report; nothing is defaulted to a
    pass. The function is pure so the gate logic can be unit-tested without the
    real environment.
    """
    failures: list[str] = []
    checks: dict[str, bool] = {}

    # 1. Active Rust.
    backend = report.get("backend", {})
    rust_active = bool(backend.get("rust_active"))
    checks["active_rust"] = rust_active
    if not rust_active:
        failures.append(
            "active Rust: compiled extension not importable/active "
            f"({backend.get('rust_reason') or 'backend=' + str(backend.get('active'))})"
        )

    # 2. Explicit accuracy tolerance.
    tol = report.get("tolerance", {})
    tol_ok = bool(tol.get("explicit"))
    checks["tolerance_explicit"] = tol_ok
    if not tol_ok:
        failures.append(f"accuracy tolerance: {tol.get('reason') or 'not explicitly set'}")
    tolerance = tol.get("value") if tol_ok else None

    # 3. Codec measurements present for both backends, accuracy within tolerance.
    codec = report.get("codec", {})
    py_codec = codec.get("python") or {}
    rs_codec = codec.get("rust") or {}
    codec_present = bool(py_codec.get("mean_ms") is not None and rs_codec.get("mean_ms") is not None)
    checks["codec_measured"] = codec_present
    if py_codec.get("mean_ms") is None:
        failures.append(
            "codec: Python measurement missing"
            + (f" ({py_codec.get('reason')})" if py_codec.get("reason") else "")
        )
    if rs_codec.get("mean_ms") is None:
        failures.append(
            "codec: Rust measurement missing"
            + (f" ({rs_codec.get('reason')})" if rs_codec.get("reason") else "")
        )

    if tolerance is not None:
        for name, stats in (("python", py_codec), ("rust", rs_codec)):
            if stats.get("mean_ms") is None:
                continue
            wrong = stats.get("wrong_fraction")
            if wrong is None:
                failures.append(f"accuracy {name}: missing")
                continue
            if wrong > tolerance + 1e-9:
                failures.append(
                    f"accuracy {name}: wrong fraction {wrong:.4f} > tolerated {tolerance:.4f}"
                )
                checks[f"accuracy_{name}"] = False
            else:
                checks[f"accuracy_{name}"] = True

    codec_speedup = None
    if py_codec.get("mean_ms") and rs_codec.get("mean_ms"):
        codec_speedup = py_codec["mean_ms"] / rs_codec["mean_ms"]
    report["codec"]["speedup"] = codec_speedup

    # 4. Real semantic measurements on both sides.
    # A cosine-scan PROBE is recorded and labelled, but it is NOT the production
    # `StorageManager.semantic_search` path (real `vector_full_scan` + fastembed
    # embeddings). Per the strict gate contract, a proxy can never satisfy
    # `semantic_python_measured` / `semantic_rust_measured` or drive the speedup
    # check — missing real data FAILS, it is never substituted by a probe.
    sem = report.get("semantic", {})
    py_sem = sem.get("python") or {}
    rs_sem = sem.get("rust") or {}
    py_sem_ok = (
        bool(py_sem.get("available"))
        and not py_sem.get("proxy")
        and py_sem.get("mean_ms") is not None
    )
    rs_sem_ok = (
        bool(rs_sem.get("available"))
        and not rs_sem.get("proxy")
        and rs_sem.get("mean_ms") is not None
    )
    checks["semantic_python_measured"] = py_sem_ok
    checks["semantic_rust_measured"] = rs_sem_ok
    if not py_sem_ok:
        reason = py_sem.get("reason") or (
            "semantic measurement is a cosine-scan PROBE (proxy), not the real "
            "StorageManager.semantic_search path" if py_sem.get("proxy")
            else "unavailable"
        )
        failures.append(f"semantic: real Python measurement missing ({reason})")
    if not rs_sem_ok:
        reason = rs_sem.get("reason") or (
            "semantic measurement is a cosine-scan PROBE (proxy), not the real "
            "StorageManager.semantic_search path" if rs_sem.get("proxy")
            else "unavailable"
        )
        failures.append(f"semantic: real Rust measurement missing ({reason})")

    semantic_speedup = None
    if py_sem_ok and rs_sem_ok and rs_sem.get("mean_ms"):
        semantic_speedup = py_sem["mean_ms"] / rs_sem["mean_ms"]
    report["semantic"]["speedup"] = semantic_speedup

    # 5. >= 1.3x semantic speedup.
    speedup_ok = semantic_speedup is not None and semantic_speedup >= REQUIRED_SPEEDUP
    checks["semantic_speedup"] = speedup_ok
    if semantic_speedup is None:
        failures.append(f"semantic speedup >= {REQUIRED_SPEEDUP}x: data missing")
    elif semantic_speedup < REQUIRED_SPEEDUP:
        failures.append(
            f"semantic speedup {semantic_speedup:.3f}x < {REQUIRED_SPEEDUP}x"
        )

    # Proxy note: when a semantic measurement is a cosine-scan *probe* (embedding
    # generation excluded because fastembed/sqlite_vector are unavailable), record
    # it so the report never hides that the true embedding-dependent path did not
    # run. A probe is a real latency for the scan but is NOT a real semantic
    # measurement and therefore CANNOT satisfy the semantic gate (see BLOCKER above).
    if py_sem.get("available") and py_sem.get("proxy"):
        report["semantic"]["python"]["proxy_note"] = (
            "Python semantic latency is a cosine-scan probe (embedding generation "
            "excluded: fastembed/sqlite_vector unavailable); not the real "
            "StorageManager.semantic_search path."
        )
    if rs_sem.get("available") and rs_sem.get("proxy"):
        report["semantic"]["rust"]["proxy_note"] = (
            "Rust semantic latency is a cosine-scan probe over float vectors "
            "(cosine_scan_top_k); embedding generation excluded for both sides."
        )

    passed = not failures
    return {"passed": passed, "failures": failures, "checks": checks}


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------
def _fmt(v, nd=3):
    return "n/a" if v is None else f"{v:.{nd}f}"


def _fmt_speedup(v):
    return "n/a" if v is None else f"{v:.3f}x"


def render_markdown(report: dict) -> str:
    verdict = report["gate"]
    lines = [
        "# memdio Rust Phase-0 benchmark gate",
        "",
        f"- generated: {report['generated_utc']}",
        f"- host: {report['host']}",
        f"- python: {report['python']}",
        f"- active backend: **{report['backend']['active']}**",
        f"- accuracy tolerance (explicit): {report['tolerance'].get('value')}",
        f"- required semantic speedup: {REQUIRED_SPEEDUP}x",
        "",
        f"## Verdict: {'PASS' if verdict['passed'] else 'FAIL'}",
        "",
    ]
    if verdict["failures"]:
        lines.append("Failures:")
        lines += [f"- {f}" for f in verdict["failures"]]
    else:
        lines.append("All gate conditions satisfied.")
    lines += [
        "",
        "## Measurements",
        "",
        "| metric | Python | Rust | speedup |",
        "|--------|-------:|-----:|--------:|",
        f"| codec mean round-trip (ms) | {_fmt(report['codec']['python'].get('mean_ms'))} "
        f"| {_fmt(report['codec']['rust'].get('mean_ms'))} "
        f"| {_fmt_speedup(report['codec'].get('speedup'))} |",
        f"| codec accuracy | {_fmt(report['codec']['python'].get('accuracy'), 4)} "
        f"| {_fmt(report['codec']['rust'].get('accuracy'), 4)} | - |",
        f"| semantic mean query (ms) | {_fmt(report['semantic']['python'].get('mean_ms'))} "
        f"| {_fmt(report['semantic']['rust'].get('mean_ms'))} "
        f"| {_fmt_speedup(report['semantic'].get('speedup'))} |",
        "",
        "Codec here is the **real storage codec** (`MultiChannelEncoder`, MC3M). "
        "Storage Rust detail: "
        + (report["codec"]["rust"].get("reason") or "measured")
        + ".",
        "Standalone memdio_rs (MEM3) informational: "
        + (report["codec"].get("standalone_rust_info", {}).get("reason")
           or f"{_fmt(report['codec']['standalone_rust_info'].get('mean_ms'))} ms")
        + " (not a storage/semantic speedup).",
        "",
        "Semantic Python detail: "
        + (report["semantic"]["python"].get("reason") or "measured")
        + (
            " (proxy: not the production semantic_search path)"
            if report["semantic"]["python"].get("proxy")
            else ""
        ),
        "Semantic Rust detail: "
        + (report["semantic"]["rust"].get("reason") or "measured")
        + (
            " (proxy: not the production semantic_search path)"
            if report["semantic"]["rust"].get("proxy")
            else ""
        ),
        "",
        "## Checks",
        "",
    ]
    for name, ok in verdict["checks"].items():
        lines.append(f"- {'PASS' if ok else 'FAIL'} — {name}")
    lines += [
        "",
        "## Limitations",
        "",
        "- The **real** semantic path (`StorageManager.semantic_search`) needs"
        " `sqlite_vector` + `fastembed`; when they are absent the report measures a"
        " real cosine-scan **probe** over synthetic float vectors (a pure-Python"
        " re-implementation of the cosine-scan/ranking step, NOT the production"
        " `vector_full_scan` path) and flags it with `proxy: true` + a `proxy_note`."
        " Embedding generation (the model) is excluded for both sides because it is"
        " not a scan cost.",
        "- A probe is a *real* latency for the scan/ranking step but is NOT a real"
        " semantic measurement. `semantic_python_measured` /"
        " `semantic_rust_measured` require a genuine (non-proxy) measurement, and a"
        " probe can never satisfy the gate. The gate still requires >= 1.3x semantic"
        " speedup over real numbers on both sides.",
        "- Active Rust is required by the gate; the prebuilt"
        " `memdio_rs/*.so` may fail to `dlopen` ("
        "mis-aligned LINKEDIT string pool).",
        "- The isolated `memdio-rs/bench/benchmark.rs` criterion bench is preserved"
        " for pure-Rust codec microbenchmarks and is not this gate.",
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--roundtrips", type=int,
                        default=int(os.environ.get("MEMDIO_BENCH_ROUNTRIPS", "20")),
                        help="encode/decode round-trips per sample")
    parser.add_argument("--semantic-memories", type=int, default=50,
                        help="memories ingested for the real semantic benchmark")
    parser.add_argument("--semantic-top-k", type=int, default=5)
    parser.add_argument("--out-dir", default=str(Path(__file__).resolve().parent / "results"))
    args = parser.parse_args(argv)

    # --- Backend detection (real, not assumed) ---
    rust_enc = rust_dec = None
    try:
        rust_enc, rust_dec, rust_backend = _load_backend(use_rust=True)
    except Exception as exc:  # pragma: no cover
        rust_backend = f"error: {exc}"
    try:
        py_enc, py_dec, py_backend = _load_backend(use_rust=False)
    except Exception as exc:  # pragma: no cover
        print(f"harness error: cannot load Python backend: {exc}", file=sys.stderr)
        return 2

    rust_active = rust_backend == "rust"

    report: dict = {
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "host": platform.platform(),
        "python": platform.python_version(),
        "required_speedup": REQUIRED_SPEEDUP,
        "backend": {
            "active": rust_backend,
            "python": py_backend,
            "rust_active": rust_active,
            "rust_reason": None if rust_active else f"loader reported {rust_backend!r}",
        },
        "tolerance": parse_tolerance(os.environ.get("MEMDIO_ACCURACY_TOLERANCE")),
        "codec": {
            "python": measure_storage_codec(SAMPLE_TEXTS, args.roundtrips),
            "rust": measure_storage_codec_rust(rust_enc, rust_dec, rust_backend),
            "standalone_rust_info": measure_standalone_codec_rust(
                args.roundtrips, rust_enc, rust_dec, rust_backend
            ),
        },
        "semantic": {
            "python": measure_semantic_python(
                args.semantic_memories, SEMANTIC_QUERIES, args.semantic_top_k
            ),
            "rust": measure_semantic_rust(args.semantic_memories, rust_enc, rust_dec, rust_backend),
        },
    }

    report["gate"] = evaluate_gate(report)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "bench_gate.json"
    md_path = out_dir / "bench_gate.md"
    json_path.write_text(json.dumps(report, indent=2) + "\n")
    md_path.write_text(render_markdown(report) + "\n")

    print("# memdio Rust Phase-0 benchmark gate")
    print(f"# active backend: {report['backend']['active']}")
    print(f"# tolerance: {report['tolerance']}")
    print(f"# python codec: {_fmt(report['codec']['python'].get('mean_ms'))} ms, "
          f"accuracy {_fmt(report['codec']['python'].get('accuracy'), 4)}")
    print(f"# rust codec:   {report['codec']['rust'].get('reason') or _fmt(report['codec']['rust'].get('mean_ms')) + ' ms'}")
    print(f"# python semantic: {report['semantic']['python'].get('reason') or _fmt(report['semantic']['python'].get('mean_ms')) + ' ms'}")
    print(f"# rust semantic:   {report['semantic']['rust'].get('reason') or _fmt(report['semantic']['rust'].get('mean_ms')) + ' ms'}")
    print("#" + "-" * 60)
    if report["gate"]["passed"]:
        print("# GATE: PASS")
    else:
        print("# GATE: FAIL")
        for failure in report["gate"]["failures"]:
            print(f"  - {failure}")
    print(f"# wrote {json_path}")
    print(f"# wrote {md_path}")
    return 0 if report["gate"]["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
