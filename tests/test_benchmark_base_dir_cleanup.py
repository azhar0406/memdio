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

    storage, db_dir, created = ingest.ingest_question(_fake_question())
    assert created is True
    # Caller-side cleanup (what run.py's finally does).
    ingest.cleanup_bench_dirs(db_dir, created)
    assert _base_temp_dirs() == []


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
