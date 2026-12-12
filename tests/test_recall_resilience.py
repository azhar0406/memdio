import pytest
import sqlite3


def _store(storage, content, tags="session"):
    return storage.store(content, tags=tags)


class TestRecallResilience:
    def test_recall_happy_path(self, storage):
        mem_id = _store(storage, "alice remembers the blue umbrella")
        results = storage.recall("blue umbrella", top_k=10)
        contents = [r["content"] for r in results]
        assert "alice remembers the blue umbrella" in contents
        assert any(r["id"] == mem_id for r in results)

    def test_recall_raises_when_both_retrievals_fail(self, storage, monkeypatch):
        _store(storage, "some content")

        def boom_search(query, include_superseded=False):
            raise RuntimeError("fts down")

        def boom_semantic(query, top_k=5, include_superseded=False):
            raise RuntimeError("semantic down")

        monkeypatch.setattr(storage, "search", boom_search)
        monkeypatch.setattr(storage, "semantic_search", boom_semantic)

        with pytest.raises(RuntimeError):
            storage.recall("some content", top_k=10)

    def test_recall_returns_results_when_only_fts_fails(self, storage, monkeypatch):
        mem_id = _store(storage, "alpha beta gamma")

        def boom_search(query, include_superseded=False):
            raise RuntimeError("fts down")

        def semantic_hits(query, top_k=5, include_superseded=False):
            return [{"id": mem_id, "content": "alpha beta gamma", "created_at": "", "tags": ""}]

        monkeypatch.setattr(storage, "search", boom_search)
        monkeypatch.setattr(storage, "semantic_search", semantic_hits)

        results = storage.recall("alpha", top_k=10)
        contents = [r["content"] for r in results]
        assert "alpha beta gamma" in contents

    def test_recall_returns_results_when_only_semantic_fails(self, storage, monkeypatch):
        mem_id = _store(storage, "alpha beta gamma")

        def fts_hits(query, include_superseded=False):
            return [{"id": mem_id, "content": "alpha beta gamma", "created_at": "", "tags": ""}]

        def boom_semantic(query, top_k=5, include_superseded=False):
            raise RuntimeError("semantic down")

        monkeypatch.setattr(storage, "search", fts_hits)
        monkeypatch.setattr(storage, "semantic_search", boom_semantic)

        results = storage.recall("alpha", top_k=10)
        contents = [r["content"] for r in results]
        assert "alpha beta gamma" in contents

    def test_recall_retries_once_on_database_locked(self, storage, monkeypatch):
        _store(storage, "alpha beta gamma")
        attempts = {"n": 0}

        def flaky_search(query, include_superseded=False):
            attempts["n"] += 1
            if attempts["n"] == 1:
                raise sqlite3.OperationalError("database is locked")
            return [
                {"id": "mem-1", "content": "alpha beta gamma", "created_at": "", "tags": ""}
            ]

        def no_semantic(query, top_k=5, include_superseded=False):
            return []

        monkeypatch.setattr(storage, "search", flaky_search)
        monkeypatch.setattr(storage, "semantic_search", no_semantic)

        results = storage.recall("alpha", top_k=10)
        assert attempts["n"] == 2  # original + one retry
        contents = [r["content"] for r in results]
        assert "alpha beta gamma" in contents
