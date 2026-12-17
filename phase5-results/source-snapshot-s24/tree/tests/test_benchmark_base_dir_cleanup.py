"""Tests for the temp base-dir cleanup in ingest_question / cleanup_bench_dirs.

Covers MINOR #3 (empty temp-root leak) on both the success and failure paths,
and the ownership guarantee (a caller-supplied base_dir is never removed).
"""
import os
import shutil
import tempfile
from types import SimpleNamespace

import pytest

from benchmarks.longmemeval import ingest


def _base_temp_dirs():
    temp = tempfile.gettempdir()
    return [d for d in os.listdir(temp) if d.startswith("memdio_bench_")]


def _fake_question():
    return {
        "question_id": "q1",
        "haystack_sessions": [[{"role": "user", "content": "hi"}]],
        "haystack_dates": ["2024-01-01"],
    }


def test_success_path_no_base_dir_leak(monkeypatch):
    # Auto-created base dir must be cleaned on the success path too (the common
    # 500-question case). Patch ingest's bound StorageManager so we exercise ingest
    # without touching a real DB.
    from benchmarks.longmemeval import ingest as ingest_mod

    monkeypatch.setattr(ingest_mod, "StorageManager", lambda base_path: SimpleNamespace(close=lambda: None, store=lambda *a, **k: None))
    monkeypatch.setenv("MEMDIO_PREF_PROFILE", "0")

    storage, db_dir, created, sidecar_path = ingest.ingest_question(_fake_question())
    assert created is True
    # Caller-side cleanup (what run.py's finally does).
    ingest.cleanup_bench_dirs(db_dir, created)
    assert _base_temp_dirs() == []
    # With the mocked storage (no _conn), there is nothing to provenance, so no
    # sidecar is written. The sidecar-with-real-db path is covered separately.
    assert sidecar_path is None


def test_caller_supplied_base_dir_preserved(monkeypatch, tmp_path):
    # A caller-supplied base_dir must NOT be removed, even on failure, and
    # created must report False so the caller never removes it. Create a real
    # directory first so the assertion is meaningful (not a hardcoded path that
    # is never created).
    from benchmarks.longmemeval import ingest as ingest_mod

    def boom(*_a, **_k):
        raise RuntimeError("boom")

    monkeypatch.setattr(ingest_mod, "StorageManager", boom)
    own = tmp_path / "my-own-bench"
    own.mkdir()
    with pytest.raises(RuntimeError):
        ingest.ingest_question(_fake_question(), base_dir=str(own))
    # The caller-supplied directory must still exist (ownership flag = False, so
    # neither ingest's failure path nor the caller removes it).
    assert own.exists()
    # No auto-created memdio_bench_* root was leaked by this call.
    assert _base_temp_dirs() == []


def test_failure_path_no_base_dir_leak(monkeypatch):
    # Auto-created base dir must be cleaned even when ingest fails, so a failed
    # question never leaves an orphaned temp root.
    # Monkeypatch ingest's own bound name (it imports StorageManager at module
    # load), not the source module's.
    from benchmarks.longmemeval import ingest as ingest_mod

    monkeypatch.setattr(ingest_mod, "StorageManager", lambda base_path: (_ for _ in ()).throw(RuntimeError("boom")))
    with pytest.raises(RuntimeError):
        ingest.ingest_question(_fake_question())
    assert _base_temp_dirs() == []


def test_cleanup_bench_dirs_does_not_remove_other_contents():
    # If the base dir still holds another question's db_dir, it is NOT removed
    # -- only when truly empty. Simulate a second question's subdir still present.
    temp = tempfile.mkdtemp(prefix="memdio_bench_")
    q1 = os.path.join(temp, "q1")
    q2 = os.path.join(temp, "q2")
    os.mkdir(q1)
    os.mkdir(q2)
    try:
        # Cleaning q1's dir leaves q2 behind -> base dir must survive.
        ingest.cleanup_bench_dirs(q1, True)
        assert os.path.exists(temp)
        assert os.path.exists(q2)
        assert not os.path.exists(q1)
    finally:
        # Remove only THIS base dir and its contents (never a parent like /tmp).
        shutil.rmtree(temp, ignore_errors=True)


def test_sidecar_maps_memory_ids_to_source_ordinal(tmp_path, monkeypatch):
    # With a real StorageManager on the auto-created path, the V4-sidecar (active
    # when MEMDIO_EXTRACT_V4 is set) records each stored memory id -> source session
    # ordinal + content hash, and leaks no raw content.
    import json

    monkeypatch.setenv("MEMDIO_EXTRACT_V4", "1")

    question = {
        "question_id": "q_sidecar",
        "haystack_sessions": [
            [{"role": "user", "content": "I bought a model kit last year"}],
            [{"role": "user", "content": "I also built a plane model"}],
        ],
        "haystack_dates": ["2023-01-01", "2023-06-01"],
    }
    storage, db_dir, created, sidecar_path = ingest.ingest_question(question)
    try:
        assert created is True
        assert sidecar_path and os.path.exists(sidecar_path)
        with open(sidecar_path) as handle:
            sidecar = json.load(handle)
        ids = {row["id"] for row in sidecar}
        # Two sessions -> at least two distinct stored memories.
        assert len(ids) >= 2
        # Every row maps to a valid source ordinal in range.
        for row in sidecar:
            assert row["source_ordinal"] in (0, 1)
            assert row["content_hash"]  # sha256 hexdigest, never the raw content
            assert "content" not in row and "id" in row
        # The first session's ordinal (0) is represented.
        assert any(row["source_ordinal"] == 0 for row in sidecar)
    finally:
        ingest.cleanup_bench_dirs(db_dir, created)


def test_sidecar_gate_off_writes_no_sidecar(tmp_path, monkeypatch):
    # Gate-off parity: with MEMDIO_EXTRACT_V4 unset (the control path), ingest must
    # not write any sidecar file. This is the acceptance criterion the sidecar was
    # gated to satisfy.
    monkeypatch.delenv("MEMDIO_EXTRACT_V4", raising=False)

    question = {
        "question_id": "q_control",
        "haystack_sessions": [
            [{"role": "user", "content": "I own a coffee machine"}],
        ],
        "haystack_dates": ["2024-01-01"],
    }
    storage, db_dir, created, sidecar_path = ingest.ingest_question(question)
    try:
        assert sidecar_path is None
        # No sidecar file exists next to the DB.
        assert not os.path.exists(os.path.join(db_dir, "_v4_sidecar.json"))
    finally:
        ingest.cleanup_bench_dirs(db_dir, created)
