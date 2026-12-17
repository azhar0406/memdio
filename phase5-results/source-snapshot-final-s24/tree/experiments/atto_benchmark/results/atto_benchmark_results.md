# Atto vs memdio retrieval — results

Generated: 2026-12-02T15:51:13Z  |  questions: 72  |  threads: 4

Dataset: LongMemEval-S; stratified sample; session-level relevance.

## Summary

| system | hit@1 | hit@5 | hit@10 | recall@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|---|
| atto14_dense | 0.236 | 0.542 | 0.611 | 0.510 | 0.354 | 0.366 |
| atto14_hybrid | 0.528 | 0.806 | 0.903 | 0.841 | 0.637 | 0.659 |
| atto25_dense | 0.139 | 0.403 | 0.569 | 0.465 | 0.254 | 0.288 |
| atto25_hybrid | 0.500 | 0.792 | 0.903 | 0.832 | 0.627 | 0.645 |
| bge_dense | 0.764 | 0.958 | 0.972 | 0.965 | 0.848 | 0.868 |
| bge_hybrid | 0.889 | 0.972 | 1.000 | 0.990 | 0.932 | 0.940 |
| fts_only | 0.883 | 0.983 | 1.000 | 0.985 | 0.932 | 0.938 |

## Latency

| system | index median (s/q) | dense query p50/p95 ms | hybrid p50/p95 ms |
|---|---|---|---|
| bge | 4.82 | 6.2 / 49.0 | 6.9 / 56.6 |
| atto25 | 19.66 | 653.8 / 961.7 | 654.3 / 962.3 |
| atto14 | 9.53 | 322.0 / 476.4 | 322.6 / 476.9 |

## Models

| label | HF id | params | dim | pooling |
|---|---|---|---|---|
| bge | BAAI/bge-small-en-v1.5 | 33,000,000 | 384 | cls |
| atto25 | NeuML/atto-25m-384d | 25,443,840 | 384 | mean |
| atto14 | NeuML/atto-14m-384d | 14,774,016 | 384 | mean |

## Per-question-type nDCG@10

| question_type | n | bge_hybrid | atto25_hybrid | atto14_hybrid | fts_only |
|---|---|---|---|---|---|
| knowledge-update | 12 | 0.968 | 0.655 | 0.720 | 0.980 |
| multi-session | 12 | 0.953 | 0.728 | 0.840 | 0.923 |
| single-session-assistant | 12 | 1.000 | 0.807 | 0.824 | 1.000 |
| single-session-preference | 12 | 0.866 | 0.297 | 0.358 | 0.809 |
| single-session-user | 12 | 0.946 | 0.738 | 0.617 | 0.969 |
| temporal-reasoning | 12 | 0.907 | 0.643 | 0.592 | 0.902 |

## Paired bootstrap (10,000 resamples, nDCG@10)

- bge_hybrid - atto25_hybrid: +0.295 nDCG@10, 95% CI [+0.211, +0.381]
- bge_hybrid - atto14_hybrid: +0.281 nDCG@10, 95% CI [+0.196, +0.368]
