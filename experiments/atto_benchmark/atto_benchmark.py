#!/usr/bin/env python3
"""Isolated, reproducible Atto vs memdio-retrieval benchmark on LongMemEval.

Scope
-----
This compares the *retrieval stage* of memdio (bge-small dense + FTS5 + RRF)
with Atto dense embeddings and the same FTS5/RRF hybrid, on identical questions
and per-question haystack sessions from LongMemEval-S.

What is intentionally NOT included
----------------------------------
- No LLM fact extraction or answer generation (paid/no-LLM constraint). memdio's
  production `recall` routes aggregation/temporal questions to LLM-extracted
  facts; that stage is out of scope. The benchmark measures raw-session
  retrieval, which is the shared, deterministic part of both systems.
- No V4 `protected_search`. Only `storage.recall`'s public hybrid structure
  (FTS5 OR-query top-100 + dense top-k, RRF k=60) is mirrored.
- No audio encode/decode: memdio's FLAC codec is orthogonal to ranking.

Metrics: Recall@1/5/10, Hit@1/5/10, MRR@10, nDCG@10 at session granularity.
Latency: index seconds, per-query encode+search, FTS, hybrid; p50/p95.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import sqlite3
import sys
import time
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from memdio.core.rerank import reciprocal_rank_fusion  # noqa: E402

TOP_K_LIST = (1, 5, 10)
DENSE_FETCH = 100
FTS_FETCH = 100


def format_session(session: list[dict], session_date: str | None) -> str:
    """Same formatting as benchmarks/longmemeval/ingest.py:format_session."""
    lines = []
    if session_date:
        lines.append(f"[Date: {session_date}]")
    for turn in session:
        lines.append(f"{turn.get('role', 'unknown')}: {turn.get('content', '')}")
    return "\n".join(lines)


def select_questions(dataset: list[dict], per_type: int, seed: int) -> list[dict]:
    """Deterministically take `per_type` questions from each question_type."""
    by_type: dict[str, list[dict]] = {}
    for q in dataset:
        by_type.setdefault(q.get("question_type", "unknown"), []).append(q)
    rng = random.Random(seed)
    picked = []
    for qtype in sorted(by_type):
        rows = sorted(by_type[qtype], key=lambda q: q["question_id"])
        rng.shuffle(rows)
        picked.extend(rows[:per_type])
    picked.sort(key=lambda q: q["question_id"])
    return picked


def l2_normalize(matrix: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    return matrix / np.maximum(norms, 1e-12)


class AttoEmbedder:
    """Mean- or max-pooled Atto embeddings via Transformers custom code."""

    def __init__(self, model_id: str, threads: int):
        import torch
        from transformers import AutoModel, AutoTokenizer

        self.torch = torch
        torch.set_num_threads(threads)
        self.model_id = model_id
        self.tokenizer = AutoTokenizer.from_pretrained(model_id)
        self.model = AutoModel.from_pretrained(model_id, trust_remote_code=True)
        self.model.eval()
        self.dim = int(self.model.config.embedding_size)
        # Per the Atto article: 14M/25M 384d variants use mean pooling; most
        # other dense variants use dimension-wise max pooling.
        self.pooling = "mean" if ("14m-384d" in model_id or "25m-384d" in model_id) else "max"
        self.params = sum(p.numel() for p in self.model.parameters())

    def encode(self, texts: list[str], batch_size: int = 16) -> np.ndarray:
        torch = self.torch
        vectors = []
        for start in range(0, len(texts), batch_size):
            batch = texts[start : start + batch_size]
            enc = self.tokenizer(
                batch, padding=True, truncation=True, max_length=512, return_tensors="pt"
            )
            with torch.inference_mode():
                hidden = self.model(**enc).last_hidden_state
                mask = enc["attention_mask"].unsqueeze(-1).to(hidden.dtype)
                if self.pooling == "mean":
                    pooled = (hidden * mask).sum(dim=1) / mask.sum(dim=1).clamp(min=1e-9)
                else:
                    masked = hidden.masked_fill(mask == 0, float("-inf"))
                    pooled = masked.max(dim=1).values
            vectors.append(pooled.float().numpy())
        return l2_normalize(np.vstack(vectors)) if vectors else np.zeros((0, self.dim))


class BgeEmbedder:
    """memdio's current embedder: FastEmbed BAAI/bge-small-en-v1.5 (ONNX)."""

    def __init__(self, threads: int):
        from fastembed import TextEmbedding

        self.model = TextEmbedding("BAAI/bge-small-en-v1.5", threads=threads)
        self.dim = 384
        self.pooling = "cls"
        self.params = 33_000_000  # bge-small-en-v1.5, card value
        self.model_id = "BAAI/bge-small-en-v1.5"

    def encode(self, texts: list[str], batch_size: int = 32) -> np.ndarray:
        gen = self.model.embed(texts, batch_size=batch_size)
        return l2_normalize(np.asarray(list(gen), dtype=np.float32))


def build_fts(docs: list[tuple[str, str]]) -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE VIRTUAL TABLE docs USING fts5(doc_id UNINDEXED, content)")
    conn.executemany("INSERT INTO docs(doc_id, content) VALUES (?, ?)", docs)
    conn.commit()
    return conn


def fts_search(conn: sqlite3.Connection, query: str, limit: int = FTS_FETCH) -> list[str]:
    words = query.strip().split()
    if not words:
        return []
    match = " OR ".join('"' + w.replace('"', '""') + '"' for w in words)
    rows = conn.execute(
        "SELECT doc_id FROM docs WHERE docs MATCH ? ORDER BY rank LIMIT ?", (match, limit)
    ).fetchall()
    return [row[0] for row in rows]


def dense_search(matrix: np.ndarray, ids: list[str], qvec: np.ndarray, limit: int) -> list[str]:
    scores = matrix @ qvec
    order = np.argsort(-scores)[:limit]
    return [ids[i] for i in order]


def rank_metrics(ranking: list[str], relevant: set[str]) -> dict:
    metrics = {}
    for k in TOP_K_LIST:
        top = ranking[:k]
        metrics[f"hit@{k}"] = int(any(doc in relevant for doc in top))
        metrics[f"recall@{k}"] = len(set(top) & relevant) / len(relevant) if relevant else 0.0
    mrr = 0.0
    for rank, doc in enumerate(ranking[:10], start=1):
        if doc in relevant:
            mrr = 1.0 / rank
            break
    metrics["mrr@10"] = mrr
    dcg = sum(
        1.0 / math.log2(rank + 1)
        for rank, doc in enumerate(ranking[:10], start=1)
        if doc in relevant
    )
    ideal = sum(1.0 / math.log2(rank + 1) for rank in range(1, min(len(relevant), 10) + 1))
    metrics["ndcg@10"] = dcg / ideal if ideal else 0.0
    return metrics


def percentile(values: list[float], p: float) -> float:
    return float(np.percentile(values, p)) if values else 0.0


def summarize_metrics(per_question: list[dict]) -> dict[str, dict]:
    """Macro-average every system from all per-question rows.

    All systems (including ``fts_only``) must be aggregated from the same
    checkpointed rows. This keeps resume-safe runs consistent: rows loaded from
    a previous checkpoint contribute to every system's summary.
    """
    systems = sorted({system for row in per_question for system in row["metrics"]})
    summary = {}
    for system in systems:
        rows = [row["metrics"][system] for row in per_question]
        summary[system] = {
            key: round(float(np.mean([r[key] for r in rows])), 4) for key in rows[0]
        }
        summary[system]["n"] = len(rows)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset",
        type=Path,
        default=REPO_ROOT / "benchmarks/data/longmemeval_s_cleaned.json",
    )
    parser.add_argument("--per-type", type=int, default=12,
                        help="questions per question_type (default 12 -> 72 total)")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--bge-batch-size", type=int, default=32)
    parser.add_argument("--atto-batch-size", type=int, default=8)
    parser.add_argument(
        "--atto-model", action="append", default=[], metavar="LABEL=HF_ID",
        help="repeatable; default: atto25=NeuML/atto-25m-384d and "
             "atto14=NeuML/atto-14m-384d",
    )
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "results")
    parser.add_argument("--limit-questions", type=int, default=0,
                        help="debug: cap the number of selected questions")
    parser.add_argument("--question-ids-file", type=Path, default=None,
                        help="explicit newline-separated question IDs (overrides --per-type)")
    parser.add_argument("--exclude-ids-file", type=Path, default=None,
                        help="newline-separated question IDs to exclude before sampling")
    args = parser.parse_args()

    atto_specs = args.atto_model or [
        "atto25=NeuML/atto-25m-384d",
        "atto14=NeuML/atto-14m-384d",
    ]
    atto_models = []
    for spec in atto_specs:
        if "=" not in spec:
            parser.error(f"--atto-model must be LABEL=HF_ID, got {spec!r}")
        atto_models.append(tuple(spec.split("=", 1)))

    dataset_bytes = args.dataset.read_bytes()
    dataset_sha256 = hashlib.sha256(dataset_bytes).hexdigest()
    dataset = json.loads(dataset_bytes)

    if args.exclude_ids_file:
        excluded = set(args.exclude_ids_file.read_text().split())
        dataset = [q for q in dataset if q["question_id"] not in excluded]

    if args.question_ids_file:
        wanted = [line.strip() for line in args.question_ids_file.read_text().splitlines()
                  if line.strip()]
        lookup = {q["question_id"]: q for q in dataset}
        questions = [lookup[qid] for qid in wanted if qid in lookup]
        missing = [qid for qid in wanted if qid not in lookup]
        if missing:
            print(f"WARNING: {len(missing)} requested IDs missing/excluded", file=sys.stderr)
    else:
        questions = select_questions(dataset, args.per_type, args.seed)

    if args.limit_questions:
        questions = questions[: args.limit_questions]
    args.out_dir.mkdir(parents=True, exist_ok=True)

    print(f"questions: {len(questions)}; per-type={args.per_type}; seed={args.seed}")
    started = time.perf_counter()
    bge = BgeEmbedder(args.threads)
    atto = {label: AttoEmbedder(hf_id, args.threads) for label, hf_id in atto_models}
    load_s = time.perf_counter() - started

    model_meta = {
        "bge": {
            "hf_id": bge.model_id, "dim": bge.dim, "pooling": bge.pooling,
            "params": bge.params,
        }
    }
    for label, embedder in atto.items():
        model_meta[label] = {
            "hf_id": embedder.model_id, "dim": embedder.dim,
            "pooling": embedder.pooling, "params": embedder.params,
        }

    per_question = []
    latencies = {name: {"dense_query_ms": [], "hybrid_ms": [], "index_s": []}
                 for name in ["bge"] + list(atto)}
    fts_times: list[float] = []

    # Per-question checkpoint: long CPU runs can be interrupted by host load.
    checkpoint_path = args.out_dir / "atto_benchmark_checkpoint.json"
    done_ids: set[str] = set()
    if checkpoint_path.exists():
        checkpoint = json.loads(checkpoint_path.read_text())
        per_question = checkpoint.get("per_question", [])
        latencies = checkpoint.get("latencies", latencies)
        fts_times = checkpoint.get("fts_times", [])
        done_ids = {row["question_id"] for row in per_question}
        print(f"resuming: {len(done_ids)} questions already complete")

    def save_checkpoint() -> None:
        checkpoint_path.write_text(json.dumps({
            "per_question": per_question,
            "latencies": latencies,
            "fts_times": fts_times,
        }))
    embedding_bytes = {name: 0 for name in ["bge"] + list(atto)}

    for idx, q in enumerate(questions, start=1):
        qid = q["question_id"]
        if qid in done_ids:
            continue
        sessions = q.get("haystack_sessions", [])
        dates = q.get("haystack_dates", [])
        ids = q.get("haystack_session_ids", [])
        if not (len(sessions) == len(ids) == len(dates)):
            print(f"skip {qid}: inconsistent haystack lengths", file=sys.stderr)
            continue
        docs = [format_session(s, dates[i] if i < len(dates) else None)
                for i, s in enumerate(sessions)]
        relevant = set(q.get("answer_session_ids", [])) & set(ids)
        if not relevant:
            print(f"skip {qid}: no answer session in haystack", file=sys.stderr)
            continue

        fts = build_fts(list(zip(ids, docs)))
        index_times = {}

        embeddings = {}
        for name, embedder in [("bge", bge)] + list(atto.items()):
            batch_size = args.bge_batch_size if name == "bge" else args.atto_batch_size
            t0 = time.perf_counter()
            emb = embedder.encode(docs, batch_size=batch_size)
            index_times[name] = time.perf_counter() - t0
            embeddings[name] = emb
            embedding_bytes[name] += emb.nbytes
            latencies[name]["index_s"].append(index_times[name])

        row = {"question_id": qid, "question_type": q.get("question_type"),
               "n_docs": len(docs), "n_relevant": len(relevant), "metrics": {}}

        # FTS-only baseline (this is memdio's keyword leg).
        t0 = time.perf_counter()
        fts_rank = fts_search(fts, q["question"])
        fts_ms = (time.perf_counter() - t0) * 1000
        fts_times.append(fts_ms)
        fts_metrics = rank_metrics(fts_rank, relevant)
        row["metrics"]["fts_only"] = fts_metrics
        row["fts_query_ms"] = fts_ms

        for name, emb in embeddings.items():
            embedder = bge if name == "bge" else atto[name]
            t0 = time.perf_counter()
            qvec = embedder.encode([q["question"]], batch_size=1)[0]
            dense_rank = dense_search(emb, ids, qvec, DENSE_FETCH)
            dense_ms = (time.perf_counter() - t0) * 1000
            latencies[name]["dense_query_ms"].append(dense_ms)
            row["metrics"][f"{name}_dense"] = rank_metrics(dense_rank, relevant)

            t0 = time.perf_counter()
            fused = reciprocal_rank_fusion([fts_rank, dense_rank])
            fused_ids = [doc_id for doc_id, _ in fused]
            hybrid_ms = (time.perf_counter() - t0) * 1000
            latencies[name]["hybrid_ms"].append(dense_ms + fts_ms + hybrid_ms)
            row["metrics"][f"{name}_hybrid"] = rank_metrics(fused_ids, relevant)

        fts.close()
        per_question.append(row)
        save_checkpoint()
        if idx % 10 == 0 or idx == len(questions):
            print(f"  {idx}/{len(questions)} questions")

    # Aggregate every system from the per-question rows, including fts_only.
    # Do not keep a second, non-checkpointed list for one system: a resumed run
    # would then aggregate only the newly processed questions for that system.
    summary = summarize_metrics(per_question)

    latency = {}
    for name, values in latencies.items():
        latency[name] = {
            "index_median_s": round(float(np.median(values["index_s"])), 4),
            "index_p95_s": round(percentile(values["index_s"], 95), 4),
            "dense_query_median_ms": round(float(np.median(values["dense_query_ms"])), 3),
            "dense_query_p95_ms": round(percentile(values["dense_query_ms"], 95), 3),
            "fts_median_ms": round(float(np.median(fts_times)), 3),
            "fts_p95_ms": round(percentile(fts_times, 95), 3),
            "hybrid_median_ms": round(float(np.median(values["hybrid_ms"])), 3),
            "hybrid_p95_ms": round(percentile(values["hybrid_ms"], 95), 3),
        }

    report = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "dataset": str(args.dataset),
        "dataset_sha256": dataset_sha256,
        "dataset_questions_total": len(dataset),
        "question_ids": [row["question_id"] for row in per_question],
        "selected_questions": len(per_question),
        "selection": {"per_type": args.per_type, "seed": args.seed,
                      "stratified_by": "question_type"},
        "method": {
            "retrieval_unit": "session (formatted exactly like memdio ingest)",
            "dense_fetch": DENSE_FETCH,
            "fts_fetch": FTS_FETCH,
            "rrf_k": 60,
            "max_tokens": 512,
            "bge_query_prefix": "none (matches memdio storage._embed)",
            "excluded": "LLM fact extraction, answer generation, V4 protected_search, audio codec",
        },
        "models": model_meta,
        "model_load_s": round(load_s, 3),
        "threads": args.threads,
        "batch_sizes": {"bge": args.bge_batch_size, "atto": args.atto_batch_size},
        "embedding_bytes_max": embedding_bytes,
        "summary": summary,
        "latency": latency,
        "per_question": per_question,
    }
    out_json = args.out_dir / "atto_benchmark_results.json"
    out_json.write_text(json.dumps(report, indent=2) + "\n")

    lines = ["# Atto vs memdio retrieval — results", "",
             f"Generated: {report['generated_at_utc']}  |  questions: {len(per_question)}  |  "
             f"threads: {args.threads}", "",
             "Dataset: LongMemEval-S; stratified sample; session-level relevance.", "",
             "## Summary", "", "| system | hit@1 | hit@5 | hit@10 | recall@10 | MRR@10 | nDCG@10 |", "|---|---|---|---|---|---|---|"]
    for system in sorted(summary):
        s = summary[system]
        lines.append(
            f"| {system} | {s['hit@1']:.3f} | {s['hit@5']:.3f} | {s['hit@10']:.3f} | "
            f"{s['recall@10']:.3f} | {s['mrr@10']:.3f} | {s['ndcg@10']:.3f} |"
        )
    lines += ["", "## Latency", "",
              "| system | index median (s/q) | dense query p50/p95 ms | hybrid p50/p95 ms |",
              "|---|---|---|---|"]
    for name in ["bge"] + [label for label, _ in atto_models]:
        lat = latency[name]
        lines.append(
            f"| {name} | {lat['index_median_s']:.2f} | "
            f"{lat['dense_query_median_ms']:.1f} / {lat['dense_query_p95_ms']:.1f} | "
            f"{lat['hybrid_median_ms']:.1f} / {lat['hybrid_p95_ms']:.1f} |"
        )
    lines += ["", "## Models", "", "| label | HF id | params | dim | pooling |", "|---|---|---|---|---|"]
    for label, meta in model_meta.items():
        lines.append(f"| {label} | {meta['hf_id']} | {meta['params']:,} | {meta['dim']} | {meta['pooling']} |")
    (args.out_dir / "atto_benchmark_results.md").write_text("\n".join(lines) + "\n")
    print(f"wrote {out_json} and atto_benchmark_results.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
