"""Unit tests for the isolated Atto benchmark helpers (no models required)."""

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

PROBE_PATH = (
    Path(__file__).resolve().parents[1]
    / "experiments"
    / "atto_benchmark"
    / "atto_benchmark.py"
)
_spec = importlib.util.spec_from_file_location("atto_benchmark", PROBE_PATH)
probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(probe)

# The combine script imports summarize_metrics from atto_benchmark.
sys.path.insert(0, str(PROBE_PATH.parent))
sys.modules.setdefault("atto_benchmark", probe)
COMBINE_PATH = PROBE_PATH.parent / "atto_combine_shards.py"
_cspec = importlib.util.spec_from_file_location("atto_combine_shards", COMBINE_PATH)
combine = importlib.util.module_from_spec(_cspec)
_cspec.loader.exec_module(combine)


def test_rank_metrics_single_relevant():
    metrics = probe.rank_metrics(["a", "b", "c"], {"b"})
    assert metrics["hit@1"] == 0
    assert metrics["hit@5"] == 1
    assert metrics["recall@5"] == 1.0
    assert metrics["mrr@10"] == 0.5
    assert 0 < metrics["ndcg@10"] < 1


def test_rank_metrics_multi_relevant_recall():
    metrics = probe.rank_metrics(["a", "x", "b"], {"a", "b"})
    assert metrics["recall@1"] == 0.5
    assert metrics["recall@5"] == 1.0
    assert metrics["hit@1"] == 1


def test_rank_metrics_empty_relevance_is_safe():
    metrics = probe.rank_metrics(["a"], set())
    assert metrics["recall@10"] == 0.0
    assert metrics["mrr@10"] == 0.0


def test_select_questions_is_balanced_and_deterministic():
    dataset = [
        {"question_id": f"a{i}", "question_type": "single-session-user"}
        for i in range(5)
    ] + [
        {"question_id": f"b{i}", "question_type": "multi-session"}
        for i in range(4)
    ]
    first = probe.select_questions(dataset, per_type=2, seed=42)
    second = probe.select_questions(dataset, per_type=2, seed=42)
    assert [q["question_id"] for q in first] == [q["question_id"] for q in second]
    assert len(first) == 4
    assert sum(q["question_type"] == "single-session-user" for q in first) == 2


def test_format_session_matches_memdio_layout():
    text = probe.format_session(
        [{"role": "user", "content": "hi"}, {"role": "assistant", "content": "hello"}],
        "2023/05/30",
    )
    assert text == "[Date: 2023/05/30]\nuser: hi\nassistant: hello"


def test_summarize_metrics_uses_all_resumed_rows_for_every_system():
    """Regression: fts_only must aggregate checkpoint-loaded rows too.

    The old implementation kept a separate, non-checkpointed list for fts_only,
    so a resumed run silently aggregated only newly processed questions. Every
    system must now come from the same per-question rows.
    """

    def row(qid, fts_ndcg, bge_ndcg):
        return {
            "question_id": qid,
            "metrics": {
                "fts_only": {"ndcg@10": fts_ndcg, "hit@1": 1.0},
                "bge_hybrid": {"ndcg@10": bge_ndcg, "hit@1": 1.0},
            },
        }

    # First two rows are "loaded from a checkpoint", the third is new.
    rows = [row("a", 0.2, 0.6), row("b", 0.4, 0.8), row("c", 0.6, 1.0)]
    summary = probe.summarize_metrics(rows)
    assert summary["fts_only"]["n"] == 3
    assert summary["bge_hybrid"]["n"] == 3
    assert summary["fts_only"]["ndcg@10"] == round((0.2 + 0.4 + 0.6) / 3, 4)
    assert summary["bge_hybrid"]["ndcg@10"] == round((0.6 + 0.8 + 1.0) / 3, 4)


def test_paired_bootstrap_resamples_matched_questions():
    """Paired bootstrap must draw one index vector for both systems."""
    a = np.linspace(0.1, 0.9, 40)
    b = a + 0.05
    result = combine.paired_bootstrap_diff(a, b, iterations=2000, seed=1)
    assert result["mean_diff"] == pytest.approx(-0.05, abs=1e-9)
    assert result["ci95_low"] == pytest.approx(-0.05, abs=1e-9)
    assert result["ci95_high"] == pytest.approx(-0.05, abs=1e-9)
    assert result["method"] == "paired bootstrap over matched question IDs"


def test_paired_bootstrap_ci_is_tighter_than_unpaired_for_correlated_data():
    rng = np.random.default_rng(3)
    a = rng.normal(0.5, 0.2, 60)
    b = a + rng.normal(0, 0.02, 60)  # strongly paired
    paired = combine.paired_bootstrap_diff(a, b, iterations=4000, seed=2)
    # Reference independent resampling, for contrast only.
    idx_a = rng.integers(0, len(a), size=(4000, len(a)))
    idx_b = rng.integers(0, len(b), size=(4000, len(b)))
    unpaired_diffs = a[idx_a].mean(axis=1) - b[idx_b].mean(axis=1)
    unpaired_width = np.percentile(unpaired_diffs, 97.5) - np.percentile(unpaired_diffs, 2.5)
    paired_width = paired["ci95_high"] - paired["ci95_low"]
    assert paired_width < unpaired_width


def test_paired_bootstrap_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        combine.paired_bootstrap_diff([0.1, 0.2], [0.1])


def test_fts_search_prefers_exact_term():
    conn = probe.build_fts(
        [("s1", "the cat sat on the mat"), ("s2", "a dog barked loudly")]
    )
    try:
        assert probe.fts_search(conn, "cat") == ["s1"]
        assert probe.fts_search(conn, "dog") == ["s2"]
        assert probe.fts_search(conn, "zebra") == []
    finally:
        conn.close()
