import json

import pytest

from benchmarks.longmemeval import provenance, report, run


def test_provenance_records_models_flags_and_hashes_without_secrets(tmp_path, monkeypatch):
    (tmp_path / "longmemeval_s_cleaned.json").write_text("dataset")
    monkeypatch.setattr(provenance, "DATA_DIR", str(tmp_path))
    monkeypatch.setenv("OPENROUTER_API_KEY", "secret-value")
    monkeypatch.setenv("MEMDIO_RETRIEVAL_V4", "1")
    result = provenance.build_provenance("answer", "openrouter", "judge", 8, None, None, 42, ["multi-session"], [{"question_id": "one"}])
    assert result["judge_model"] == "judge"
    assert result["dataset_sha256"] and result["source_sha256"]["benchmarks/longmemeval/answer.py"]
    assert result["environment"]["MEMDIO_RETRIEVAL_V4"] == "1"
    assert "secret-value" not in json.dumps(result)
    assert "OPENROUTER_API_KEY" not in json.dumps(result)


def test_checkpoints_keep_provenance_and_reject_mismatched_resume(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "CHECKPOINTS_DIR", str(tmp_path))
    config = {"judge_model": "judge", "environment": {"MEMDIO_ROUTE": "1"}}
    run.save_checkpoint("id", "model", {"q": True}, [{"question_id": "q"}], config)
    assert run.load_checkpoint("id", "model", dict(config))[0] == {"q": True}
    with pytest.raises(ValueError, match="provenance differs"):
        run.load_checkpoint("id", "model", {"judge_model": "other"})
    assert run.load_checkpoint("id", "model")[0] == {"q": True}


def test_endpoint_sanitized_and_endpoint_change_blocks_resume(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "CHECKPOINTS_DIR", str(tmp_path))
    monkeypatch.setattr(provenance, "OPENAI_BASE_URL", "https://user:pass@api.example.com:8443/v1?token=secret#fragment")
    args = ("answer", "openai", "judge", 1, None, None, 42, None, [{"question_id": "q"}])
    first = provenance.build_provenance(*args)
    assert first["endpoint"] == "https://api.example.com:8443/v1"
    assert all(value not in json.dumps(first) for value in ("user:pass", "token=secret", "fragment"))
    run.save_checkpoint("id", "model", {"q": True}, [], first)
    monkeypatch.setattr(provenance, "OPENAI_BASE_URL", "https://another.example.com/v1")
    with pytest.raises(ValueError, match="provenance differs"):
        run.load_checkpoint("id", "model", provenance.build_provenance(*args))


def test_malformed_endpoint_is_not_recorded():
    assert provenance.sanitized_endpoint("https://user:password@host:bad/path?secret") is None


def test_legacy_checkpoint_is_marked_unverified_and_results_keep_provenance(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "CHECKPOINTS_DIR", str(tmp_path))
    monkeypatch.setattr(report, "RESULTS_DIR", str(tmp_path))
    run.save_checkpoint("id", "model", {"q": True}, [])
    config = {"judge_model": "judge"}
    run.load_checkpoint("id", "model", config)
    assert config["prior_checkpoint_unverified"] is True
    run.save_checkpoint("id", "model", {"q": True}, [], config)
    resumed = {"judge_model": "judge"}
    run.load_checkpoint("id", "model", resumed)
    assert resumed["prior_checkpoint_unverified"] is True
    path = report.save_results([], "id", "model", config)
    assert json.loads(open(path).read())["provenance"] == config
