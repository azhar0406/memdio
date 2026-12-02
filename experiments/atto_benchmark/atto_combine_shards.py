#!/usr/bin/env python3
"""Combine the local and recovered remote Atto shards into one 144-q report.

Read-only over the two source result files. Recomputes every summary from the
concatenated per-question rows (never copies a shard's ``summary`` block, which
may reflect a pre-fix resume/FTS aggregation bug). Writes a new derived file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np

from atto_benchmark import summarize_metrics

HERE = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paired_bootstrap_diff(
    a: list[float], b: list[float], iterations: int = 10000, seed: int = 0
) -> dict:
    """Paired bootstrap CI for the mean difference of matched observations.

    ``a[i]`` and ``b[i]`` must be the same question. Each resample draws one
    index vector and applies it to both systems, preserving the pairing.
    """
    av, bv = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if av.shape != bv.shape:
        raise ValueError(f"paired samples must have equal length, got {av.shape} and {bv.shape}")
    rng = np.random.default_rng(seed)
    indices = rng.integers(0, len(av), size=(iterations, len(av)))
    diffs = av[indices].mean(axis=1) - bv[indices].mean(axis=1)
    return {
        "mean_diff": round(float((av - bv).mean()), 4),
        "ci95_low": round(float(np.percentile(diffs, 2.5)), 4),
        "ci95_high": round(float(np.percentile(diffs, 97.5)), 4),
        "iterations": iterations,
        "n": len(av),
        "method": "paired bootstrap over matched question IDs",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path,
                        default=HERE / "results/atto_benchmark_results.json")
    parser.add_argument("--remote", type=Path,
                        default=HERE / "results_remote_recovered/atto_benchmark_results.json")
    parser.add_argument("--out-dir", type=Path, default=HERE / "results_combined")
    args = parser.parse_args()

    local = json.loads(args.local.read_text())
    remote = json.loads(args.remote.read_text())
    local_rows = local["per_question"]
    remote_rows = remote["per_question"]

    local_ids = [r["question_id"] for r in local_rows]
    remote_ids = [r["question_id"] for r in remote_rows]
    overlap = sorted(set(local_ids) & set(remote_ids))
    if overlap:
        raise SystemExit(f"shards overlap on {len(overlap)} IDs: {overlap[:5]}")
    if len(set(local_ids)) != len(local_ids) or len(set(remote_ids)) != len(remote_ids):
        raise SystemExit("duplicate question IDs inside a shard")

    dataset_sha = remote.get("dataset_sha256")
    rows = local_rows + remote_rows
    summary = summarize_metrics(rows)

    # Per-type breakdown, recomputed from all rows.
    by_type: dict[str, list[dict]] = {}
    for row in rows:
        by_type.setdefault(row["question_type"], []).append(row)
    per_type = {}
    systems = sorted({s for row in rows for s in row["metrics"]})
    for qtype, members in sorted(by_type.items()):
        per_type[qtype] = {
            "n": len(members),
            **{
                system: {
                    key: round(float(np.mean([m["metrics"][system][key] for m in members])), 4)
                    for key in members[0]["metrics"][system]
                }
                for system in systems
            },
        }

    bootstrap = {}
    for other in ("atto25_hybrid", "atto14_hybrid", "fts_only"):
        if other in summary:
            bootstrap[f"bge_hybrid_minus_{other}"] = paired_bootstrap_diff(
                [r["metrics"]["bge_hybrid"]["ndcg@10"] for r in rows],
                [r["metrics"][other]["ndcg@10"] for r in rows],
            )

    # Each shard's summary recomputed from its own rows, explicitly correcting
    # the stale fts_only blocks in the raw files.
    shard_summaries = {
        "local": summarize_metrics(local_rows),
        "remote": summarize_metrics(remote_rows),
    }

    report = {
        "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "dataset": remote.get("dataset"),
        "dataset_sha256": dataset_sha,
        "selection": remote.get("selection"),
        "sources": {
            "local": {"path": str(args.local), "sha256": sha256(args.local),
                      "questions": len(local_rows), "ids": local_ids},
            "remote": {"path": str(args.remote), "sha256": sha256(args.remote),
                       "questions": len(remote_rows), "ids": remote_ids},
        },
        "combined_questions": len(rows),
        "overlap": 0,
        "summary": summary,
        "per_type": per_type,
        "paired_bootstrap_ndcg10": bootstrap,
        "shard_summaries_recomputed": shard_summaries,
        "latency_by_shard": {"local": local.get("latency"), "remote": remote.get("latency")},
        "models": remote.get("models") or local.get("models"),
        "method": local.get("method"),
        "per_question": rows,
    }
    args.out_dir.mkdir(parents=True, exist_ok=True)
    out_json = args.out_dir / "atto_benchmark_combined.json"
    out_json.write_text(json.dumps(report, indent=2) + "\n")

    lines = [
        "# Atto vs memdio — combined 144-question results",
        "",
        f"Generated: {report['generated_at_utc']}  |  combined questions: {len(rows)}",
        f"Dataset SHA-256: `{dataset_sha}`", "",
        "Sources (raw files preserved; summaries recomputed from their `per_question` rows):", "",
        f"- local: `{args.local}` — {len(local_rows)} q, sha256 `{sha256(args.local)}`",
        f"- remote: `{args.remote}` — {len(remote_rows)} q, sha256 `{sha256(args.remote)}`",
        f"- overlap: {len(overlap)}", "",
        "## Combined quality", "",
        "| system | n | hit@1 | hit@5 | hit@10 | recall@10 | MRR@10 | nDCG@10 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for system in sorted(summary):
        s = summary[system]
        lines.append(
            f"| {system} | {s['n']} | {s['hit@1']:.3f} | {s['hit@5']:.3f} | {s['hit@10']:.3f} | "
            f"{s['recall@10']:.3f} | {s['mrr@10']:.3f} | {s['ndcg@10']:.3f} |"
        )
    lines += ["", "## Paired bootstrap (nDCG@10)", ""]
    for name, b in bootstrap.items():
        lines.append(
            f"- `{name}`: {b['mean_diff']:+.4f} "
            f"[95% CI {b['ci95_low']:+.4f}, {b['ci95_high']:+.4f}], n={b['n']}"
        )
    lines += ["", "## Per question type (nDCG@10)", "",
              "| type | n | bge_hybrid | atto25_hybrid | atto14_hybrid | fts_only |",
              "|---|---|---|---|---|---|"]
    for qtype, stats in per_type.items():
        lines.append(
            f"| {qtype} | {stats['n']} | {stats['bge_hybrid']['ndcg@10']:.3f} | "
            f"{stats['atto25_hybrid']['ndcg@10']:.3f} | {stats['atto14_hybrid']['ndcg@10']:.3f} | "
            f"{stats['fts_only']['ndcg@10']:.3f} |"
        )
    lines += ["", "## FTS summary correction", "",
              "The raw shard files' `summary.fts_only` was computed from a non-checkpointed list,",
              "so it covered only newly processed questions after a resume (local n=60, remote n=70).",
              "Recomputed from all rows:", ""]
    for shard, s in shard_summaries.items():
        lines.append(
            f"- {shard}: n={s['fts_only']['n']}, nDCG@10={s['fts_only']['ndcg@10']:.4f}, "
            f"MRR@10={s['fts_only']['mrr@10']:.4f}, recall@10={s['fts_only']['recall@10']:.4f}"
        )
    lines += ["", "## Sample question IDs", ""]
    for shard, ids in (("local", local_ids), ("remote", remote_ids)):
        lines.append(f"- {shard} first 5: {', '.join(ids[:5])}; last 2: {', '.join(ids[-2:])}")
    lines += ["", "## Limitations", "",
              "- 144/500 LongMemEval-S questions; stratified, not exhaustive.",
              "- Session-level retrieval only; no LLM fact extraction/answer generation.",
              "- Latency is per shard/host and is not pooled; quality metrics are pooled.",
              "- Atto CPU latency from torch custom ops; not an optimised runtime.",
              ""]
    out_md = args.out_dir / "atto_benchmark_combined.md"
    out_md.write_text("\n".join(lines) + "\n")
    print(f"wrote {out_json} and {out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
