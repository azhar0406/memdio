"""Empty provider responses must fail loudly, never score as wrong answers."""
from types import SimpleNamespace

import pytest

from benchmarks.longmemeval import answer, evaluate, extract


def test_generate_answer_raises_on_empty_response(monkeypatch):
    monkeypatch.setattr(answer.time, "sleep", lambda *_args: None)
    client = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(
                create=lambda **_kwargs: SimpleNamespace(
                    choices=[SimpleNamespace(message=SimpleNamespace(content=""))]
                )
            )
        )
    )
    with pytest.raises(RuntimeError, match="empty answer response"):
        answer.generate_answer(client, "model", "question", "context")


def test_judge_reports_error_on_empty_response(monkeypatch):
    monkeypatch.setattr(evaluate.time, "sleep", lambda *_args: None)
    client = SimpleNamespace(
        responses=SimpleNamespace(
            create=lambda **_kwargs: SimpleNamespace(
                output_text="",
                status="incomplete",
                incomplete_details=SimpleNamespace(reason="max_output_tokens"),
            )
        )
    )
    result = evaluate.evaluate_single(
        client,
        question_id="q1",
        question_type="multi-session",
        question="how many?",
        reference_answer="2",
        hypothesis="2",
        provider="openai",
        judge_model="judge",
    )
    assert result["label"] is None  # unscored, not a silent "incorrect"
    assert result["judge_raw"].startswith("ERROR:")
    assert "empty judge response" in result["judge_raw"]
    # Must be flagged as an explicit error, not a scored "incorrect".
    assert result.get("error", "").startswith("judge:")
    assert "empty judge response" in result["error"]


def test_extract_raises_on_empty_response():
    client = SimpleNamespace(
        responses=SimpleNamespace(
            create=lambda **_kwargs: SimpleNamespace(
                output_text="",
                status="incomplete",
                incomplete_details=SimpleNamespace(reason="max_output_tokens"),
            )
        )
    )
    with pytest.raises(extract.EmptyResponseError, match="empty extract response"):
        extract.extract_facts(client, "model", "session", provider="openai")


def test_report_excludes_empty_answer_error_from_accuracy(capsys):
    # An empty-answer result carries an `error` field; it must NOT drag accuracy
    # down as an incorrect answer — it is excluded and reported separately.
    from benchmarks.longmemeval.report import print_report

    results = [
        {"question_id": "ok1", "question_type": "multi-session",
         "is_abstention": False, "label": True},
        {"question_id": "ok2", "question_type": "multi-session",
         "is_abstention": False, "label": False},
        # empty answer -> pipeline error, not a scored no
        {"question_id": "empty1", "question_type": "multi-session",
         "is_abstention": False, "label": False,
         "error": "answer: empty answer response"},
    ]
    print_report(results)
    out = capsys.readouterr().out
    # 2 scored, 1 correct -> 50.0%, computed over the 2 scored only.
    assert "50.0%" in out
    assert "1" in out  # errors line present
    assert "excluded" in out
    assert "empty1" in out


def test_report_excludes_none_label_row_even_without_error_key(capsys):
    # Defense-in-depth: a judge-error row carries label=None. Even if the error
    # key were missing, a None label must not be summed as an incorrect answer.
    from benchmarks.longmemeval.report import print_report

    results = [
        {"question_id": "ok1", "question_type": "multi-session",
         "is_abstention": False, "label": True},
        {"question_id": "ok2", "question_type": "multi-session",
         "is_abstention": False, "label": False},
        # judge error: label=None, no explicit error key
        {"question_id": "judge_err", "question_type": "multi-session",
         "is_abstention": False, "label": None, "judge_raw": "ERROR: empty judge"},
    ]
    print_report(results)
    out = capsys.readouterr().out
    # 2 scored, 1 correct -> 50.0%; the None-label row is excluded.
    assert "50.0%" in out
    assert "judge_err" in out
    assert "excluded" in out


def test_report_all_error_rows_excluded_gives_zero_scored(capsys):
    from benchmarks.longmemeval.report import print_report

    results = [
        {"question_id": "e1", "question_type": "multi-session",
         "is_abstention": False, "label": False, "error": "judge: empty judge response"},
    ]
    print_report(results)
    out = capsys.readouterr().out
    assert "Overall accuracy" not in out  # nothing scored
    assert "Errors (excluded)" in out


def test_run_path_empty_answer_yields_error_not_incorrect(monkeypatch):
    # generate_answer raising on empty response must surface as an `error` row in
    # process_question, not a silent incorrect score.
    from benchmarks.longmemeval import run as run_mod

    class FakeStorage:
        def close(self):
            pass

    monkeypatch.setattr(run_mod, "extraction_enabled", lambda: False)
    monkeypatch.setattr(run_mod, "ingest_question",
                        lambda question, extractor=None: (FakeStorage(), "/tmp/x/q", False, None))
    monkeypatch.setattr(run_mod, "hybrid_search", lambda *a, **k: [])
    monkeypatch.setattr(run_mod, "format_context", lambda *a, **k: "ctx")
    monkeypatch.setattr(run_mod, "cleanup_bench_dirs", lambda *a, **k: None)

    def boom(*_a, **_k):
        raise RuntimeError("empty answer response")

    monkeypatch.setattr(run_mod, "generate_answer", boom)

    result = run_mod.process_question(
        question={"question_id": "q", "question_type": "multi-session",
                  "question": "how many?", "answer": "2",
                  "conversations": [], "question_date": ""},
        model="m",
        answer_client=None,
        judge_client=None,
        provider="openrouter",
        judge_model="j",
    )
    assert result.get("error")
    assert "empty answer response" in result["error"]
    # The exception type is included so operators can tell an empty provider
    # response from a code/config failure.
    assert result["error"].startswith("RuntimeError:")
    # Unscored error row: label=None (not False), consistent with the worker/
    # ingest error rows. It is excluded from accuracy by its `error` key.
    assert result.get("label") is None and result["error"]


def test_result_status_distinguishes_error_from_scored_failure():
    from benchmarks.longmemeval.run import result_status

    assert result_status({"label": True}) == "PASS"
    assert result_status({"label": False}) == "FAIL"
    assert result_status({"label": None, "error": "judge: nope"}) == "ERROR"
    assert result_status({"label": False, "error": "worker boom"}) == "ERROR"


def test_run_benchmark_checkpoints_after_each_question(monkeypatch, capsys):
    # Per-question checkpoints mean an interrupt mid-batch cannot discard
    # completed (paid) work; error rows must surface as ERROR, not FAIL.
    from benchmarks.longmemeval import run as run_mod

    questions = [
        {"question_id": "q1", "question_type": "multi-session", "question": "one?"},
        {"question_id": "q2", "question_type": "multi-session", "question": "two?"},
    ]
    checkpoints = []
    monkeypatch.setattr(run_mod, "load_dataset", lambda: questions)
    monkeypatch.setattr(run_mod, "load_checkpoint", lambda *args: ({}, []))
    monkeypatch.setattr(run_mod, "get_client", lambda *args: None)
    monkeypatch.setattr(run_mod, "get_judge_client", lambda *args: None)
    monkeypatch.setattr(run_mod, "save_results", lambda *args: None)
    monkeypatch.setattr(run_mod, "print_report", lambda *args, **kwargs: None)
    monkeypatch.setattr(
        run_mod, "save_checkpoint",
        lambda *args: checkpoints.append((len(args[2]), len(args[3]))),
    )

    def fake_process(question, *args, **kwargs):
        if question["question_id"] == "q2":
            return {"question_id": "q2", "question_type": "multi-session",
                    "label": None, "error": "judge: empty"}
        return {"question_id": "q1", "question_type": "multi-session", "label": True}

    monkeypatch.setattr(run_mod, "process_question", fake_process)
    run_mod.run_benchmark("fake", "run", workers=1)

    assert len(checkpoints) >= 2
    assert checkpoints[-1] == (2, 2)
    out = capsys.readouterr().out
    assert "PASS" in out and "ERROR" in out
    assert "q2 (multi-session) FAIL" not in out


def test_report_prints_non_abstention_and_error_breakdown(capsys):
    from benchmarks.longmemeval.report import print_report

    results = [
        {"question_id": "plain", "question_type": "multi-session",
         "is_abstention": False, "label": True},
        {"question_id": "abs", "question_type": "multi-session",
         "is_abstention": True, "label": False},
        {"question_id": "err", "question_type": "knowledge-update",
         "is_abstention": False, "label": None, "error": "judge: empty"},
    ]
    print_report(results)
    out = capsys.readouterr().out
    # Only the one non-abstention scored question counts -> 100.0%.
    assert "Non-abstention accuracy" in out and "100.0% (1)" in out
    assert "by type: knowledge-update 1" in out
