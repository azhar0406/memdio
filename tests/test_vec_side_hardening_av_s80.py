# -*- coding: utf-8 -*-
"""vec_side hardening, deterministic edge cases (task AV / s80).

Companion to tests/test_vec_side_table_at_s77.py: no threads, no racing
processes. Covers orphan side rows (SQL-only main delete), supersede /
is_current churn, NULL embeddings, main rows written without a side row,
wrong-length side blobs, double opens, deleted marker, half-populated
vec_side, and the same orphan flow on a throwaway COPY of the prod store.

Correct behaviour is asserted; known-bug cases are strict xfail with the
bug described in the reason.
"""
import hashlib
import json
import os
import shutil
import sqlite3

import numpy as np_mod
import pytest

from memdio.core.storage import StorageManager

PROD_SRC = "/home/node/prod-backups/index-20261225-post-at.db"


def _fake_vec(text):
    h = int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "big")
    return np_mod.random.default_rng(h).standard_normal(384).astype(np_mod.float32)


class FakeEmbedder:
    def embed(self, texts):
        for t in texts:
            yield _fake_vec(t)


@pytest.fixture()
def sm(monkeypatch, tmp_path):
    monkeypatch.delenv("MEMDIO_EMBED_MODEL", raising=False)
    monkeypatch.setattr(StorageManager, "_get_embedder", lambda self: FakeEmbedder())
    mgr = StorageManager(base_path=str(tmp_path / "memdio"))
    if not mgr._has_vector:
        pytest.skip("sqlite-vector extension not available in this environment")
    yield mgr
    if mgr._conn is not None:
        mgr.close()


def _reopen(tmp_path, expect_source=None):
    sm2 = StorageManager(base_path=str(tmp_path / "memdio"))
    if expect_source is not None:
        assert sm2._vector_scan_source() == expect_source
    return sm2


def _counts(mgr):
    return mgr._conn.execute(
        "SELECT (SELECT COUNT(*) FROM vec_side),"
        " (SELECT COUNT(*) FROM memories WHERE embedding IS NOT NULL)"
    ).fetchone()


def _forced_search(mgr, table, query, top_k=10, include_superseded=False):
    orig = mgr.__dict__.get("_vector_scan_source")
    mgr._vector_scan_source = lambda: table
    try:
        return [(r["id"], r["score"]) for r in
                mgr.semantic_search(query, top_k=top_k,
                                    include_superseded=include_superseded)]
    finally:
        if orig is None:
            del mgr._vector_scan_source
        else:
            mgr._vector_scan_source = orig


def _sql(mgr, sql, params=()):
    mgr._conn.execute(sql, params)
    mgr._conn.commit()


def _store3(mgr):
    return [mgr.store("alpha topic one", tags="t", detect=False),
            mgr.store("beta topic two", tags="t", detect=False),
            mgr.store("gamma topic three", tags="t", detect=False)]


def _rowid(mgr, mem_id):
    return mgr._conn.execute("SELECT rowid FROM memories WHERE id=?",
                             (mem_id,)).fetchone()[0]


# ---------------------------------------------------------------- (a) orphan


def test_orphan_side_row_detected_and_harmless(sm):
    ids = _store3(sm)
    assert sm._vector_scan_source() == "vec_side"
    _sql(sm, "DELETE FROM memories WHERE id=?", (ids[0],))  # pre-AT style
    side, main = _counts(sm)
    assert (side, main) == (3, 2)               # orphan IS detected by the count
    assert sm._vector_scan_source() == "memories"  # -> fast path off, no ghost

    # no ghost can appear even when the vec_side scan is forced: the JOIN
    # back to memories drops the orphan rowid.
    forced_side = _forced_search(sm, "vec_side", "alpha topic one")
    assert ids[0] not in [i for i, _ in forced_side]
    forced_main = _forced_search(sm, "memories", "alpha topic one")
    assert set(i for i, _ in forced_side) == set(i for i, _ in forced_main)


def test_orphan_swept_and_fast_path_restores_on_open(sm, tmp_path):
    ids = _store3(sm)
    _sql(sm, "DELETE FROM memories WHERE id=?", (ids[1],))
    sm.close()
    sm2 = _reopen(tmp_path)
    assert sm2._conn.execute(
        "SELECT COUNT(*) FROM vec_side WHERE rowid NOT IN (SELECT rowid FROM memories)"
    ).fetchone()[0] == 0                       # orphan swept by the next open
    assert _counts(sm2) == (2, 2)
    assert sm2._vector_scan_source() == "vec_side"  # fast path back on
    assert sm2._conn.execute(
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "1"
    sm2.close()


# ----------------------------------------------------------- (b) superseded


def test_supersede_leaves_side_table_and_fast_path_alone(sm):
    ids = _store3(sm)
    _sql(sm, "UPDATE memories SET is_current=0, superseded_by=? WHERE id=?",
         (ids[1], ids[0]))
    assert sm._vector_scan_source() == "vec_side"   # completeness unchanged
    assert sm._conn.execute("SELECT COUNT(*) FROM vec_side").fetchone()[0] == 3
    out = [i for i, _ in _forced_search(sm, "vec_side", "alpha topic one")]
    assert ids[0] not in out                      # scan filters is_current=1
    out_all = [i for i, _ in _forced_search(sm, "vec_side", "alpha topic one",
                                            include_superseded=True)]
    assert ids[0] in out_all                      # visible when requested
    assert _forced_search(sm, "memories", "alpha topic one",
                          include_superseded=True) == \
        _forced_search(sm, "vec_side", "alpha topic one",
                       include_superseded=True)


def test_is_current_flip_back_no_ghost(sm):
    ids = _store3(sm)
    _sql(sm, "UPDATE memories SET is_current=0 WHERE id=?", (ids[2],))
    _sql(sm, "UPDATE memories SET is_current=1 WHERE id=?", (ids[2],))
    assert sm._vector_scan_source() == "vec_side"
    out = [i for i, _ in _forced_search(sm, "vec_side", "gamma topic three")]
    assert ids[2] in out


# ------------------------------------------------------------ (c) NULL embed


def test_null_embedding_row_invisible_both_scans_no_fastpath_change(sm):
    ids = _store3(sm)
    _sql(sm, "INSERT INTO memories(id,content,tags,flac_blob,embedding)"
             " VALUES('nullembed','nc','t',x'00',NULL)")
    assert sm._vector_scan_source() == "vec_side"  # NULL not counted either side
    q = _fake_vec("alpha topic one").tolist()
    side = [i for i, _ in _forced_scan(sm, "vec_side", q)]
    main = [i for i, _ in _forced_scan(sm, "memories", q)]
    assert "nullembed" not in side and "nullembed" not in main  # not a ghost
    assert set(side) == set(main)                 # NULL rows skipped both ways
    # semantic_search auto-embeds NULL rows first (pre-AT s40 behavior) and
    # keeps the side row in the same transaction -> afterwards it is findable.
    after = [i for i, _ in _forced_search(sm, "vec_side", "nc nc")]
    assert "nullembed" in after
    assert sm._conn.execute(
        "SELECT embedding IS NOT NULL FROM vec_side WHERE rowid ="
        " (SELECT rowid FROM memories WHERE id='nullembed')").fetchone()[0] == 1


def test_backfill_skips_null_embedding_on_open(sm, tmp_path):
    _store3(sm)
    _sql(sm, "INSERT INTO memories(id,content,tags,flac_blob,embedding)"
             " VALUES('nullembed','nc','t',x'00',NULL)")
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side")
    assert sm2._conn.execute(
        "SELECT COUNT(*) FROM vec_side WHERE embedding IS NULL").fetchone()[0] == 0
    assert _counts(sm2) == (3, 3)                 # NULL row not copied
    sm2.close()


# ------------------------------------------------- (d) main row, no side row


def _forced_scan(mgr, table, vec, fetch=10):
    orig = mgr.__dict__.get("_vector_scan_source")
    mgr._vector_scan_source = lambda: table
    try:
        return [(r["id"], r["similarity"]) for r in mgr._vector_scan(vec, fetch)]
    finally:
        if orig is None:
            del mgr._vector_scan_source
        else:
            mgr._vector_scan_source = orig


def test_insert_without_side_row_found_before_backfill(sm, tmp_path):
    ids = _store3(sm)
    emb = _fake_vec("delta topic four").tolist()
    _sql(sm, "INSERT INTO memories(id,content,tags,flac_blob,embedding)"
             " VALUES('noside','delta topic four','t',x'00',vector_as_f32(?))",
         (json.dumps(emb),))
    side, main = _counts(sm)
    assert (side, main) == (3, 4)                   # side row missing
    assert sm._vector_scan_source() == "memories"   # fast path off -> fallback
    out = [i for i, _ in _forced_scan(sm, "memories", emb)]
    assert "noside" in out                          # found by scan pre-backfill
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side")
    assert _counts(sm2) == (4, 4)                   # backfill added the side row
    out2 = [i for i, _ in _forced_scan(sm2, "vec_side", emb)]
    assert "noside" in out2                         # and still found
    sm2.close()


@pytest.mark.xfail(strict=True,
                   reason="s80 bug: backfill never repairs a STALE side row — "
                          "its WHERE m.rowid NOT IN (SELECT rowid FROM vec_side) "
                          "skips rowids the side table already has, so the "
                          "docstring claim 'INSERT OR REPLACE also repairs stale "
                          "side rows' is false. After an external main delete "
                          "leaves an orphan and an external insert reuses the "
                          "rowid with a new embedding, the counts match, the "
                          "fast path stays on and serves the OLD vector "
                          "forever (reopen included).")
def test_rowid_reuse_stale_side_row_repaired_on_open(sm, tmp_path):
    ids = _store3(sm)
    rid = _rowid(sm, ids[1])
    _sql(sm, "DELETE FROM memories WHERE id=?", (ids[1],))   # orphan side row
    _sql(sm, "INSERT INTO memories(rowid,id,content,tags,flac_blob,embedding)"
             " VALUES(?, 'reused','reused content zzz','t',x'00',"
             " vector_as_f32(?))",
         (rid, json.dumps(_fake_vec("reused content zzz").tolist())))
    assert _counts(sm) == (3, 3)
    assert sm._vector_scan_source() == "vec_side"
    q = _fake_vec("reused content zzz").tolist()
    side = {i: s for i, s in _forced_scan(sm, "vec_side", q)}
    main = {i: s for i, s in _forced_scan(sm, "memories", q)}
    assert abs(side["reused"] - main["reused"]) > 0.5   # stale vector served
    sm.close()
    sm2 = StorageManager(base_path=str(tmp_path / "memdio"))
    same = sm2._conn.execute(
        "SELECT v.embedding = m.embedding FROM vec_side v"
        " JOIN memories m ON m.rowid = v.rowid WHERE m.id='reused'"
    ).fetchone()[0]
    sm2.close()
    assert same == 1                                # repair (currently false)


# -------------------------------------------------------- (e) wrong length


def test_wrong_length_side_blob_scanned_with_garbage_not_crashing(sm, tmp_path):
    ids = _store3(sm)
    rid = _rowid(sm, ids[0])
    q = _fake_vec("alpha topic one").tolist()
    _sql(sm, "UPDATE vec_side SET embedding = X'0102030405060708' WHERE rowid=?",
         (rid,))
    side = {i: s for i, s in _forced_scan(sm, "vec_side", q)}  # no exception
    main = {i: s for i, s in _forced_scan(sm, "memories", q)}
    assert set(main) - set(side) == {ids[0]}   # corrupt row dropped from scan...
    assert sm._vector_scan_source() == "vec_side"  # ...yet fast path stays on
    assert all(abs(side[i] - main[i]) < 1e-9 for i in set(side))  # no ghosts
    emb = sm._conn.execute("SELECT embedding FROM memories WHERE id=?",
                           (ids[0],)).fetchone()[0]
    _sql(sm, "UPDATE vec_side SET embedding = ? || X'00' WHERE rowid=?",
         (emb, rid))                                  # 1 byte too long
    side2 = {i: s for i, s in _forced_scan(sm, "vec_side", q)}
    assert set(side2) == set(main)                   # extra byte tolerated...
    assert side2[ids[0]] == pytest.approx(1.0, abs=1e-6)  # correct sim back
    _sql(sm, "UPDATE vec_side SET embedding = X'0102030405060708' WHERE rowid=?",
         (rid,))
    assert sm._vector_scan_source() == "vec_side"   # count check blind to this
    sm.close()
    sm2 = StorageManager(base_path=str(tmp_path / "memdio"))
    assert sm2._conn.execute(
        "SELECT LENGTH(embedding) FROM vec_side WHERE rowid=?", (rid,)
    ).fetchone()[0] == 8                             # reopen does NOT repair
    sm2.close()


@pytest.mark.xfail(strict=True,
                   reason="s80 bug: _vector_scan_source only counts non-NULL"
                          "side rows, so a wrong-length blob keeps the fast"
                          " path ON while vector_full_scan silently decodes it"
                          " as garbage -> the memory is scored wrong (not"
                          " dropped) and no open ever repairs the row. The"
                          " completeness check should require"
                          " LENGTH(embedding)=dim*4 and the backfill should"
                          " REPLACE mismatched/stale rows.")
def test_wrong_length_side_blob_must_not_corrupt_scores(sm):
    ids = _store3(sm)
    rid = _rowid(sm, ids[0])
    q = _fake_vec("alpha topic one").tolist()
    _sql(sm, "UPDATE vec_side SET embedding = X'0102030405060708' WHERE rowid=?",
         (rid,))
    side = {i: s for i, s in _forced_scan(sm, "vec_side", q)}
    assert side[ids[0]] == pytest.approx(1.0, abs=1e-3)  # garbage today


# ------------------------------------------------- (f) opens, marker, halves


def test_double_open_idempotent_no_duplicate_side_rows(sm, tmp_path):
    ids = _store3(sm)
    sm.close()
    for _ in range(2):
        sm2 = StorageManager(base_path=str(tmp_path / "memdio"))
        assert _counts(sm2) == (3, 3)               # no duplicates, no loss
        assert sm2._vector_scan_source() == "vec_side"
        sm2.close()


def test_marker_deleted_live_and_restored_on_open(sm, tmp_path):
    _store3(sm)
    _sql(sm, "DELETE FROM memdio_meta WHERE key='vec_side'")
    assert sm._vector_scan_source() == "vec_side"   # marker is informational
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side")
    assert sm2._conn.execute(
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "1"
    sm2.close()


def test_half_populated_vec_side_backfilled_on_open(sm, tmp_path):
    ids = _store3(sm)
    _sql(sm, "DELETE FROM vec_side WHERE rowid <= (SELECT MIN(rowid)"
             " FROM vec_side) + 1000")               # simulate killed backfill
    _sql(sm, "INSERT INTO vec_side(rowid, embedding) SELECT rowid, embedding"
             " FROM memories WHERE rowid <= 1")     # keep ~half of the rows
    assert _counts(sm)[0] < _counts(sm)[1]          # incomplete -> fallback
    assert sm._vector_scan_source() == "memories"
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side")
    assert _counts(sm2) == (3, 3)                   # open completed the copy
    assert sm2._conn.execute(
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "1"
    sm2.close()


# ------------------------------------------------------- prod-shaped (COPY)


def test_prod_copy_sql_only_delete_orphan_flow(monkeypatch, tmp_path):
    """Plain-file COPY of the post-AT prod store; source never opened here."""
    if not os.path.exists(PROD_SRC):
        pytest.skip("prod backup not present")
    if shutil.disk_usage(str(tmp_path)).free < 2 ** 30:
        pytest.skip("not enough free disk for the 411MB copy")
    monkeypatch.delenv("MEMDIO_EMBED_MODEL", raising=False)
    monkeypatch.setattr(StorageManager, "_get_embedder", lambda self: FakeEmbedder())
    base = str(tmp_path / "prodcopy")
    os.makedirs(base)
    shutil.copyfile(PROD_SRC, os.path.join(base, "index.db"))  # read-only use
    src_stat = os.stat(PROD_SRC)
    mgr = StorageManager(base_path=base)
    try:
        if not mgr._has_vector:
            pytest.skip("sqlite-vector extension not available")
        # post-AT store: backfill already complete, marker present, fast path on
        assert mgr._vector_scan_source() == "vec_side"
        assert mgr._conn.execute(
            "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "1"
        victim = mgr._conn.execute(
            "SELECT m.id FROM memories m WHERE m.embedding IS NOT NULL"
            " AND m.is_current = 1 AND NOT EXISTS (SELECT 1"
            "   FROM memory_relations r"
            "   WHERE r.source_id = m.id OR r.target_id = m.id)"
            " ORDER BY m.created_at, m.id LIMIT 1").fetchone()[0]
        _sql(mgr, "DELETE FROM memories WHERE id=?", (victim,))  # pre-AT style
        side, main = _counts(mgr)
        assert side == main + 1                       # orphan detected
        assert mgr._vector_scan_source() == "memories"
        out = [i for i, _ in _forced_scan(mgr, "vec_side",
                                          _fake_vec("prod probe query").tolist(), 50)]
        assert victim not in out                      # ghost impossible via JOIN
        mgr.close()
        mgr2 = StorageManager(base_path=base)
        assert mgr2._conn.execute(
            "SELECT COUNT(*) FROM vec_side WHERE rowid NOT IN"
            " (SELECT rowid FROM memories)").fetchone()[0] == 0
        assert mgr2._vector_scan_source() == "vec_side"  # fast path restored
        mgr2.close()
    finally:
        after = os.stat(PROD_SRC)                     # source untouched
        assert after.st_size == src_stat.st_size and after.st_mtime_ns == src_stat.st_mtime_ns
