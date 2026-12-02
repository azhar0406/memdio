from types import SimpleNamespace

from benchmarks.longmemeval import extract


def test_parse_facts_strips_prefixes_and_drops_none():
    text = """
    1. The user bought feed.
    - The user has three hens.
    *
    NONE

    """

    assert extract._parse_facts(text) == [
        "The user bought feed.",
        "The user has three hens.",
    ]


def test_parse_facts_returns_multiline_fact_block():
    text = """
    The user attended a farmers market on 2026-07-01.
    2. The user bought a 20-pound bag of layer feed.
    * The user built a Tamiya 1/48 Spitfire model kit.
    """

    assert extract._parse_facts(text) == [
        "The user attended a farmers market on 2026-07-01.",
        "The user bought a 20-pound bag of layer feed.",
        "The user built a Tamiya 1/48 Spitfire model kit.",
    ]


def test_extract_facts_returns_parsed_lines_from_fake_client():
    response = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content="1. The user bought feed.\n- The user owns three hens.\n"
                )
            )
        ]
    )
    client = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(create=lambda **_kwargs: response)
        )
    )

    facts = extract.extract_facts(
        client=client,
        model="fake-model",
        session_text="session",
        session_date="2026-07-05",
    )

    assert facts == ["The user bought feed.", "The user owns three hens."]


def test_extract_facts_returns_empty_list_when_client_keeps_failing(monkeypatch):
    attempts = {"count": 0}

    def fail_create(**_kwargs):
        attempts["count"] += 1
        raise RuntimeError("boom")

    client = SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(create=fail_create)
        )
    )
    monkeypatch.setattr(extract.time, "sleep", lambda _seconds: None)

    facts = extract.extract_facts(
        client=client,
        model="fake-model",
        session_text="session",
        max_retries=3,
    )

    assert facts == []
    assert attempts["count"] == 3


def test_extraction_enabled_reads_env(monkeypatch):
    monkeypatch.setenv("MEMDIO_EXTRACT", "1")
    assert extract.extraction_enabled() is True

    monkeypatch.setenv("MEMDIO_EXTRACT", "0")
    assert extract.extraction_enabled() is False


def test_extract_model_reads_env_with_default(monkeypatch):
    monkeypatch.delenv("MEMDIO_EXTRACT_MODEL", raising=False)
    assert extract.extract_model() == "google/gemini-2.5-flash"

    monkeypatch.setenv("MEMDIO_EXTRACT_MODEL", "custom/model")
    assert extract.extract_model() == "custom/model"


def test_v4_chat_retries_only_confirmed_truncation(monkeypatch):
    monkeypatch.setenv("MEMDIO_EXTRACT_V4_PROMPT", "1")
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        content = "Old fact.\npartial" if len(calls) == 1 else "New fact.\nAnother fact."
        reason = "length" if len(calls) == 1 else "stop"
        return SimpleNamespace(choices=[SimpleNamespace(
            message=SimpleNamespace(content=content), finish_reason=reason
        )])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    assert extract.extract_facts(client, "model", "session") == ["New fact.", "Another fact."]
    assert [c["max_tokens"] for c in calls] == [700, 1400]
    assert "incidental mentions" in calls[0]["messages"][0]["content"]


def test_v4_retry_failure_preserves_complete_original_lines(monkeypatch):
    monkeypatch.setenv("MEMDIO_EXTRACT_V4_PROMPT", "1")
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        if len(calls) == 2:
            raise RuntimeError("retry failed")
        return SimpleNamespace(choices=[SimpleNamespace(
            message=SimpleNamespace(content="Complete fact.\nIncomp"), finish_reason="length"
        )])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    assert extract.extract_facts(client, "model", "session") == ["Complete fact."]
    assert len(calls) == 2


def test_v4_responses_double_cap_drops_partial_line(monkeypatch):
    monkeypatch.setenv("MEMDIO_EXTRACT_V4_PROMPT", "1")
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(output_text="Complete.\nPartial", status="incomplete",
                               incomplete_details=SimpleNamespace(reason="max_output_tokens"))

    client = SimpleNamespace(responses=SimpleNamespace(create=create))
    assert extract.extract_facts(client, "model", "session", provider="openai") == ["Complete."]
    assert [c["max_output_tokens"] for c in calls] == [700, 1400]


def test_v4_gate_off_and_unknown_finish_do_not_retry(monkeypatch):
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="Fact."))])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    for flag in ("0", "1"):
        monkeypatch.setenv("MEMDIO_EXTRACT_V4_PROMPT", flag)
        assert extract.extract_facts(client, "model", "session") == ["Fact."]
    assert len(calls) == 2
    assert calls[0]["messages"][0]["content"] == extract.EXTRACT_PROMPT.format(
        date="unknown", session="session"
    )
    assert all(c["max_tokens"] == 700 for c in calls)


def test_extract_max_tokens_env_override(monkeypatch):
    monkeypatch.setenv("MEMDIO_EXTRACT_V4_PROMPT", "1")
    monkeypatch.setenv("MEMDIO_EXTRACT_MAX_TOKENS", "3000")
    calls = []
    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(choices=[SimpleNamespace(
            message=SimpleNamespace(content="Fact."), finish_reason="stop"
        )])
    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    assert extract.extract_facts(client, "model", "session") == ["Fact."]
    assert calls[0]["max_tokens"] == 3000
