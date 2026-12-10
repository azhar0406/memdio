"""Baseline storage benchmark: store, retrieve, FTS, and semantic profiling.

Runs the real ``memdio`` storage pipeline end-to-end (FLAC audio blobs, SQLite,
FTS5, and semantic embeddings when available) and reports ranked "hot" functions
by cumulative runtime, plus latency, throughput, and peak memory. Pure local,
no remote calls, no network.

Usage:
    python -m memdio_rs.benchmark_storage            # full run
    python -m memdio_rs.benchmark_storage --short    # fast, smaller workload
"""

from __future__ import annotations

import argparse
import statistics
import time
from collections import defaultdict
from dataclasses import dataclass, field, asdict
from typing import Callable, Dict, List

# Import the memdio storage layer lazily so the benchmark works even if the full
# memdio package (fastembed, sqlite-vector, etc.) is not installed.
try:
    from memdio.core.storage import StorageManager  # type: ignore
    from memdio.core.encoder import BinaryEncoder  # type: ignore
    _HAVE_MEMDIO = True
except Exception:
    _HAVE_MEMDIO = False


@dataclass
class FuncTiming:
    name: str
    calls: int
    total_seconds: float
    mean_seconds: float = 0.0
    hits: int = 0


@dataclass
class StorageMetrics:
    store_count: int = 0
    retrieve_count: int = 0
    fts_count: int = 0
    store_seconds: float = 0.0
    retrieve_seconds: float = 0.0
    mean_store_us: float = 0.0
    mean_retrieve_us: float = 0.0
    throughput_per_sec: float = 0.0
    peak_traced_bytes: int = 0
    hot_functions: List[dict] = field(default_factory=list)
    stats: dict = field(default_factory=dict)


def _timing_decorator(func_timings: Dict[str, FuncTiming]):
    def deco(fn: Callable):
        name = fn.__qualname__

        def wrapper(*args, **kwargs):
            t0 = time.perf_counter()
            try:
                return fn(*args, **kwargs)
            finally:
                dt = time.perf_counter() - t0
                ft = func_timings.get(name)
                if ft is None:
                    ft = FuncTiming(name=name, calls=0, total_seconds=0.0)
                    func_timings[name] = ft
                ft.calls += 1
                ft.total_seconds += dt
        return wrapper
    return deco


def _run_store_benchmark(storage, texts: List[str]) -> StorageMetrics:
    m = StorageMetrics(store_count=len(texts))
    func_timings: Dict[str, FuncTiming] = {}

    # Wrap the storage methods that dominate the store/retrieve cost so we can
    # rank the "hot" functions. These are monkey-patched on the instance only,
    # leaving the core module untouched.
    orig_store = storage.store
    orig_retrieve = storage.retrieve
    storage.store = _timing_decorator(func_timings)(orig_store)
    storage.retrieve = _timing_decorator(func_timings)(orig_retrieve)
    # The storage layer builds its codec internally; patch the codec classes'
    # methods globally so their cost is captured. This does not modify the core
    # module's source — it only installs timing wrappers at benchmark time.
    try:
        from memdio.core.multichannel import MultiChannelEncoder  # type: ignore

        MultiChannelEncoder.encode = _timing_decorator(func_timings)(
            MultiChannelEncoder.encode
        )
        MultiChannelEncoder.decode = _timing_decorator(func_timings)(
            MultiChannelEncoder.decode
        )
    except Exception:
        pass

    for t in texts:
        t0 = time.perf_counter()
        mem_id = storage.store(t)
        m.store_seconds += time.perf_counter() - t0
        # retrieve round-trip
        r0 = time.perf_counter()
        retrieved = storage.retrieve(mem_id)
        m.retrieve_seconds += time.perf_counter() - r0
        m.retrieve_count += 1
        assert retrieved == t, f"retrieve mismatch: {retrieved!r} != {t!r}"
        # FTS search
        results = storage.search("the")
        m.fts_count += len(results)

    # collect peak memory
    gc = __import__("gc")
    gc.collect()
    import tracemalloc
    tracemalloc.start()
    for t in texts[:10]:
        storage.store(t)
    _, peak = tracemalloc.get_traced_memory()
    m.peak_traced_bytes = peak
    tracemalloc.stop()

    # rank hot functions
    hots = sorted(func_timings.values(), key=lambda f: f.total_seconds, reverse=True)
    for ft in hots:
        ft.mean_seconds = ft.total_seconds / ft.calls if ft.calls else 0.0
    m.hot_functions = [asdict(ft) for ft in hots]

    m.mean_store_us = (m.store_seconds / m.store_count) * 1e6 if m.store_count else 0.0
    m.mean_retrieve_us = (m.retrieve_seconds / m.retrieve_count) * 1e6 if m.retrieve_count else 0.0
    total = m.store_seconds + m.retrieve_seconds
    if total > 0:
        m.throughput_per_sec = (m.store_count + m.retrieve_count) / total
    return m


def main() -> None:
    parser = argparse.ArgumentParser(description="memdio storage baseline benchmark")
    parser.add_argument("--short", action="store_true", help="smaller/faster workload")
    args = parser.parse_args()

    if not _HAVE_MEMDIO:
        print("memdio core not importable; skipping storage benchmark.")
        return

    storage = StorageManager(base_path="/tmp/memdio_bench_store")
    texts = [
        "The user bought a 20-pound bag of feed for $12 on March 1, 2025.",
        "The team shipped version 2.1 on March 15, 2025 in Boston.",
        "User prefers dark roasts and avoids oat milk in espresso.",
        "Meeting with Priest at 3pm to discuss the orange chair order.",
        "User commutes 5 miles to work daily and bikes on weekends.",
    ]
    if not args.short:
        texts = texts * 20

    print(f"storage workload: {len(texts)} stores")
    print(f"storage backend: vector={storage._has_vector}")
    print()

    m = _run_store_benchmark(storage, texts)

    print(f"stores             : {m.store_count}")
    print(f"retrieves          : {m.retrieve_count}")
    print(f"fts hits           : {m.fts_count}")
    print(f"store time (s)     : {m.store_seconds:.4f}")
    print(f"retrieve time (s)  : {m.retrieve_seconds:.4f}")
    print(f"mean store (us)    : {m.mean_store_us:.2f}")
    print(f"mean retrieve (us) : {m.mean_retrieve_us:.2f}")
    print(f"throughput (ops/s) : {m.throughput_per_sec:.1f}")
    print(f"peak traced mem(B) : {m.peak_traced_bytes}")
    print()
    print("Ranked hot functions (by total seconds):")
    print(f"  {'function':50s} {'calls':>8s} {'total(s)':>10s} {'mean(us)':>10s}")
    for hf in m.hot_functions[:10]:
        print(f"  {hf['name']:50s} {hf['calls']:>8d} {hf['total_seconds']:>10.4f} {hf['mean_seconds']*1e6:>10.2f}")
    print()
    storage.close()
    print("storage benchmark complete.")


if __name__ == "__main__":
    main()
