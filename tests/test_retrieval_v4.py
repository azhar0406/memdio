import sqlite3

import pytest

from benchmarks.longmemeval.search import hybrid_search
from memdio.core.retrieval_v4 import _boosted, _fts, protected_search
from memdio.core.storage import StorageManager


class FakeStorage:
    def __init__(self):
        self._conn = sqlite3.connect(":memory:")
        self._conn.execute("CREATE TABLE memories (id TEXT, content TEXT, created_at TEXT, tags TEXT, event_date TEXT, document_date TEXT, is_current INTEGER)")
        self._conn.execute("CREATE VIRTUAL TABLE memories_fts USING fts5(id UNINDEXED, content, tags)")
        self.semantic = []
        self.scans = []

    def add(self, doc_id, content, tag, date=None):
        self._conn.execute("INSERT INTO memories VALUES (?, ?, NULL, ?, NULL, ?, 1)", (doc_id, content, tag, date))
        self._conn.execute("INSERT INTO memories_fts VALUES (?, ?, ?)", (doc_id, content, tag))

    def semantic_search(self, query, top_k):
        self.scans.append(top_k)
        return self.semantic[:top_k]

    def get_related_memories(self, ids):
        return [{"id": "extra", "content": "related", "tags": "fact"}]


def test_gate_off_flag_zero_behaves_like_unset(storage, monkeypatch):
    # Regression: MEMDIO_RETRIEVAL_V4=0 must be byte-identical to unset for BOTH
    # entry points (hybrid_search and StorageManager.recall).
    monkeypatch.setenv("MEMDIO_ROUTE", "1")
    monkeypatch.setattr(storage, "semantic_search", lambda *_a, **_k: [])
    rows = [(f"f{i}", "kit purchase", "fact") for i in range(20)]
    rows += [(f"r{i}", "kit raw", "session") for i in range(10)]
    storage._conn.executemany("INSERT INTO memories (id, content, tags) VALUES (?, ?, ?)", rows)
    storage._conn.execute("INSERT INTO memories_fts(memories_fts) VALUES('rebuild')")
    q, k = "how many kit", 20

    # unset baseline
    monkeypatch.delenv("MEMDIO_RETRIEVAL_V4", raising=False)
    base_hybrid = hybrid_search(storage, q, top_k=k)
    base_recall = storage.recall(q, top_k=k)

    # flag explicitly off
    monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", "0")
    assert hybrid_search(storage, q, top_k=k) == base_hybrid
    assert storage.recall(q, top_k=k) == base_recall

    # also hold with MEMDIO_RERANK=0 (champion env)
    monkeypatch.setenv("MEMDIO_RERANK", "0")
    base2_hybrid = hybrid_search(storage, q, top_k=k)
    base2_recall = storage.recall(q, top_k=k)
    monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", "0")
    assert hybrid_search(storage, q, top_k=k) == base2_hybrid
    assert storage.recall(q, top_k=k) == base2_recall


def test_private_fts_finds_facts_beyond_first_100_without_raw_starvation():
    s = FakeStorage()
    for i in range(125):
        s.add(f"f{i}", "kit model", "fact")
    s.add("raw", "kit model", "session")
    assert len(_fts(s, "kit", 240, True)) == 125
    assert [r["id"] for r in _fts(s, "kit", 240, False)] == ["raw"]


def test_real_external_content_fts_and_entry_points(storage, monkeypatch):
    monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", "1")
    monkeypatch.setenv("MEMDIO_ROUTE", "1")
    monkeypatch.setattr(storage, "semantic_search", lambda *_args, **_kwargs: [])
    rows = [(f"f{i}", "kit purchase", "fact") for i in range(125)]
    rows.append(("source", "kit purchase", "session"))
    storage._conn.executemany("INSERT INTO memories (id, content, tags) VALUES (?, ?, ?)", rows)
    storage._conn.execute("INSERT INTO memories_fts(memories_fts) VALUES('rebuild')")
    assert len(_fts(storage, "kit", 240, True)) == 125
    assert [r["id"] for r in _fts(storage, "kit", 240, False)] == ["source"]
    assert len(storage.recall("how many kit", top_k=20)) == 60
    assert len(hybrid_search(storage, "how many kit", top_k=20)) == 60


def test_semantic_tags_resolved_and_detail_quota_survives_relations():
    s = FakeStorage()
    for i in range(16):
        s.add(f"f{i}", "kit fact", "fact")
    for i in range(4):
        s.add(f"r{i}", "kit raw", "session")
    s.semantic = [{"id": f"f{i}", "content": "kit fact"} for i in range(16)]
    s.semantic += [{"id": f"r{i}", "content": "kit raw"} for i in range(4)]
    results = protected_search(s, "kit", 8, fact_only=False, related=True)
    assert sum(r["tags"] == "session" for r in results) == 4
    assert results[-1]["id"] == "extra"
    assert s.scans == [120]


def test_exhaustive_preserves_raw_after_fact_budget():
    s = FakeStorage()
    for i in range(70):
        s.add(f"f{i}", "kit fact", "fact")
    for i in range(30):
        s.add(f"r{i}", "kit raw", "session")
    results = protected_search(s, "kit", 20, fact_only=True, exhaustive=True, max_items=80, max_raw=20)
    assert len(results) == 80
    assert sum(r["tags"] == "fact" for r in results) == 60
    assert sum(r["tags"] == "session" for r in results) == 20


def test_vector_overfetch_excludes_unresolvable_ids_and_finds_raw():
    s = FakeStorage()
    for i in range(130):
        s.add(f"f{i}", "other", "fact")
    s.add("raw", "other", "private-tag")
    s.semantic = ([{"id": f"f{i}", "content": "other"} for i in range(130)]
                  + [{"id": "deleted", "content": "other"}, {"id": "raw", "content": "other"}])
    results = protected_search(s, "unmatched", 2, fact_only=False)
    assert s.scans == [120, 240]
    assert "raw" in {r["id"] for r in results}
    assert "deleted" not in {r["id"] for r in results}


def test_short_vector_page_does_not_hide_later_raw_evidence():
    s = FakeStorage()
    for i in range(200):
        s.add(f"r{i}", "other", "session")

    def sem(_query, top_k):
        s.scans.append(top_k)
        count = 10 if top_k == 120 else 150
        return [{"id": f"r{i}", "content": "other"} for i in range(count)]

    s.semantic_search = sem
    results = protected_search(s, "unmatched", 20, fact_only=True)
    assert s.scans == [120, 240]
    assert len(results) == 20


def test_recency_only_boosts_relevant_explicit_updates():
    scores = [("old", .02), ("new", .019), ("unrelated", .0189)]
    results = {
        "old": {"tags": "fact", "content": "User now has 2 kits", "document_date": "2020/01/01"},
        "new": {"tags": "fact", "content": "User now has 3 kits", "document_date": "2022-01-01"},
        "unrelated": {"tags": "fact", "content": "User now has 4 coins", "document_date": "2024-01-01"},
    }
    assert [doc for doc, _ in _boosted(scores, results, "how many kits")] == ["new", "old", "unrelated"]


def test_both_entry_points_use_experimental_policy(monkeypatch):
    monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", "1")
    monkeypatch.setenv("MEMDIO_ROUTE", "1")
    s = FakeStorage()
    s.add("fact", "user bought kit", "fact")
    s.add("raw", "user bought kit", "session")
    assert StorageManager.recall(s, "how many kit", top_k=4)[0]["id"] == "fact"
    assert hybrid_search(s, "how many kit", top_k=4)[0]["id"] == "fact"


def _seed_control_storage(storage, monkeypatch):
    """One fact + no embeddings; champion-style FTS-only control."""
    monkeypatch.setenv("MEMDIO_ROUTE", "1")
    monkeypatch.setenv("MEMDIO_RERANK", "0")
    monkeypatch.delenv("MEMDIO_EXHAUSTIVE", raising=False)
    monkeypatch.setattr(storage, "semantic_search", lambda *_args, **_kwargs: [])
    storage._conn.execute(
        "INSERT INTO memories (id, content, tags) VALUES ('fact', 'kit purchase', 'fact')"
    )
    storage._conn.execute("INSERT INTO memories_fts(memories_fts) VALUES('rebuild')")


@pytest.mark.parametrize("v4", [None, "1"])
def test_unextracted_corpus_falls_back_to_raw_in_both_entry_points(
    storage, monkeypatch, v4
):
    """No fact rows must not produce empty recall/hybrid results."""
    monkeypatch.setenv("MEMDIO_ROUTE", "1")
    monkeypatch.setenv("MEMDIO_RERANK", "0")
    monkeypatch.delenv("MEMDIO_EXHAUSTIVE", raising=False)
    if v4 is None:
        monkeypatch.delenv("MEMDIO_RETRIEVAL_V4", raising=False)
    else:
        monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", v4)
    monkeypatch.setattr(storage, "semantic_search", lambda *_args, **_kwargs: [])
    storage._conn.execute(
        "INSERT INTO memories (id, content, tags) VALUES ('raw', 'kit purchase', 'session')"
    )
    storage._conn.execute("INSERT INTO memories_fts(memories_fts) VALUES('rebuild')")

    assert [hit["id"] for hit in storage.recall("how many kit", top_k=5)] == ["raw"]
    assert [
        hit["id"] for hit in hybrid_search(storage, "how many kit", top_k=5)
    ] == ["raw"]


@pytest.mark.parametrize("value", [None, "0"])
def test_retrieval_v4_off_uses_control_recall(storage, monkeypatch, value):
    """=0 and unset must both bypass the experimental protected path."""
    import memdio.core.retrieval_v4 as v4

    calls = []
    monkeypatch.setattr(
        v4, "protected_search", lambda *args, **kwargs: calls.append(args) or []
    )
    if value is None:
        monkeypatch.delenv("MEMDIO_RETRIEVAL_V4", raising=False)
    else:
        monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", value)
    _seed_control_storage(storage, monkeypatch)

    hits = storage.recall("how many kit", top_k=5)

    assert calls == []
    assert [hit["id"] for hit in hits] == ["fact"]


@pytest.mark.parametrize("value", [None, "0"])
def test_retrieval_v4_off_uses_control_hybrid_search(storage, monkeypatch, value):
    """Benchmark hybrid_search must also treat =0 and unset as the control."""
    import memdio.core.retrieval_v4 as v4

    calls = []
    monkeypatch.setattr(
        v4, "protected_search", lambda *args, **kwargs: calls.append(args) or []
    )
    if value is None:
        monkeypatch.delenv("MEMDIO_RETRIEVAL_V4", raising=False)
    else:
        monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", value)
    _seed_control_storage(storage, monkeypatch)

    hits = hybrid_search(storage, "how many kit", top_k=5)

    assert calls == []
    assert [hit["id"] for hit in hits] == ["fact"]
