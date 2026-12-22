"""Unit tests for the Phase-0 profiling harness helpers.

These only test the deterministic, side-effect-free pieces (corpus/query
generation, vector normalisation, percentile math, ranking). They do not run
the timed workloads -- ``profile_memdio.py`` itself is the measurement entry
point.
"""
from __future__ import annotations

import numpy as np

from profiling.profile_memdio import (
    fts_queries,
    percentiles,
    rank,
    summarize,
    synthetic_corpus,
    synthetic_query_vectors,
    synthetic_vectors,
)


def test_synthetic_corpus_is_deterministic_and_unique():
    a = synthetic_corpus(50)
    b = synthetic_corpus(50)
    assert a == b
    assert len(a) == 50
    assert len(set(a)) == 50
    assert all(len(t) >= 50 for t in a)


def test_fts_queries_are_multiword_and_nonempty():
    q = fts_queries(12)
    assert len(q) == 12
    assert all(len(x.split()) >= 2 for x in q)


def test_synthetic_vectors_are_unit_norm_float32():
    m = synthetic_vectors(40)
    assert m.shape == (40, 384)
    assert m.dtype == np.float32
    norms = np.linalg.norm(m, axis=1)
    assert np.allclose(norms, 1.0, atol=1e-5)


def test_synthetic_query_vectors_are_unit_norm():
    m = synthetic_query_vectors(7)
    assert m.shape == (7, 384)
    assert np.allclose(np.linalg.norm(m, axis=1), 1.0, atol=1e-5)


def test_percentiles_cover_range():
    samples = [float(i) for i in range(1, 101)]
    p = percentiles(samples, qs=(50, 95, 99))
    assert p["p50"] == 51.0
    assert p["p95"] == 95.0
    assert p["p99"] == 99.0


def test_summarize_reports_throughput():
    s = summarize("x", [0.001, 0.002, 0.003], 3)
    assert s["n_ops"] == 3
    assert abs(s["mean_ms"] - 2.0) < 1e-9
    assert abs(s["total_s"] - 0.006) < 1e-9
    assert abs(s["ops_per_sec"] - 500.0) < 1e-6


def test_rank_orders_by_total_cost_and_shares_sum_to_100():
    workloads = [
        {"workload": "cheap", "total_s": 1.0, "mean_ms": 1.0, "ops_per_sec": 1.0},
        {"workload": "pricey", "total_s": 9.0, "mean_ms": 9.0, "ops_per_sec": 0.1},
    ]
    ranked = rank(workloads)
    assert [r["workload"] for r in ranked] == ["pricey", "cheap"]
    assert abs(sum(r["share_of_total_pct"] for r in ranked) - 100.0) < 1e-9
    assert ranked[0]["rank_by_total_cost"] == 1
