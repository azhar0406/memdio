# Atto vs memdio retrieval — isolated benchmark

Status: experiment only; no production code is imported or changed.
**Result: Atto did not beat memdio's bge-small + FTS/RRF retrieval.** On the
combined 144 disjoint stratified LongMemEval-S questions, bge_hybrid nDCG@10 =
0.923 vs 0.614 (atto-25m) and 0.618 (atto-14m); Atto query latency was 52–105×
higher. bge_hybrid and FTS-only are statistically indistinguishable (Δ = -0.001,
paired-bootstrap 95% CI [-0.027, +0.024]), so the hybrid's gain comes from the
keyword leg. See
`results_combined/atto_benchmark_combined.md` and the task dev-result.

> **Resume/FTS aggregation fix:** older raw shard JSONs contain
> `summary.fts_only` with n=60 (local) / n=70 (remote) because a non-checkpointed
> list was aggregated after resuming. The script now derives every system's
> summary from all `per_question` rows; combined results recompute FTS from all
> 144 rows. Raw files are preserved unchanged.

## Question

Atto (`NeuML/atto-*`) is a family of compact embedding models. Does replacing
memdio's current embedder (`BAAI/bge-small-en-v1.5`, 384d) with a comparable
384d Atto model improve retrieval on memdio's own benchmark data, at acceptable
cost? The user explicitly asked for measured evidence before any integration.

## What is compared

Same questions, same per-question haystack sessions, same retrieval unit.

| system | dense encoder | hybrid |
| --- | --- | --- |
| `bge_dense` / `bge_hybrid` | `BAAI/bge-small-en-v1.5` (33M, 384d, FastEmbed ONNX) — **current memdio** | FTS5 OR-query top-100 + dense top-100, RRF k=60 |
| `atto25_dense` / `atto25_hybrid` | `NeuML/atto-25m-384d` (25.4M, 384d, mean pooling) | same FTS5/RRF |
| `atto14_dense` / `atto14_hybrid` | `NeuML/atto-14m-384d` (14.8M, 384d, mean pooling) | same FTS5/RRF |
| `fts_only` | — | SQLite FTS5 BM25 (memdio keyword leg) |

The hybrid mirrors `StorageManager.recall`'s public structure (FTS5 top-100 +
dense top-k + `reciprocal_rank_fusion(k=60)`), not the opt-in V4
`protected_search`.

## Dataset

`benchmarks/data/longmemeval_s_cleaned.json` (LongMemEval-S, 500 questions).
The harness takes `--per-type 12` questions from each of the six question types
(72 total), stratified, shuffled with seed 42. Each question's
`haystack_sessions` is formatted exactly like
`benchmarks/longmemeval/ingest.py:format_session` and indexed independently,
matching memdio's per-question isolated-DB benchmark design.

Relevance is session-level: `answer_session_ids`. For multi-session answers,
Recall@k is fractional; Hit@k is any relevant session in the top k.

## Metrics

Recall@1/5/10, Hit@1/5/10, MRR@10, nDCG@10 (binary relevance, ideal DCG capped
at 10), all macro-averaged over questions. Latency: per-question index time,
dense query encode+search, FTS query, and hybrid end-to-end; median and p95.

## Exclusions (why this is not the full memdio score)

- **No LLM calls.** memdio's production `recall` routes aggregation/temporal
  questions to LLM-extracted atomic facts and can use an LLM query expander.
  Those stages are paid/LLM-dependent and excluded by task constraint. This
  benchmark measures the deterministic raw-session retrieval shared by both
  systems.
- **No answer generation or judge.** End-to-end QA accuracy is not measured;
  retrieval quality is.
- **No FLAC audio encode/decode.** The codec is orthogonal to ranking.
- **No V4 protected search / preference profile.** Those are opt-in and owned by
  other workers.

## Run

```sh
python3.12 -m venv /tmp/atto-bench-venv
/tmp/atto-bench-venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
/tmp/atto-bench-venv/bin/pip install transformers safetensors numpy fastembed \
  "huggingface-hub>=2.4,<3"

/tmp/atto-bench-venv/bin/python experiments/atto_benchmark/atto_benchmark.py \
  --per-type 12 --threads 4 \
  --out-dir experiments/atto_benchmark/results
```

Outputs: `results/atto_benchmark_results.json` (per-question metrics + config)
and `results/atto_benchmark_results.md` (summary tables). Models are downloaded
from the Hugging Face Hub into the user cache, not stored in the repo.

Combine the local and recovered remote shards (recomputes all summaries from
per-question rows; never trusts a shard's `summary` block):

```sh
python experiments/atto_benchmark/atto_combine_shards.py
# -> results_combined/atto_benchmark_combined.{json,md}
```

## Dataset identity and disjoint shards

- Dataset: `benchmarks/data/longmemeval_s_cleaned.json`
- SHA-256: `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`
- Selection seed: `42`, stratified 12 questions per `question_type` (72 total).
- Local shard IDs: `atto_local_question_ids.txt`
- Disjoint remote shard (0 overlap, same seed/strategy): `atto_remote_question_ids.txt`

The remote shard can be run on a second machine without touching the local
results:

```sh
python experiments/atto_benchmark/atto_benchmark.py \
  --dataset benchmarks/data/longmemeval_s_cleaned.json \
  --question-ids-file experiments/atto_benchmark/atto_remote_question_ids.txt \
  --threads 4 \
  --out-dir experiments/atto_benchmark/results_remote
```

Alternatively, pass `--exclude-ids-file atto_local_question_ids.txt --per-type 12`
to sample a deterministic disjoint shard from the remaining 428 questions.

## Hardware / setup

Apple M1 Pro, 10 cores, 16 GB RAM, macOS 27.2.1, arm64; CPU only (no MPS);
torch 2.15.0, transformers 5.25.0, fastembed 0.9.1, numpy 2.5.5; 4 torch/ONNX
threads. Both Atto models require `trust_remote_code=True` (custom `atto`
architecture); weights and code are Apache-2.0. bge-small-en-v1.5 is MIT.

## Limitations

- 72-question stratified subset, not all 500; per-type coverage is balanced but
  the absolute scores are not directly comparable to published LongMemEval
  end-to-end numbers.
- Session documents are truncated by each encoder at 512 tokens, so long
  sessions lose tail content for every system equally. Neither system chunks.
- Atto's tiny models are slow on CPU in this setup (custom ops; single-query
  latency is high). Latency numbers are torch-CPU specific.
- Atto query encoding is measured one query at a time, matching interactive
  use; batching queries would change latency, not ranking.
- The FTS leg uses the same naive OR-of-words query as memdio, including its
  known weaknesses on natural-language questions.
- Ranking metrics treat every answer session equally; no answer-level scoring.
