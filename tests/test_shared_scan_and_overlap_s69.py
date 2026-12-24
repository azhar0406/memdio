"""s69 (s67 proposals #4 + #2): single shared relation scan + overlapped model load.

Covers:
  * store() performs exactly ONE vector scan per call (fake scan), for both
    short (<50 chars) and long (>=50 chars) content, with the same top-3+5
    window each of the two original _find_similar scans used;
  * the merged single-scan detector produces exactly the same relations and
    supersede flags as the old two-scan reference implementation (candidate
    tables exercise thresholds, the 3-row caps, content-identical rows and
    short text);
  * _find_similar == _band_matches(_vector_scan) equivalence on a real store;
  * background model load: runs on a worker thread, survives a background
    exception via the synchronous fallback, survives a thread-start failure,
    and a fully unavailable model still stores (old semantics).
"""
import threading
import time

import pytest

from memdio.core import storage as storage_mod
from memdio.core.storage import (
    SIMILARITY_THRESHOLD_CONTRADICTION,
    SIMILARITY_THRESHOLD_EXTENDS,
    StorageManager,
)

LONG_TEXT = "quarterly planning notes moved to next monday morning room 4C"  # >= 50
SHORT_TEXT = "Kickoff moved to Thursday standup room 3B"  # 41 chars


class _FakeFastEmbed:
    """Stands in for fastembed.TextEmbedding; no download, no ONNX session."""

    def __init(self, model_name, *args, **kwargs):
        self.model_name = model_name

    def __init__(self, model_name, *args, **kwargs):
        self.model_name = model_name

    def embed(self, texts):
        import numpy as np

        for text in texts:
            vec = np.zeros(384, dtype=np.float32)
            key = text.strip().lower()
            idx = 0 if key.startswith("alpha") else 1 if key.startswith("beta") else 2
            vec[idx] = 1.0
            yield vec


def _patch_fastembed(monkeypatch, cls=_FakeFastEmbed):
    import fastembed

    monkeypatch.setattr(fastembed, "TextEmbedding", cls)
    monkeypatch.setattr(storage_mod, "_embed_model_is_cached", lambda name: True)


@pytest.fixture
def sm(tmp_path, monkeypatch):
    _patch_fastembed(monkeypatch)
    storage = StorageManager(base_path=str(tmp_path / "memdio"))
    yield storage
    storage.close()


def _seed(sm, ids):
    for i, mid in enumerate(ids):
        sm._conn.execute(
            "INSERT INTO memories (id, content, tags) VALUES (?, ?, ?)",
            (mid, "seeded row %d" % i, "seed"),
        )
    sm._conn.commit()


def _cand(mid, sim, content="different content here"):
    return {
        "id": mid,
        "content": content,
        "created_at": "2026-01-01 00:00:00",
        "similarity": sim,
    }


def _dump_state(sm):
    rel = sorted(
        sm._conn.execute(
            "SELECT source_id, target_id, relation_type FROM memory_relations"
        ).fetchall()
    )
    flags = sorted(
        sm._conn.execute(
            "SELECT id, is_current, superseded_by FROM memories "
            "WHERE is_current = 0 OR superseded_by IS NOT NULL"
        ).fetchall()
    )
    return rel, flags


def _reference_two_scan_detect(sm, new_id, candidates, new_content):
    """Verbatim pre-s69 semantics: two independent _find_similar scans over the
    same top-8 window (identical query), contradictions first, extends second."""
    if len(new_content.strip()) >= 50:
        similar = []
        for mem in candidates:
            if mem["similarity"] >= SIMILARITY_THRESHOLD_CONTRADICTION:
                similar.append(mem)
                if len(similar) >= 3:
                    break
        for mem in similar:
            if mem["content"].strip() != new_content.strip():
                sm._conn.execute(
                    "UPDATE memories SET is_current = 0, superseded_by = ? WHERE id = ?",
                    (new_id, mem["id"]),
                )
                sm._conn.execute(
                    "INSERT OR IGNORE INTO memory_relations "
                    "(source_id, target_id, relation_type) VALUES (?, ?, 'updates')",
                    (new_id, mem["id"]),
                )
    similar = []
    for mem in candidates:
        if mem["similarity"] >= SIMILARITY_THRESHOLD_EXTENDS:
            similar.append(mem)
            if len(similar) >= 3:
                break
    for mem in similar:
        if mem["similarity"] < SIMILARITY_THRESHOLD_CONTRADICTION:
            sm._conn.execute(
                "INSERT OR IGNORE INTO memory_relations "
                "(source_id, target_id, relation_type) VALUES (?, ?, 'extends')",
                (new_id, mem["id"]),
            )


class TestSingleScan:
    def test_long_text_uses_exactly_one_scan(self, sm):
        if not sm._has_vector:
            pytest.skip("sqlite-vector extension not available")
        calls = []
        sm._vector_scan = lambda *a, **k: (calls.append(1), [])[1]
        sm.store(LONG_TEXT, "s69")
        assert len(calls) == 1, "50+ char store must perform exactly one vector scan"

    def test_short_text_uses_exactly_one_scan(self, sm):
        if not sm._has_vector:
            pytest.skip("sqlite-vector extension not available")
        calls = []
        sm._vector_scan = lambda *a, **k: (calls.append(1), [])[1]
        sm.store(SHORT_TEXT, "s69")
        assert len(calls) == 1

    def test_scan_window_matches_old_two_scan_window(self, sm):
        if not sm._has_vector:
            pytest.skip("sqlite-vector extension not available")
        windows = []

        def fake(emb, fetch, exclude_id=None):
            windows.append((fetch, exclude_id))
            return []

        sm._vector_scan = fake
        mid = sm.store(LONG_TEXT, "s69")
        # each original _find_similar call fetched limit+5 = 3+5 rows
        assert windows == [(8, mid)]


class TestEquivalenceVsOldTwoScanReference:
    @pytest.mark.parametrize(
        "content,cands",
        [
            pytest.param(LONG_TEXT, [_cand("old-1", 0.91)], id="one-contradiction"),
            pytest.param(LONG_TEXT, [
                _cand("old-1", 0.93, content=LONG_TEXT + " "),
                _cand("old-2", 0.86),
            ], id="identical-content-still-counts-toward-cap"),
            pytest.param(
                LONG_TEXT,
                [_cand("old-%d" % i, 0.90 - i * 0.001) for i in range(5)],
                id="cap-three-contradictions",
            ),
            pytest.param(LONG_TEXT, [
                _cand("a", 0.90), _cand("b", 0.60), _cand("c", 0.95),
                _cand("d", 0.55), _cand("e", 0.40),
            ], id="mixed-bands"),
            pytest.param(SHORT_TEXT, [_cand("a", 0.90), _cand("b", 0.70)],
                         id="short-text-no-contradictions"),
            pytest.param(LONG_TEXT, [_cand("a", 0.49)], id="below-extends-threshold"),
            pytest.param(LONG_TEXT, [], id="no-candidates"),
            pytest.param(LONG_TEXT, [_cand("a", 0.85), _cand("b", 0.50)],
                         id="boundary-similarities"),
        ],
    )
    def test_merged_matches_reference(self, tmp_path, monkeypatch, content, cands):
        _patch_fastembed(monkeypatch)
        ids = [c["id"] for c in cands] + ["new-1"]

        def run(merged):
            sm = StorageManager(base_path=str(tmp_path / ("merged" if merged else "ref")))
            try:
                _seed(sm, ids)
                sm._vector_scan = lambda emb, fetch, exclude_id=None: [dict(c) for c in cands]
                if merged:
                    sm._detect_relations_and_contradictions("new-1", [0.0] * 384, content)
                else:
                    _reference_two_scan_detect(sm, "new-1", cands, content)
                return _dump_state(sm)
            finally:
                sm.close()

        merged = run(True)
        reference = run(False)
        assert merged == reference
        if cands and max(c["similarity"] for c in cands) >= SIMILARITY_THRESHOLD_EXTENDS:
            assert merged[0], "non-trivial candidate table must produce relations"


class TestFindSimilarEquivalence:
    def test_find_similar_is_band_over_vector_scan(self, sm, monkeypatch):
        if not sm._has_vector:
            pytest.skip("sqlite-vector extension not available")
        calls = []
        real_scan = StorageManager._vector_scan

        def spy(self, embedding, fetch, exclude_id=None):
            calls.append(fetch)
            return real_scan(self, embedding, fetch, exclude_id=exclude_id)

        monkeypatch.setattr(StorageManager, "_vector_scan", spy)
        for text in ("alpha memory", "beta memory", "gamma memory"):
            sm.store(text, "s69")
        probe = [1.0] + [0.0] * 383
        got = sm._find_similar(probe, threshold=0.0, limit=2, exclude_id=None)
        manual = [
            r for r in real_scan(sm, probe, 2 + 5, exclude_id=None)
            if r["similarity"] >= 0.0
        ][:2]
        assert got == manual
        assert calls[-1] == 2 + 5


class TestOverlappedModelLoad:
    def test_load_happens_on_worker_thread(self, monkeypatch, tmp_path):
        threads = []

        class _SlowEmbedding(_FakeFastEmbed):
            def __init__(self, model_name, *a, **k):
                threads.append(threading.current_thread().name)
                time.sleep(0.05)
                super().__init__(model_name, *a, **k)

        _patch_fastembed(monkeypatch, _SlowEmbedding)
        sm = StorageManager(base_path=str(tmp_path / "memdio"))
        try:
            sm.store(LONG_TEXT, "s69")
            assert threads == ["memdio-embed-model-load"], \
                "model must load on the background loader thread (overlap)"
            assert sm._embedder is not None
            assert sm._embed_load is None
        finally:
            sm.close()

    def test_background_failure_falls_back_to_sync_load(self, monkeypatch, tmp_path):
        attempts = []

        class _FlakyEmbedding(_FakeFastEmbed):
            def __init__(self, model_name, *a, **k):
                attempts.append(threading.current_thread().name)
                if len(attempts) == 1:
                    raise RuntimeError("simulated background failure")
                super().__init__(model_name, *a, **k)

        _patch_fastembed(monkeypatch, _FlakyEmbedding)
        sm = StorageManager(base_path=str(tmp_path / "memdio"))
        try:
            mid = sm.store(LONG_TEXT, "s69")
            assert mid
            assert sm._embedder is not None
            assert sm._has_vector is True, "sync retry success must not latch features off"
            assert len(attempts) == 2, "background attempt + synchronous retry"
            if sm._has_vector:
                row = sm._conn.execute(
                    "SELECT embedding FROM memories WHERE id=?", (mid,)
                ).fetchone()
                assert row[0] is not None
        finally:
            sm.close()

    def test_thread_start_failure_falls_back_to_old_order(self, monkeypatch, tmp_path):
        _patch_fastembed(monkeypatch)
        real_thread = threading.Thread

        class _NoStartThread(real_thread):
            def start(self):
                raise RuntimeError("can't start thread")

        monkeypatch.setattr(storage_mod.threading, "Thread", _NoStartThread)
        sm = StorageManager(base_path=str(tmp_path / "memdio"))
        try:
            mid = sm.store(LONG_TEXT, "s69")
            assert mid
            assert sm._embedder is not None, "synchronous fallback must still load"
            assert sm._embed_load is None
        finally:
            sm.close()

    def test_model_unavailable_store_still_works(self, monkeypatch, tmp_path):
        class _DeadEmbedding(_FakeFastEmbed):
            def __init__(self, *a, **k):
                raise RuntimeError("no model at all")

        _patch_fastembed(monkeypatch, _DeadEmbedding)
        sm = StorageManager(base_path=str(tmp_path / "memdio"))
        try:
            mid = sm.store(LONG_TEXT, "s69")
            assert mid, "store() must succeed without embeddings (old semantics)"
            assert sm.retrieve(mid)
            assert sm._has_vector is False
        finally:
            sm.close()

    def test_no_thread_when_embedder_already_loaded(self, sm):
        sm._embedder = _FakeFastEmbed("x")
        started = []
        real_thread = threading.Thread

        class _CountingThread(real_thread):
            def start(self):
                started.append(1)
                super().start()

        storage_mod.threading.Thread = _CountingThread
        try:
            sm._start_embed_model_load()
        finally:
            storage_mod.threading.Thread = real_thread
        assert started == []
        assert sm._embed_load is None
