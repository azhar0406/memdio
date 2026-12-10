#!/usr/bin/env python3
"""Reproducible profiling harness for memdio Phase 0 (baseline measurement).

Profile scope (owned by the profiling workstream only):
  * ``store``     -- StorageManager.store() (encode + FLAC write + FTS insert)
  * ``retrieve``  -- StorageManager.retrieve() (FLAC read + codec decode)
  * ``fts``       -- StorageManager.search() (FTS5 MATCH over the corpus)
  * ``semantic``  -- top-k cosine scan over 384-dim vectors, mirroring the
                     work done by sqlite-vector's ``vector_full_scan``.

This harness never edits packaging or the strict benchmark gate. It only
measures the *current Python implementation* so later Rust work has a baseline.

Environment limitations reported honestly in the output:
  * ``fastembed`` and ``sqlite_vector`` are not installed here, so the real
    ``StorageManager.semantic_search`` path cannot run. The semantic workload
    therefore uses synthetic unit-normalised float32 vectors and a numpy
    brute-force scan -- the same shape of work the sqlite-vector full scan does.
  * The compiled ``memdio_rs`` extension is not importable as the active
    backend (stale/broken ``.so``), so all numbers here are the Python
    fallback. ``backend`` in the JSON records what was actually active.

Usage:
  .venv/bin/python profiling/profile_memdio.py
  .venv/bin/python profiling/profile_memdio.py --corpus 40 --quick
  .venv/bin/python profiling/profile_memdio.py --corpus 200 --out-dir profiling/results
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import statistics
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

VECTOR_DIM = 384

# --- Deterministic synthetic corpus -----------------------------------------
_PRODUCTS = ["orange chair", "walnut desk", "linen sofa", "ceramic mug", "brass lamp"]
_ATTRIBUTES = ["dark roast", "oat milk", "cold brew", "green tea", "sparkling water"]
_CITIES = ["Lisbon", "Kyoto", "Montreal", "Oslo", "Porto"]


def synthetic_corpus(n: int, seed: int = 1729) -> list[str]:
    """Return ``n`` deterministic, varied memory strings for the workloads.

    Templates deliberately repeat query terms so FTS returns multiple rows and
    semantic vectors are meaningful; a unique index is embedded so every row is
    distinct and retrievable by its own id.
    """
    rng = np.random.default_rng(seed)
    texts = []
    for i in range(n):
        product = _PRODUCTS[i % len(_PRODUCTS)]
        attr = _ATTRIBUTES[(i * 3) % len(_ATTRIBUTES)]
        city = _CITIES[(i * 7) % len(_CITIES)]
        qty = int(rng.integers(1, 40))
        price = int(rng.integers(50, 900))
        texts.append(
            f"Record {i:05d}: the team in {city} bought {qty} units of the "
            f"{product} for ${price}. Preference: {attr}; avoid decaf after noon."
        )
    return texts


def fts_queries(n: int) -> list[str]:
    """Deterministic query strings exercising multi-word FTS5 matching."""
    base = ["orange chair", "walnut desk", "dark roast", "cold brew", "Lisbon team"]
    out = []
    for i in range(n):
        out.append(base[i % len(base)])
    return out


def synthetic_vectors(n: int, seed: int = 4242) -> np.ndarray:
    """Unit-normalised float32 (n, 384) matrix standing in for stored embeddings."""
    rng = np.random.default_rng(seed)
    m = rng.standard_normal((n, VECTOR_DIM)).astype(np.float32)
    m /= np.linalg.norm(m, axis=1, keepdims=True)
    return m


def synthetic_query_vectors(n: int, seed: int = 99) -> np.ndarray:
    rng = np.random.default_rng(seed)
    m = rng.standard_normal((n, VECTOR_DIM)).astype(np.float32)
    m /= np.linalg.norm(m, axis=1, keepdims=True)
    return m


# --- Timing helpers ---------------------------------------------------------
def percentiles(samples: list[float], qs=(50, 95, 99)) -> dict[str, float]:
    if not samples:
        return {}
    arr = sorted(samples)
    out = {}
    for q in qs:
        idx = min(len(arr) - 1, int(round(q / 100.0 * (len(arr) - 1))))
        out[f"p{q}"] = arr[idx]
    return out


def summarize(name: str, samples: list[float], n_ops: int) -> dict:
    total = sum(samples)
    mean = total / len(samples) if samples else 0.0
    stats = {
        "workload": name,
        "n_ops": n_ops,
        "samples": len(samples),
        "total_s": total,
        "mean_ms": mean * 1000.0,
        "min_ms": min(samples) * 1000.0 if samples else 0.0,
        "max_ms": max(samples) * 1000.0 if samples else 0.0,
        "ops_per_sec": (len(samples) / total) if total > 0 else 0.0,
    }
    stats.update({k: v * 1000.0 for k, v in percentiles(samples).items()})
    return stats


# --- Workloads --------------------------------------------------------------
def run_store(store, texts: list[str]) -> tuple[list[str], dict]:
    ids: list[str] = []
    samples: list[float] = []
    for text in texts:
        start = time.perf_counter()
        ids.append(store.store(text, detect=False))
        samples.append(time.perf_counter() - start)
    return ids, summarize("store", samples, len(texts))


def run_retrieve(store, id_text: dict[str, str], repeats: int) -> dict:
    samples: list[float] = []
    errors = 0
    mismatches = 0
    for _ in range(repeats):
        for mem_id, expected in id_text.items():
            start = time.perf_counter()
            try:
                out = store.retrieve(mem_id)
                if out != expected:
                    mismatches += 1
            except Exception:
                errors += 1
            samples.append(time.perf_counter() - start)
    stats = summarize("retrieve", samples, len(id_text) * repeats)
    ok = len(samples) - errors - mismatches
    stats["decode_errors"] = errors
    stats["decode_mismatches"] = mismatches
    stats["decode_success_rate"] = ok / max(1, len(samples))
    return stats


def run_fts(store, queries: list[str], repeats: int) -> dict:
    samples: list[float] = []
    hits = 0
    for _ in range(repeats):
        for q in queries:
            start = time.perf_counter()
            hits += len(store.search(q))
            samples.append(time.perf_counter() - start)
    stats = summarize("fts", samples, len(queries) * repeats)
    stats["hits_total"] = hits
    stats["hits_per_query"] = hits / max(1, len(queries) * repeats)
    return stats


def run_accuracy(store, id_text: dict[str, str]) -> dict:
    """One full pass over every stored id to measure true round-trip accuracy."""
    errors: list[str] = []
    mismatches: list[str] = []
    for mem_id, expected in id_text.items():
        try:
            if store.retrieve(mem_id) != expected:
                mismatches.append(mem_id)
        except Exception:
            errors.append(mem_id)
    total = len(id_text)
    ok = total - len(errors) - len(mismatches)
    return {
        "total": total,
        "ok": ok,
        "decode_errors": len(errors),
        "decode_mismatches": len(mismatches),
        "success_rate": ok / max(1, total),
        "error_ids": errors,
        "mismatch_ids": mismatches,
    }


def run_semantic(vectors: np.ndarray, query_vectors: np.ndarray, top_k: int) -> dict:
    """Top-k cosine scan mirroring sqlite-vector's vector_full_scan work."""
    # Warm up numpy/allocator so the first timed query is not an outlier.
    for q in query_vectors[: min(3, len(query_vectors))]:
        scores = vectors @ q
        np.argpartition(scores, -top_k)[-top_k:]
    samples: list[float] = []
    for q in query_vectors:
        start = time.perf_counter()
        scores = vectors @ q  # vectors already unit-normalised
        np.argpartition(scores, -top_k)[-top_k:]
        samples.append(time.perf_counter() - start)
    stats = summarize("semantic_scan", samples, len(query_vectors))
    stats["corpus_size"] = int(vectors.shape[0])
    stats["dim"] = int(vectors.shape[1])
    stats["top_k"] = top_k
    # Per-vector cost lets callers extrapolate to other corpus sizes.
    stats["us_per_vector"] = (stats["mean_ms"] * 1000.0) / max(1, vectors.shape[0])
    return stats


def run_store_decomposition(texts: list[str], repeats: int) -> dict:
    """Split store() into encode vs FLAC-write for attribution."""
    from memdio.core.multichannel import MultiChannelEncoder
    from memdio.core.storage import _signal_to_flac_blob

    enc = MultiChannelEncoder()
    enc_samples, flac_samples = [], []
    for _ in range(repeats):
        for text in texts:
            start = time.perf_counter()
            signal = enc.encode(text)
            enc_samples.append(time.perf_counter() - start)
            start = time.perf_counter()
            _signal_to_flac_blob(signal, enc.sample_rate)
            flac_samples.append(time.perf_counter() - start)
    return {
        "encode": summarize("store.encode", enc_samples, len(texts) * repeats),
        "flac_write": summarize("store.flac_write", flac_samples, len(texts) * repeats),
    }


def run_retrieve_decomposition(store, id_text: dict[str, str], repeats: int) -> dict:
    """Split retrieve() into FLAC-read vs decode for attribution."""
    from memdio.core.multichannel import MultiChannelEncoder
    from memdio.core.storage import _flac_blob_to_signal

    rows = {
        mid: store._conn.execute(
            "SELECT flac_blob, encoder_version FROM memories WHERE id=?", (mid,)
        ).fetchone()
        for mid in id_text
    }
    flac_samples, dec_samples = [], []
    dec_errors = 0
    for _ in range(repeats):
        for mem_id in id_text:
            blob, enc_ver = rows[mem_id]
            start = time.perf_counter()
            signal, sample_rate = _flac_blob_to_signal(blob)
            flac_samples.append(time.perf_counter() - start)
            encoder = MultiChannelEncoder(sample_rate=sample_rate)
            start = time.perf_counter()
            try:
                encoder.decode(signal)
            except Exception:
                dec_errors += 1
            dec_samples.append(time.perf_counter() - start)
    out = {
        "flac_read": summarize("retrieve.flac_read", flac_samples, len(id_text) * repeats),
        "decode": summarize("retrieve.decode", dec_samples, len(id_text) * repeats),
    }
    out["decode"]["decode_errors"] = dec_errors
    return out


# --- Reporting --------------------------------------------------------------
def rank(workloads: list[dict]) -> list[dict]:
    ranked = []
    total = sum(w["total_s"] for w in workloads) or 1.0
    for w in sorted(workloads, key=lambda x: x["total_s"], reverse=True):
        ranked.append({
            "rank_by_total_cost": len(ranked) + 1,
            "workload": w["workload"],
            "total_s": w["total_s"],
            "share_of_total_pct": 100.0 * w["total_s"] / total,
            "mean_ms": w["mean_ms"],
            "p50_ms": w.get("p50"),
            "p95_ms": w.get("p95"),
            "ops_per_sec": w["ops_per_sec"],
        })
    return ranked


def render_markdown(results: dict) -> str:
    lines = [
        "# memdio Phase-0 profiling baseline",
        "",
        f"- generated: {results['generated_utc']}",
        f"- host: {results['host']}",
        f"- python: {results['python']}",
        f"- codec backend: **{results['backend']}**",
        f"- corpus size: {results['corpus_size']}",
        f"- repeats: {results['repeats']}",
        f"- db size: {results['db_size_bytes']} bytes",
        "",
        "## Ranked workloads (by total measured cost in this run)",
        "",
        "| rank | workload | total s | share % | mean ms | p50 ms | p95 ms | ops/s |",
        "|-----:|----------|--------:|--------:|--------:|-------:|-------:|------:|",
    ]
    for r in results["ranked"]:
        lines.append(
            f"| {r['rank_by_total_cost']} | {r['workload']} | {r['total_s']:.4f} | "
            f"{r['share_of_total_pct']:.1f} | {r['mean_ms']:.3f} | "
            f"{r['p50_ms']:.3f} | {r['p95_ms']:.3f} | {r['ops_per_sec']:.1f} |"
        )
    lines += ["", "## Per-workload detail", ""]
    for w in results["workloads"]:
        lines.append(f"### {w['workload']}")
        lines.append("")
        lines.append(f"- ops: {w['n_ops']}, total: {w['total_s']:.4f}s")
        lines.append(
            f"- mean {w['mean_ms']:.3f} ms, p50 {w.get('p50', 0):.3f} ms, "
            f"p95 {w.get('p95', 0):.3f} ms, max {w['max_ms']:.3f} ms"
        )
        lines.append(f"- throughput: {w['ops_per_sec']:.1f} ops/s")
        if "decode_success_rate" in w:
            lines.append(
                f"- decode success rate: {w['decode_success_rate'] * 100:.1f}% "
                f"({w['decode_errors']} errors, {w['decode_mismatches']} mismatches)"
            )
        if "hits_per_query" in w:
            lines.append(f"- FTS hits/query: {w['hits_per_query']:.2f}")
        if "us_per_vector" in w:
            lines.append(f"- per-vector scan cost: {w['us_per_vector']:.3f} us/vector")
        lines.append("")
    if results.get("decomposition"):
        lines += ["## Store / retrieve decomposition", ""]
        for group, parts in results["decomposition"].items():
            lines.append(f"### {group}")
            lines.append("")
            for name, w in parts.items():
                lines.append(
                    f"- {name}: mean {w['mean_ms']:.3f} ms, p95 {w.get('p95', 0):.3f} ms, "
                    f"{w['ops_per_sec']:.1f} ops/s"
                )
            lines.append("")
    acc = results.get("roundtrip_accuracy")
    if acc:
        lines += [
            "## Full-corpus store -> retrieve accuracy",
            "",
            f"- {acc['ok']}/{acc['total']} round-trips exact "
            f"({acc['success_rate'] * 100:.1f}% success)",
            f"- decode errors: {acc['decode_errors']}, mismatches: {acc['decode_mismatches']}",
            "",
        ]
    lines += [
        "## Limitations",
        "",
        f"- {results['limitations']}",
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=int, default=200, help="number of memories to store")
    parser.add_argument("--queries", type=int, default=50, help="FTS/semantic query count")
    parser.add_argument("--retrieves", type=int, default=50, help="unique ids to retrieve per pass")
    parser.add_argument("--repeats", type=int, default=3, help="repeat passes for retrieve/fts")
    parser.add_argument("--top-k", type=int, default=5, help="semantic top-k")
    parser.add_argument("--decomp-samples", type=int, default=20, help="samples for decomposition")
    parser.add_argument("--out-dir", default=str(Path(__file__).resolve().parent / "results"))
    parser.add_argument("--quick", action="store_true", help="small fast run (corpus=30)")
    args = parser.parse_args(argv)

    if args.quick and args.corpus == 200:
        args.corpus = 30
        args.queries = 10
        args.retrieves = 10
        args.repeats = 1
        args.decomp_samples = 5

    from datetime import datetime, timezone

    from memdio.core.storage import StorageManager
    import memdio_rs._loader as _loader

    backend = _loader.backend()

    corpus = synthetic_corpus(args.corpus)
    queries = fts_queries(args.queries)
    vectors = synthetic_vectors(args.corpus)
    qvectors = synthetic_query_vectors(args.queries)

    tmp = tempfile.mkdtemp(prefix="memdio-profile-")
    store = StorageManager(base_path=tmp)
    try:
        ids, store_stats = run_store(store, corpus)

        # Warm caches before timed retrieve/FTS passes.
        for mid in ids[: min(5, len(ids))]:
            try:
                store.retrieve(mid)
            except Exception:
                pass
        for q in queries[:3]:
            store.search(q)

        retrieve_ids = ids[: min(args.retrieves, len(ids))]
        id_text = {mid: corpus[i] for i, mid in enumerate(ids[: len(retrieve_ids)])}
        retrieve_stats = run_retrieve(store, id_text, args.repeats)
        fts_stats = run_fts(store, queries, args.repeats)
        semantic_stats = run_semantic(vectors, qvectors, args.top_k)
        accuracy = run_accuracy(store, {mid: corpus[i] for i, mid in enumerate(ids)})

        decomp_ids = {
            mid: corpus[i]
            for i, mid in enumerate(ids[: min(args.decomp_samples, len(ids))])
        }
        decomp_texts = corpus[: min(args.decomp_samples, len(corpus))]
        decomposition = {
            "store": run_store_decomposition(decomp_texts, 1),
            "retrieve": run_retrieve_decomposition(store, decomp_ids, 1),
        }

        db_path = os.path.join(tmp, "index.db")
        db_size = sum(
            os.path.getsize(p)
            for p in (db_path, db_path + "-wal", db_path + "-shm")
            if os.path.exists(p)
        )
        stats = store.stats()
    finally:
        store.close()

    workloads = [store_stats, retrieve_stats, fts_stats, semantic_stats]
    results = {
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "host": platform.platform(),
        "python": platform.python_version(),
        "backend": backend,
        "corpus_size": args.corpus,
        "queries": args.queries,
        "repeats": args.repeats,
        "top_k": args.top_k,
        "db_size_bytes": db_size,
        "db_stats": stats,
        "workloads": workloads,
        "decomposition": decomposition,
        "roundtrip_accuracy": accuracy,
        "ranked": rank(workloads),
        "limitations": (
            "fastembed and sqlite_vector are unavailable in this environment, so the real "
            "semantic_search path was not exercised; the semantic workload is a numpy "
            "brute-force scan over synthetic unit-normalised 384-dim vectors, mirroring "
            "sqlite-vector's vector_full_scan. The active codec backend is reported above; "
            "the compiled memdio_rs extension is not importable as the active backend here."
        ),
    }

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "profiling_baseline.json"
    md_path = out_dir / "profiling_baseline.md"
    json_path.write_text(json.dumps(results, indent=2) + "\n")
    md_path.write_text(render_markdown(results) + "\n")

    # Console summary (short; the artifacts hold the full data).
    print(f"backend={backend} corpus={args.corpus} db={db_size}B")
    print(f"  roundtrip accuracy: {accuracy['ok']}/{accuracy['total']} "
          f"({accuracy['success_rate'] * 100:.1f}%)")
    for r in results["ranked"]:
        print(f"  #{r['rank_by_total_cost']} {r['workload']:<14} "
              f"mean={r['mean_ms']:.3f}ms  total={r['total_s']:.3f}s  "
              f"{r['ops_per_sec']:.0f} ops/s")
    print(f"wrote {json_path}")
    print(f"wrote {md_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
