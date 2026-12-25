# -*- coding: utf-8 -*-
"""Narrow vec_side scan table (task AT / s77).

The side table takes vector_full_scan off the fat memories table (s75:
scan cost is per-byte and the flac blobs dominate). These tests pin the
contract: purely additive schema, byte-identical scan results either way,
transactional side sync in store()/delete(), idempotent resumable
backfill at open, fallback to the main-table scan whenever the side
table is missing or incomplete, and safety for concurrent first opens.
"""
import hashlib
import json
import os
import sqlite3
import threading

import numpy as np_mod
import pytest

from memdio.core import storage as storage_mod
from memdio.core.storage import StorageManager


def _fake_vec(text):
    h = int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big")
    rng = np_mod.random.default_rng(h)
    return rng.standard_normal(384).astype(np_mod.float32)


class FakeEmbedder:
    def embed(self, texts):
        for t in texts:
            yield _fake_vec(t)


@pytest.fixture()
def side_storage(monkeypatch, tmp_path):
    monkeypatch.delenv("MEMDIO_EMBED_MODEL", raising=False)
    monkeypatch.setattr(StorageManager, "_get_embedder", lambda self: FakeEmbedder())
    sm = StorageManager(base_path=str(tmp_path / "memdio"))
    if not sm._has_vector:
        pytest.skip("sqlite-vector extension not available in this environment")
    yield sm
    if sm._conn is not None:
        sm.close()


def _counts(sm):
    return sm._conn.execute(
        "SELECT (SELECT COUNT(*) FROM vec_side),"
        " (SELECT COUNT(*) FROM memories WHERE embedding IS NOT NULL)"
    ).fetchone()


def _scan_forced(sm, table, vec, fetch=10):
    """_vector_scan with the scan table forced, as (id, similarity) list."""
    orig = sm.__dict__.get("_vector_scan_source")
    sm._vector_scan_source = lambda: table
    try:
        return [(r["id"], r["similarity"]) for r in sm._vector_scan(vec, fetch)]
    finally:
        if orig is None:
            del sm._vector_scan_source
        else:
            sm._vector_scan_source = orig


def _search_forced(sm, table, query, top_k=10):
    """semantic_search with the scan table forced, as (id, score) list."""
    orig = sm.__dict__.get("_vector_scan_source")
    sm._vector_scan_source = lambda: table
    try:
        return [(r["id"], r["score"]) for r in sm.semantic_search(query, top_k=top_k)]
    finally:
        if orig is None:
            del sm._vector_scan_source
        else:
            sm._vector_scan_source = orig


def test_equivalence_50_queries_old_vs_new(side_storage):
    """Top-10 ids+distances identical between memories-scan and vec_side-scan."""
    sm = side_storage
    for i in range(40):
        sm.store("memory number %d about topic %s" % (i, ["alpha", "beta", "gamma"][i % 3]))
    sm.semantic_search("warmup")  # trigger model marker + any re-embed pass
    side, main = _counts(sm)
    assert side == main == 40
    for i in range(50):
        q = "query %d alpha beta gamma topic" % i
        old = _scan_forced(sm, "memories", _fake_vec(q).tolist())
        new = _scan_forced(sm, "vec_side", _fake_vec(q).tolist())
        assert old and old == new, q
        # and through the public semantic_search path
        old_s = _search_forced(sm, "memories", q)
        new_s = _search_forced(sm, "vec_side", q)
        assert old_s and old_s == new_s, q


def test_old_format_store_backfills_on_open(side_storage):
    """A store without vec_side opens, backfills, and returns identical results."""
    sm = side_storage
    for i in range(30):
        sm.store("fact %d about things worth recalling" % i)
    warm = [(r["id"], r["score"]) for r in sm.semantic_search("alpha", top_k=5)]
    assert _counts(sm)[0] == 30
    # Simulate an old-format store: no side table, no marker.
    sm._conn.execute("DROP TABLE vec_side")
    sm._conn.execute("DELETE FROM memdio_meta WHERE key='vec_side'")
    sm._conn.commit()
    base = sm.base_path
    sm.close()
    sm2 = StorageManager(base_path=base)
    try:
        assert sm2._has_side
        assert sm2._vector_scan_source() == "vec_side"
        marker = sm2._conn.execute("SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()
        assert marker is not None and marker[0] == "1"
        got = [(r["id"], r["score"]) for r in sm2.semantic_search("alpha", top_k=5)]
        assert got == warm
    finally:
        sm2.close()


def test_old_code_path_write_picked_up_by_backfill(side_storage):
    """A row inserted without a side row: correct results immediately
    (fallback), backfilled into the fast path on the next open."""
    sm = side_storage
    for i in range(10):
        sm.store("stored thing %d with some body text" % i)
    sm.semantic_search("warmup")
    vec = _fake_vec("latecomer text").tolist()
    sm._conn.execute(
        "INSERT INTO memories (id, content, tags, encoder_version, flac_blob, embedding)"
        " VALUES (?,?,?,3,x'00', vector_as_f32(?))",
        ("late-id", "latecomer text", None, json.dumps(vec)),
    )
    sm._conn.commit()
    assert sm._vector_scan_source() == "memories"  # incomplete -> fallback
    assert "late-id" in [r["id"] for r in sm.semantic_search("latecomer text", top_k=12)]
    base = sm.base_path
    sm.close()
    sm2 = StorageManager(base_path=base)
    try:
        assert _counts(sm2)[0] == _counts(sm2)[1]
        assert sm2._vector_scan_source() == "vec_side"  # backfilled -> fast path
        assert "late-id" in [r["id"] for r in sm2.semantic_search("latecomer text", top_k=12)]
    finally:
        sm2.close()


def test_kill_mid_backfill_resumes(side_storage, monkeypatch):
    """A killed backfill pass (partial side table) completes on next open."""
    sm = side_storage
    for i in range(120):
        sm.store("bulk ingest %d with payload text here" % i, detect=False)
    # Simulate the first-open state of an upgraded store: no side rows.
    sm._conn.execute("DELETE FROM vec_side")
    sm._conn.execute("DELETE FROM memdio_meta WHERE key='vec_side'")
    sm._conn.commit()
    monkeypatch.setattr(storage_mod, "_VEC_SIDE_BATCH", 50)
    StorageManager._backfill_vec_side(sm, max_batches=1)  # "killed" after one batch
    copied = sm._conn.execute("SELECT COUNT(*) FROM vec_side").fetchone()[0]
    assert 0 < copied < 120
    assert sm._vector_scan_source() == "memories"  # still incomplete -> fallback
    base = sm.base_path
    sm.close()
    sm2 = StorageManager(base_path=base)  # resume: finishes the rest
    try:
        assert _counts(sm2) == (120, 120)
        assert sm2._vector_scan_source() == "vec_side"
    finally:
        sm2.close()


def test_two_concurrent_first_opens(side_storage):
    """Two processes (threads here) opening the same store mid-backfill
    while a competing writer holds a transaction: both succeed, the
    result is one complete side table."""
    sm = side_storage
    for i in range(60):
        sm.store("concurrent %d body" % i, detect=False)
    base = sm.base_path
    sm._conn.execute("DROP TABLE vec_side")
    sm._conn.execute("DELETE FROM memdio_meta WHERE key='vec_side'")
    sm._conn.commit()
    sm.close()
    # s74 pattern: another process holding an open write transaction.
    comp = sqlite3.connect(os.path.join(base, "index.db"), check_same_thread=False)
    comp.execute("BEGIN IMMEDIATE")
    comp.execute("CREATE TABLE _at_s77_other(x)")
    timer = threading.Timer(0.4, lambda: (comp.execute("COMMIT"), comp.close()))
    timer.start()
    errors = []

    def _open():
        try:
            StorageManager(base_path=base).close()
        except Exception as exc:  # noqa: BLE001 - reported below
            errors.append(exc)

    threads = [threading.Thread(target=_open) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(60)
    timer.join(10)
    assert not errors, errors
    fin = sqlite3.connect(os.path.join(base, "index.db"))
    side, main = fin.execute(
        "SELECT (SELECT COUNT(*) FROM vec_side), (SELECT COUNT(*) FROM memories WHERE embedding IS NOT NULL)"
    ).fetchone()
    fin.close()
    assert (side, main) == (60, 60)


def test_delete_removes_side_row_keeps_fast_path(side_storage):
    sm = side_storage
    sm.store("keep me around for later", detect=False)
    gone = sm.store("drop me later please", detect=False)
    assert sm._vector_scan_source() == "vec_side"
    assert sm.delete(gone)
    assert sm._conn.execute("SELECT COUNT(*) FROM vec_side").fetchone()[0] == 1
    assert sm._vector_scan_source() == "vec_side"  # no orphan -> still complete


def test_store_writes_main_and_side_in_one_transaction(side_storage):
    """store() commits main+side+F TS together: when the FTS sync inside
    store() fails, the rollback takes BOTH the main row and the side row
    away again — the side table can never hold a row for a memory that
    never committed."""
    sm = side_storage
    mid = sm.store("atomicity probe text here", detect=False)
    assert _counts(sm)[0] == _counts(sm)[1]
    assert sm._conn.execute("SELECT COUNT(*) FROM vec_side WHERE embedding IS NULL").fetchone()[0] == 0
    # Break the next store() after its main+side inserts: the FTS sync
    # raises, _locked rolls the whole transaction back.
    sm._conn.execute("DROP TABLE memories_fts")
    with pytest.raises(sqlite3.OperationalError):
        sm.store("rolled back probe text", detect=False)
    ids = [r["id"] for r in sm.list_all(limit=100)]
    assert mid in ids
    assert "rolled back probe text" not in [r["content"] for r in sm.list_all(limit=100)]
    assert _counts(sm)[0] == _counts(sm)[1]  # no orphan side row survived
