# Atto vs memdio — combined 144-question results

Generated: 2026-12-02T16:45:47Z  |  combined questions: 144
Dataset SHA-256: `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442`

Sources (raw files preserved; summaries recomputed from their `per_question` rows):

- local: `/Users/azhar/Documents/E-Drive/Projects/memdio/experiments/atto_benchmark/results/atto_benchmark_results.json` — 72 q, sha256 `22d8e3880e587b72d44c9aeac0ed4df4a86a51487458edfe3ede0cd9550e3e24`
- remote: `/Users/azhar/Documents/E-Drive/Projects/memdio/experiments/atto_benchmark/results_remote_recovered/atto_benchmark_results.json` — 72 q, sha256 `4e1e85b401f5cb6c9c426d8043e65276b23dacb504ae2930b6e9da7057d484dc`
- overlap: 0

## Combined quality

| system | n | hit@1 | hit@5 | hit@10 | recall@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|---|---|
| atto14_dense | 144 | 0.208 | 0.486 | 0.569 | 0.496 | 0.320 | 0.345 |
| atto14_hybrid | 144 | 0.493 | 0.743 | 0.861 | 0.794 | 0.592 | 0.618 |
| atto25_dense | 144 | 0.153 | 0.417 | 0.528 | 0.453 | 0.266 | 0.296 |
| atto25_hybrid | 144 | 0.465 | 0.722 | 0.875 | 0.816 | 0.582 | 0.614 |
| bge_dense | 144 | 0.785 | 0.931 | 0.965 | 0.956 | 0.850 | 0.867 |
| bge_hybrid | 144 | 0.875 | 0.965 | 0.986 | 0.974 | 0.918 | 0.923 |
| fts_only | 144 | 0.882 | 0.965 | 1.000 | 0.982 | 0.920 | 0.924 |

## Paired bootstrap (nDCG@10)

- `bge_hybrid_minus_atto25_hybrid`: +0.3086 [95% CI +0.2588, +0.3598], n=144
- `bge_hybrid_minus_atto14_hybrid`: +0.3053 [95% CI +0.2521, +0.3596], n=144
- `bge_hybrid_minus_fts_only`: -0.0010 [95% CI -0.0270, +0.0238], n=144

## Per question type (nDCG@10)

| type | n | bge_hybrid | atto25_hybrid | atto14_hybrid | fts_only |
|---|---|---|---|---|---|
| knowledge-update | 24 | 0.968 | 0.687 | 0.711 | 0.974 |
| multi-session | 24 | 0.963 | 0.696 | 0.766 | 0.912 |
| single-session-assistant | 24 | 1.000 | 0.748 | 0.795 | 1.000 |
| single-session-preference | 24 | 0.802 | 0.298 | 0.284 | 0.784 |
| single-session-user | 24 | 0.937 | 0.641 | 0.577 | 0.959 |
| temporal-reasoning | 24 | 0.867 | 0.616 | 0.573 | 0.914 |

## FTS summary correction

The raw shard files' `summary.fts_only` was computed from a non-checkpointed list,
so it covered only newly processed questions after a resume (local n=60, remote n=70).
Recomputed from all rows:

- local: n=72, nDCG@10=0.9306, MRR@10=0.9220, recall@10=0.9875
- remote: n=72, nDCG@10=0.9171, MRR@10=0.9183, recall@10=0.9757

## Sample question IDs

- local first 5: 32260d93, 3fe836c9, 561fabcd, 6456829e, 852ce960; last 2: gpt4_7de946e7, gpt4_d31cdae3
- remote first 5: 0100672e, 06878be2, 0977f2af, 09d032c9, 0a34ad58; last 2: gpt4_93f6379c, gpt4_c27434e8_abs

## Limitations

- 144/500 LongMemEval-S questions; stratified, not exhaustive.
- Session-level retrieval only; no LLM fact extraction/answer generation.
- Latency is per shard/host and is not pooled; quality metrics are pooled.
- Atto CPU latency from torch custom ops; not an optimised runtime.

