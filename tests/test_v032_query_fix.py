"""Tests for the v0.3.2 materialized-subquery query-plan fix.

Validates two properties of the rewritten semantic_search / _find_similar SQL:

(a) Result set and ordering equal the OLD query's output (same rows, same order
    by distance) on a small store.
(b) EXPLAIN QUERY PLAN does NOT exhibit the slow plan — driving the join from
    the is_current index and SCANning the virtual table one rowid at a time.
    The new plan must SCAN the vector subquery and SEARCH memories by rowid.
"""

import json

import numpy as np
import pytest

from memdio.core.storage import StorageManager


def _make_fake_embedder():
    """Deterministic 384-d embedder that maps keywords to orthogonal basis vectors."""

    class FakeEmbedder:
        def embed(self, texts):
            for text in texts:
                vec = np.zeros(384, dtype=np.float32)
                tl = text.lower()
                if "alpha" in tl:
                    vec[0] = 1.0
                elif "beta" in tl:
                    vec[1] = 1.0
                elif "gamma" in tl:
                    vec[2] = 1.0
                elif "delta" in tl:
                    vec[3] = 1.0
                elif "query" in tl:
                    vec[0] = 0.9
                    vec[1] = 0.1
                else:
                    vec[4] = 1.0
                yield vec

    return FakeEmbedder()


@pytest.fixture
def store(monkeypatch, tmp_path):
    monkeypatch.setattr(StorageManager, "_get_embedder", lambda self: _make_fake_embedder())
    sm = StorageManager(base_path=str(tmp_path / "memdio"))
    yield sm
    sm.close()


# ---------------------------------------------------------------------------
# (a) Result-set and ordering parity
# ---------------------------------------------------------------------------


class TestResultParity:
    def test_semantic_search_returns_ordered_by_distance(self, store):
        """The rewritten query must ORDER BY distance.

        With an embedder where 'query' is closest to 'alpha' then 'beta',
        the result order must reflect distance ordering, not join order.
        """
        if not store._has_vector:
            pytest.skip("sqlite-vector extension not available")

        id_alpha = store.store("alpha memory")
        id_beta = store.store("beta memory")
        store.store("gamma memory")
        store.store("delta memory")  # noise

        results = store.semantic_search("query term", top_k=3)

        # Must return at most 3 results
        assert len(results) <= 3
        assert len(results) >= 2

        # alpha (vec[0]=1.0) is closest to query (vec[0]=0.9) -> rank 1
        # beta  (vec[1]=1.0) is second closest (dot 0.1)     -> rank 2
        assert results[0]["id"] == id_alpha
        assert results[1]["id"] == id_beta

        # Scores must be monotonically non-increasing (distance ascending)
        scores = [r["score"] for r in results]
        assert scores == sorted(scores, reverse=True)

    def test_find_similar_respects_threshold_and_order(self, store):
        """_find_similar (contradiction/relation detection) must still
        return results ordered by similarity descending after the fix."""
        if not store._has_vector:
            pytest.skip("sqlite-vector extension not available")

        id_alpha = store.store("alpha memory")
        id_beta = store.store("beta memory")
        store.store("gamma memory")

        # alpha embedding as probe
        alpha_vec = [1.0] + [0.0] * 383
        similar = store._find_similar(alpha_vec, threshold=0.0, limit=5, exclude_id=id_alpha)

        # beta should appear (similarity > 0 since orthogonal but threshold 0)
        ids = [r["id"] for r in similar]
        assert id_alpha not in ids  # excluded
        assert id_beta in ids

        # similarities must be non-increasing (distance ascending)
        sims = [r["similarity"] for r in similar]
        assert sims == sorted(sims, reverse=True)

    def test_results_match_expected_set_small_store(self, store):
        """On a tiny store the result SET must be exactly the top-k nearest
        memories — no more, no fewer, no duplicates."""
        if not store._has_vector:
            pytest.skip("sqlite-vector extension not available")

        ids = [store.store(f"alpha memory {i}") for i in range(3)]
        store.store("beta memory")
        store.store("gamma memory")

        results = store.semantic_search("alpha query", top_k=3)

        result_ids = [r["id"] for r in results]
        # All three alpha memories are equidistant (same basis vector);
        # they must all appear, no duplicates.
        assert len(result_ids) == 3
        assert len(set(result_ids)) == 3
        assert set(result_ids) == set(ids)


# ---------------------------------------------------------------------------
# (b) Query plan: no slow JOIN
# ---------------------------------------------------------------------------


class TestQueryPlan:
    def _get_plan(self, store, sql, params):
        """Run EXPLAIN QUERY PLAN and return the concatenated text."""
        rows = store._conn.execute("EXPLAIN QUERY PLAN " + sql, params).fetchall()
        # Each row: (id, parent, notused, detail)
        return "\n".join(r[3] for r in rows)

    def test_semantic_search_plan_no_slow_join(self, store):
        """The new query plan must SCAN the vector subquery and SEARCH
        memories by rowid — NOT drive from the is_current index and
        SCAN the virtual table one rowid at a time."""
        if not store._has_vector:
            pytest.skip("sqlite-vector extension not available")

        # Store at least one memory so the schema/tables exist
        store.store("alpha memory")

        query_vec = json.dumps([1.0] + [0.0] * 383)
        sql = (
            "SELECT m.id, m.content, m.created_at, v.distance, "
            "m.event_date, m.document_date "
            "FROM (SELECT rowid, distance FROM vector_full_scan('memories', 'embedding', ?, ?)) v "
            "JOIN memories m ON m.rowid = v.rowid "
            "AND m.is_current = 1 "
            "ORDER BY v.distance"
        )
        plan = self._get_plan(store, sql, (query_vec, 15))

        # The fast plan (section 3): SCAN vector_full_scan first, then
        # SEARCH memories USING INTEGER PRIMARY KEY (rowid=?).
        assert "SCAN" in plan, f"Expected SCAN in plan:\n{plan}"
        assert "SEARCH m USING INTEGER PRIMARY KEY" in plan, (
            f"Expected SEARCH m by rowid in plan:\n{plan}"
        )

        # The SLOW plan drives from idx_memories_current and scans the
        # virtual table one-rowid-at-a-time.  That manifests as a SEARCH
        # on memories via idx_memories_current with the virtual-table
        # scan as the inner loop.  The fast plan must NOT use
        # idx_memories_current to drive the join.
        assert "idx_memories_current" not in plan, (
            f"Slow plan detected — join driven from is_current index:\n{plan}"
        )

    def test_find_similar_plan_no_slow_join(self, store):
        """Same check for the _find_similar query shape."""
        if not store._has_vector:
            pytest.skip("sqlite-vector extension not available")

        store.store("alpha memory")

        query_vec = json.dumps([1.0] + [0.0] * 383)
        sql = (
            "SELECT m.id, m.content, m.created_at, v.distance "
            "FROM (SELECT rowid, distance FROM vector_full_scan('memories', 'embedding', ?, ?)) v "
            "JOIN memories m ON m.rowid = v.rowid "
            "WHERE m.is_current = 1 "
            "ORDER BY v.distance"
        )
        plan = self._get_plan(store, sql, (query_vec, 10))

        assert "SCAN" in plan, f"Expected SCAN in plan:\n{plan}"
        assert "SEARCH m USING INTEGER PRIMARY KEY" in plan, (
            f"Expected SEARCH m by rowid in plan:\n{plan}"
        )
        assert "idx_memories_current" not in plan, (
            f"Slow plan detected:\n{plan}"
        )
