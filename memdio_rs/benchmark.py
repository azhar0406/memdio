"""Reproducible baseline benchmark for the memdio_rs codec.

Runs a realistic store -> retrieve round-trip and a full codec pipeline, then
reports latency, throughput, and peak memory. Pure-Python implementation only
— no remote calls, no network access.

Usage:
    python -m memdio_rs.benchmark      # full run
    python -m memdio_rs.benchmark --short  # fast, smaller workload
"""

from __future__ import annotations

import argparse
import gc
import statistics
import time
import tracemalloc
from dataclasses import dataclass, field, asdict
from typing import Callable, List

import memdio_rs


# Realistic sample corpus: dated, structured sentences like real conversations.
CORPUS = [
    "User bought a 20-pound bag of feed for $12 on March 1, 2025.",
    "The team shipped version 2.1 on March 15, 2025 in Boston.",
    "User prefers dark roasts and avoids oat milk in espresso.",
    "Meeting with Priest at 3pm to discuss the orange chair order.",
    "User commutes 5 miles to work daily and bikes on weekends.",
    "The quick brown fox jumps over the lazy dog near the old barn.",
    "User owns 3 model kits: a Tamiya Spitfire, a tank, and a plane.",
    "Reminder: renew the car insurance before the end of March 2025.",
]


@dataclass
class Metrics:
    roundtrips: int = 0
    total_text_bytes: int = 0
    encode_seconds: float = 0.0
    decode_seconds: float = 0.0
    mean_latency_us: float = 0.0
    median_latency_us: float = 0.0
    p95_latency_us: float = 0.0
    throughput_per_sec: float = 0.0
    peak_traced_bytes: int = 0
    samples: List[float] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


def run_roundtrips(texts: List[str], iterations: int) -> Metrics:
    """Run ``iterations`` round-trips over ``texts`` and collect timing/metrics.

    The pure-Python DFT-based decode is O(n^2) per segment (seconds per call at
    reference payload sizes), so this benchmark is a correctness + ordering check
    with a small iteration cap. The encode path is fast and is where the Python
    fallback is competitive; the decode latency is documented as a limitation.
    """
    m = Metrics(roundtrips=iterations * len(texts))

    # Warm-up / correctness: ensure every text round-trips exactly once.
    for t in texts:
        signal = memdio_rs.encode(t)
        decoded = memdio_rs.decode(signal)
        if decoded != t:
            raise AssertionError(f"round-trip mismatch: {decoded!r} != {t!r}")

    latencies_us: List[float] = []
    for _ in range(iterations):
        for t in texts:
            gc.collect()
            tracemalloc.start()
            t0 = time.perf_counter()
            signal = memdio_rs.encode(t)
            e1 = time.perf_counter()
            decoded = memdio_rs.decode(signal)
            e2 = time.perf_counter()

            if decoded != t:
                raise AssertionError(f"round-trip mismatch: {decoded!r} != {t!r}")

            latencies_us.append((e2 - t0) * 1e6)
            m.encode_seconds += e1 - t0
            m.decode_seconds += e2 - e1
            m.total_text_bytes += len(t.encode("utf-8"))
            cur, peak = tracemalloc.get_traced_memory()
            m.peak_traced_bytes = max(m.peak_traced_bytes, peak)
            tracemalloc.stop()

    m.samples = latencies_us
    if latencies_us:
        m.mean_latency_us = statistics.mean(latencies_us)
        m.median_latency_us = statistics.median(latencies_us)
        s = sorted(latencies_us)
        idx = min(len(s) - 1, int(0.95 * len(s)))
        m.p95_latency_us = s[idx]
        total = m.encode_seconds + m.decode_seconds
        if total > 0:
            m.throughput_per_sec = m.roundtrips / total
    return m


def main() -> None:
    parser = argparse.ArgumentParser(description="memdio_rs baseline benchmark")
    parser.add_argument("--short", action="store_true", help="smaller/faster workload")
    args = parser.parse_args()

    texts = CORPUS if not args.short else CORPUS[:1]
    iterations = 2 if args.short else 20

    print(f"benchmark workload: {len(texts)} texts x {iterations} iterations = {len(texts) * iterations} round-trips")
    print(f"backend: {_loader_backend()}")
    print()

    m = run_roundtrips(texts, iterations)

    print(f"round-trips          : {m.roundtrips}")
    print(f"total text bytes     : {m.total_text_bytes}")
    print(f"encode time (s)      : {m.encode_seconds:.4f}")
    print(f"decode time (s)      : {m.decode_seconds:.4f}")
    print(f"mean latency (us)    : {m.mean_latency_us:.2f}")
    print(f"median latency (us)  : {m.median_latency_us:.2f}")
    print(f"p95 latency (us)     : {m.p95_latency_us:.2f}")
    print(f"throughput (iters/s) : {m.throughput_per_sec:.1f}")
    print(f"peak traced mem (B)  : {m.peak_traced_bytes}")
    print()
    print("baseline complete.")


def _loader_backend() -> str:
    try:
        from memdio_rs import _loader

        return _loader.backend()
    except Exception:
        return "unknown"


if __name__ == "__main__":
    main()
