# -*- coding: utf-8 -*-
"""vec_side hardening, deterministic edge cases (task AV / s80).

Companion to tests/test_vec_side_table_at_s77.py: no threads, no racing
processes. Covers orphan side rows (SQL-only main delete), supersede /
is_current churn, NULL embeddings, main rows written without a side row,
wrong-length side blobs, double opens, deleted marker, half-populated
vec_side, and the same orphan flow on a throwaway COPY of the prod store.

Correct behaviour is asserted.  The two bugs s80 filed as strict xfail
(F1: stale side row after external rowid reuse; F2: wrong-length side
blob corrupting scores) are fixed by the s81 marker-2 layout - live
staleness/length verification and repair-on-open - and are regular
passing tests here.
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
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "2"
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


def test_rowid_reuse_stale_side_row_repaired_on_open(sm, tmp_path):
    """s81 F1 fix: an external delete + re-insert reusing the rowid leaves a
    side row that counts correct but is STALE; the mem_id probe demotes the
    fast path while live, the join guard keeps even a forced scan from
    serving the old vector, and the next open re-copies the row."""
    ids = _store3(sm)
    rid = _rowid(sm, ids[1])
    _sql(sm, "DELETE FROM memories WHERE id=?", (ids[1],))   # orphan side row
    _sql(sm, "INSERT INTO memories(rowid,id,content,tags,flac_blob,embedding)"
             " VALUES(?, 'reused','reused content zzz','t',x'00',"
             " vector_as_f32(?))",
         (rid, json.dumps(_fake_vec("reused content zzz").tolist())))
    assert _counts(sm) == (3, 3)               # counts match; only staleness
    assert sm._vector_scan_source() == "memories"
    q = _fake_vec("reused content zzz").tolist()
    side = {i: s for i, s in _forced_scan(sm, "vec_side", q)}
    main = {i: s for i, s in _forced_scan(sm, "memories", q)}
    assert "reused" not in side                # join guard drops the stale row
    assert set(side) == set(main) - {"reused"}
    sm.close()
    sm2 = StorageManager(base_path=str(tmp_path / "memdio"))
    same = sm2._conn.execute(
        "SELECT v.embedding = m.embedding FROM vec_side v"
        " JOIN memories m ON m.rowid = v.rowid WHERE m.id='reused'"
    ).fetchone()[0]
    assert sm2._vector_scan_source() == "vec_side"  # repaired -> fast path on
    sm2.close()
    assert same == 1                                # re-copied live vector


# -------------------------------------------------------- (e) wrong length


def test_wrong_length_side_blob_falls_back_and_is_repaired(sm, tmp_path):
    ids = _store3(sm)
    rid = _rowid(sm, ids[0])
    q = _fake_vec("alpha topic one").tolist()
    _sql(sm, "UPDATE vec_side SET embedding = X'0102030405060708' WHERE rowid=?",
         (rid,))
    side = {i: s for i, s in _forced_scan(sm, "vec_side", q)}  # no exception
    main = {i: s for i, s in _forced_scan(sm, "memories", q)}
    assert set(main) - set(side) == {ids[0]}   # corrupt row dropped from scan...
    assert sm._vector_scan_source() == "memories"  # ...length probe demotes it
    assert all(abs(side[i] - main[i]) < 1e-9 for i in set(side))  # no ghosts
    emb = sm._conn.execute("SELECT embedding FROM memories WHERE id=?",
                           (ids[0],)).fetchone()[0]
    _sql(sm, "UPDATE vec_side SET embedding = ? || X'00' WHERE rowid=?",
         (emb, rid))                                  # 1 byte too long
    side2 = {i: s for i, s in _forced_scan(sm, "vec_side", q)}
    assert set(side2) == set(main)                   # extra byte tolerated...
    assert side2[ids[0]] == pytest.approx(1.0, abs=1e-6)  # correct sim back
    assert sm._vector_scan_source() == "memories"  # length probe catches it
    sm.close()
    sm2 = StorageManager(base_path=str(tmp_path / "memdio"))
    assert sm2._conn.execute(
        "SELECT LENGTH(embedding) FROM vec_side WHERE rowid=?", (rid,)
    ).fetchone()[0] == 384 * 4        # open swept + re-copied the bad rows
    assert sm2._vector_scan_source() == "vec_side"   # repaired -> fast path
    sm2.close()


def test_wrong_length_side_blob_must_not_corrupt_scores(sm):
    ids = _store3(sm)
    rid = _rowid(sm, ids[0])
    _sql(sm, "UPDATE vec_side SET embedding = X'0102030405060708' WHERE rowid=?",
         (rid,))
    # s81 F2 fix: the length probe demotes every scan while the corrupt row
    # is live, so the regular semantic_search is scored from the main table.
    assert sm._vector_scan_source() == "memories"
    got = {r["id"]: r["score"] for r in sm.semantic_search(
        "alpha topic one", top_k=5)}
    assert got[ids[0]] == pytest.approx(1.0, abs=1e-3)   # main-table vector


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
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "2"
    sm2.close()


def test_half_populated_vec_side_backfilled_on_open(sm, tmp_path):
    ids = _store3(sm)
    _sql(sm, "DELETE FROM vec_side WHERE rowid <= (SELECT MIN(rowid)"
             " FROM vec_side) + 1000")               # simulate killed backfill
    _sql(sm, "INSERT INTO vec_side(rowid, mem_id, embedding)"
             " SELECT rowid, id, embedding"
             " FROM memories WHERE rowid <= 1")     # keep ~half of the rows
    assert _counts(sm)[0] < _counts(sm)[1]          # incomplete -> fallback
    assert sm._vector_scan_source() == "memories"
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side")
    assert _counts(sm2) == (3, 3)                   # open completed the copy
    assert sm2._conn.execute(
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "2"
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
        # prod store: old marker '1' -> one-time v2 rebuild at open
        assert mgr._vector_scan_source() == "vec_side"
        assert mgr._conn.execute(
            "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "2"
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


# --------------------------------------------------- s81 contract coverage


def test_mixed_version_delete_reinsert_reuses_rowid(sm, tmp_path):
    """A pre-s81 memdio (no side awareness) deletes + re-inserts out-of-band.

    It removes the main row and puts a new memory at the SAME rowid with a
    fresh embedding, never touching vec_side. The side row is left stale
    (old mem_id, old vector) and counts still match - the s81 staleness
    probe and the open-time repair must catch exactly this.
    """
    ids = _store3(sm)
    rid = _rowid(sm, ids[2])
    base = str(tmp_path / "memdio")
    emb = sm._conn.execute(                       # serialize via the ext once
        "SELECT vector_as_f32(?)",
        (json.dumps(_fake_vec("mixed content yyy").tolist()),)).fetchone()[0]
    sm.close()
    raw = sqlite3.connect(os.path.join(base, "index.db"))  # old-build view
    raw.execute("DELETE FROM memories WHERE id=?", (ids[2],))
    raw.execute(
        "INSERT INTO memories(rowid,id,content,tags,flac_blob,embedding)"
        " VALUES(?, 'mixed','mixed content yyy','t',x'00', ?)",
        (rid, emb))
    raw.commit()
    raw.close()
    sm2 = StorageManager(base_path=base)                   # open repairs
    assert sm2._vector_scan_source() == "vec_side"
    assert _counts(sm2) == (3, 3)
    same = sm2._conn.execute(
        "SELECT v.embedding = m.embedding FROM vec_side v"
        " JOIN memories m ON m.rowid = v.rowid WHERE m.id='mixed'"
    ).fetchone()[0]
    assert same == 1                            # side re-copied from main
    assert sm2._conn.execute(
        "SELECT mem_id FROM vec_side WHERE rowid=?", (rid,)
    ).fetchone()[0] == "mixed"                  # mem_id follows the owner
    top = [r["id"] for r in sm2.semantic_search("mixed content yyy", top_k=1)]
    assert top == ["mixed"]                     # scored with ITS OWN vector
    sm2.close()


def test_marker_one_at_layout_rebuilt_once_to_v2(sm, tmp_path):
    """A real 0.3.2/AT-era store (marker '1', side table WITHOUT mem_id)
    is rebuilt exactly once into the v2 layout and never touched again."""
    _store3(sm)
    _sql(sm, "DROP TABLE vec_side")
    _sql(sm, "CREATE TABLE vec_side(rowid INTEGER PRIMARY KEY,"
             " embedding BLOB NOT NULL)")       # the AT-era layout
    _sql(sm, "INSERT INTO vec_side(rowid, embedding)"
             " SELECT rowid, embedding FROM memories WHERE embedding IS NOT NULL")
    _sql(sm, "UPDATE memdio_meta SET value='1' WHERE key='vec_side'")
    cols = [r[1] for r in sm._conn.execute("PRAGMA table_info(vec_side)")]
    assert "mem_id" not in cols
    sm.close()
    base = str(tmp_path / "memdio")
    sm2 = StorageManager(base_path=base)
    cols2 = [r[1] for r in sm2._conn.execute("PRAGMA table_info(vec_side)")]
    assert "mem_id" in cols2                    # rebuilt into the v2 layout
    assert sm2._conn.execute(
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "2"
    assert _counts(sm2) == (3, 3)
    # every side row carries the id of the memory it was copied from
    assert sm2._conn.execute(
        "SELECT COUNT(*) FROM vec_side v JOIN memories m"
        " ON m.rowid = v.rowid AND m.id = v.mem_id").fetchone()[0] == 3
    sm2.close()
    sm3 = StorageManager(base_path=base)        # second open: no rebuild
    assert _counts(sm3) == (3, 3)
    assert sm3._conn.execute(
        "SELECT value FROM memdio_meta WHERE key='vec_side'").fetchone()[0] == "2"
    sm3.close()


def test_external_connection_write_invalidates_cached_verdict(sm, tmp_path):
    """s81 review: the memoized probe verdict must not hide a write made
    by ANOTHER connection. total_changes only moves on this handle's own
    writes, so the cache is additionally keyed on PRAGMA data_version,
    which SQLite bumps on every commit to the file, whoever made it."""
    ids = _store3(sm)
    assert sm._vector_scan_source() == "vec_side"    # verdict cached here
    ext = sqlite3.connect(str(tmp_path / "memdio" / "index.db"))
    try:
        ext.execute("DELETE FROM memories WHERE id=?", (ids[2],))
        ext.commit()
    finally:
        ext.close()
    assert _counts(sm) == (3, 2)                    # orphan side row remains
    assert sm._vector_scan_source() == "memories"   # external commit seen
    assert _forced_search(sm, "memories", "gamma topic three")  # no ghost
    # clean the orphan up the way the open-time sweep will, same handle:
    # local write -> re-probe -> fast path back on.
    _sql(sm, "DELETE FROM vec_side WHERE rowid NOT IN"
             " (SELECT rowid FROM memories)")
    assert _counts(sm) == (2, 2)
    assert sm._vector_scan_source() == "vec_side"


def test_external_insert_without_side_row_found_after_cached_verdict(sm, tmp_path):
    """s81 review, two connections: handle A scans (memo filled); handle B,
    a separate SQL-only connection, inserts a memory with an embedding but
    no side row; A scans again and must FIND the new row — the memoized
    verdict is busted by B's commit (data_version) and the count mismatch
    routes the scan to the main table — with results identical to the slow
    scan."""
    ids = _store3(sm)
    assert sm._vector_scan_source() == "vec_side"      # memo filled here
    q = _fake_vec("epsilon topic five")
    ext = sqlite3.connect(str(tmp_path / "memdio" / "index.db"))
    try:
        ext.execute("INSERT INTO memories(id,content,tags,flac_blob,embedding)"
                    " VALUES('extnew','epsilon topic five','t',x'00',?)",
                    (q.astype(np_mod.float32).tobytes(),))
        ext.commit()
    finally:
        ext.close()
    assert _counts(sm) == (3, 4)                      # side row missing
    assert sm._vector_scan_source() == "memories"     # external commit seen
    slow = {i for i, _ in _forced_scan(sm, "memories", q.tolist())}
    got = {m["id"] for m in sm._vector_scan(q.tolist(), 10)}
    assert "extnew" in got                            # fallback finds it
    assert got == slow                                # identical to slow scan
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side") # open sweep re-copies
    assert "extnew" in {i for i, _ in _forced_scan(sm2, "vec_side", q.tolist())}
    sm2.close()


def test_external_delete_highest_rowid_then_reinsert_demotes_memo(sm, tmp_path):
    """s81 review, two connections again: B deletes the HIGHEST-rowid
    memory (count mismatch demotes A's cached verdict even though the memo
    was never recomputed), then re-inserts a different memory under the
    SAME rowid (the classic F1 reuse). Counts match again, but the mem_id
    staleness term keeps A demoted, A's forced fast scan never serves the
    old vector, and the next open re-copies the row."""
    ids = _store3(sm)
    rid = sm._conn.execute("SELECT MAX(rowid) FROM memories").fetchone()[0]
    assert sm._vector_scan_source() == "vec_side"     # memo filled
    ext = sqlite3.connect(str(tmp_path / "memdio" / "index.db"))
    q2 = _fake_vec("zulu reused rowid")
    try:
        ext.execute("DELETE FROM memories WHERE rowid=?", (rid,))
        ext.commit()
        assert _counts(sm) == (3, 2)
        assert sm._vector_scan_source() == "memories"  # external orphan seen
        ext.execute("INSERT INTO memories(rowid,id,content,tags,flac_blob,"
                    "embedding) VALUES(?,?,?,?,x'00',?)",
                    (rid, "extreused", "zulu reused rowid", "t",
                     q2.astype(np_mod.float32).tobytes()))
        ext.commit()
    finally:
        ext.close()
    assert _counts(sm) == (3, 3)                      # counts match again...
    assert sm._vector_scan_source() == "memories"     # ...staleness demotes
    v = q2.tolist()
    assert "extreused" not in {i for i, _ in _forced_scan(sm, "vec_side", v)}
    assert "extreused" in {i for i, _ in _forced_scan(sm, "memories", v)}
    sm.close()
    sm2 = _reopen(tmp_path, expect_source="vec_side") # repaired on open
    same = sm2._conn.execute(
        "SELECT v.embedding = m.embedding FROM vec_side v"
        " JOIN memories m ON m.rowid = v.rowid WHERE m.id='extreused'"
    ).fetchone()[0]
    assert same == 1                                  # re-copied live vector
    sm2.close()
