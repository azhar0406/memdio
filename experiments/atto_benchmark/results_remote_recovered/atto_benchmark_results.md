# Atto vs memdio retrieval — results

Generated: 2026-12-02T16:22:19Z  |  questions: 72  |  threads: 4

Dataset: LongMemEval-S; stratified sample; session-level relevance.

## Summary

| system | hit@1 | hit@5 | hit@10 | recall@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|---|
| atto14_dense | 0.181 | 0.431 | 0.528 | 0.483 | 0.286 | 0.324 |
| atto14_hybrid | 0.458 | 0.681 | 0.819 | 0.747 | 0.547 | 0.577 |
| atto25_dense | 0.167 | 0.431 | 0.486 | 0.440 | 0.277 | 0.304 |
| atto25_hybrid | 0.431 | 0.653 | 0.847 | 0.800 | 0.537 | 0.584 |
| bge_dense | 0.806 | 0.903 | 0.958 | 0.947 | 0.853 | 0.866 |
| bge_hybrid | 0.861 | 0.958 | 0.972 | 0.958 | 0.903 | 0.906 |
| fts_only | 0.900 | 0.943 | 1.000 | 0.975 | 0.925 | 0.922 |

## Latency

| system | index median (s/q) | dense query p50/p95 ms | hybrid p50/p95 ms |
|---|---|---|---|
| bge | 2.09 | 2.9 / 5.3 | 3.3 / 6.2 |
| atto25 | 8.52 | 267.6 / 277.6 | 268.0 / 278.1 |
| atto14 | 4.17 | 133.1 / 135.9 | 133.4 / 136.8 |

## Models

| label | HF id | params | dim | pooling |
|---|---|---|---|---|
| bge | BAAI/bge-small-en-v1.5 | 33,000,000 | 384 | cls |
| atto25 | NeuML/atto-25m-384d | 25,443,840 | 384 | mean |
| atto14 | NeuML/atto-14m-384d | 14,774,016 | 384 | mean |
