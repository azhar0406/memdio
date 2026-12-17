"""Tests for the opt-in preference profile store and topic gate."""
import os

import pytest

from benchmarks.longmemeval import answer, ingest
from memdio.core import preference


SESSION = """[Date: 2024-03-02]
user: I love Hendrick's gin and cucumber-forward cocktails. My favorite bar is in SoHo.
assistant: You might like vodka sodas or a whiskey sour.
user: I hate crowded places, so I avoid Friday nights.
"""


def test_extract_preferences_uses_user_turns_only():
    items = preference.extract_preferences(SESSION, date="2024-03-02", source=0)
    text = " ".join(i["text"] for i in items)
    assert "Hendrick" in text
    assert "crowded places" in text
    # Assistant suggestions are not asserted user preferences.
    assert "vodka" not in text


def test_extract_marks_negative_polarity():
    items = preference.extract_preferences(SESSION, date="2024-03-02")
    negatives = [i for i in items if i["polarity"] == "dislike"]
    assert len(negatives) == 1
    assert "crowded places" in negatives[0]["text"]


def test_dedupe_drops_repeated_statements():
    items = [
        {"text": "I love gin."},
        {"text": "I  love   gin."},
        {"text": "I hate crowds."},
    ]
    assert [i["text"] for i in preference.dedupe(items)] == [
        "I love gin.",
        "I hate crowds.",
    ]


def test_select_relevant_filters_off_topic_preference():
    items = preference.extract_preferences(SESSION, date="2024-03-02")
    # Regression for 32260d93: a gin preference must not leak into an
    # entertainment question.
    matched = preference.select_relevant(
        items, "Can you recommend a show or movie for tonight?"
    )
    assert matched == []


def test_select_relevant_keeps_on_topic_preference():
    items = preference.extract_preferences(SESSION, date="2024-03-02")
    matched = preference.select_relevant(
        items, "Can you recommend a cocktail for a get-together?"
    )
    assert matched
    assert "Hendrick" in matched[0]["text"]


def test_select_relevant_no_overlap_returns_empty():
    items = [{"text": "I love gin.", "topics": ["gin"], "polarity": "like"}]
    assert preference.select_relevant(items, "What should I read next?") == []


def test_extract_common_negated_preferences():
    text = (
        "user: I don't like horror movies.\n"
        "user: I'm not a fan of loud music.\n"
        "user: I never eat fast food.\n"
        "assistant: I don't like giving generic advice.\n"
    )
    items = preference.extract_preferences(text, date="2024-03-02")
    statements = " ".join(i["text"] for i in items)
    assert "horror" in statements
    assert "loud music" in statements
    assert "fast food" in statements
    assert "generic advice" not in statements
    assert all(i["polarity"] == "dislike" for i in items)


@pytest.mark.parametrize(
    "statement",
    [
        "I'm not a big fan of horror movies.",
        "I am not into loud music.",
        "I'm not a big fan of loud music.",
        "I am not really very into loud music.",
    ],
)
def test_extract_negative_fan_and_into_forms(statement):
    items = preference.extract_preferences(f"user: {statement}", date="2024-03-02")
    assert len(items) == 1
    assert items[0]["polarity"] == "dislike"


def test_extract_stacked_adverbs():
    text = (
        "user: I really usually like gin.\n"
        "user: I don't really very much like whiskey.\n"
    )
    items = preference.extract_preferences(text, date="2024-03-02")
    assert [i["polarity"] for i in items] == ["like", "dislike"]
    assert "gin" in items[0]["topics"]
    assert "whiskey" in items[1]["topics"]


def test_conflict_resolution_removes_all_older_conflicts():
    items = [
        {"text": "I love gin.", "topics": ["gin"], "polarity": "like",
         "date": "2024-01-01", "source": 0},
        {"text": "I really like gin cocktails.", "topics": ["gin", "cocktails"],
         "polarity": "like", "date": "2024-02-01", "source": 1},
        {"text": "I enjoy gin a lot.", "topics": ["gin"], "polarity": "like",
         "date": "2024-03-01", "source": 2},
        {"text": "I don't like gin any more.", "topics": ["gin"],
         "polarity": "dislike", "date": "2024-04-01", "source": 3},
    ]
    resolved = preference.resolve_conflicts(items)
    assert len(resolved) == 1
    assert resolved[0]["polarity"] == "dislike"


def test_extract_splits_contrastive_clauses():
    items = preference.extract_preferences(
        "user: I love Italian food, but I hate fast food.", date="2024-03-02"
    )
    assert len(items) == 2
    assert "Italian" in items[0]["text"] and items[0]["polarity"] == "like"
    assert "fast food" in items[1]["text"] and items[1]["polarity"] == "dislike"


def test_extract_joins_multiline_user_statement():
    text = (
        "user: I really like\n"
        "user: Hendrick's gin.\n"
        "assistant: Noted.\n"
    )
    items = preference.extract_preferences(text, date="2024-03-02")
    assert [i["text"] for i in items] == ["I really like Hendrick's gin."]


def test_extract_ignores_quoted_and_third_party_speech():
    text = (
        'user: My friend said "I love gin."\n'
        "user: She told me I love whiskey.\n"
        "user: I love gin.\n"
    )
    items = preference.extract_preferences(text, date="2024-03-02")
    assert [i["text"] for i in items] == ["I love gin."]


def test_extract_keeps_embedded_newline_in_user_turn():
    text = (
        "user: I really like\n"
        "Hendrick's gin.\n"
        "assistant: Noted.\n"
    )
    items = preference.extract_preferences(text, date="2024-03-02")
    assert [i["text"] for i in items] == ["I really like Hendrick's gin."]


def test_conflict_resolution_keeps_distinct_preferences_sharing_broad_topic():
    items = [
        {
            "text": "I love Italian food.",
            "topics": ["italian", "food"],
            "polarity": "like",
            "date": "2024-01-01",
            "source": 0,
        },
        {
            "text": "I hate fast food.",
            "topics": ["fast", "food"],
            "polarity": "dislike",
            "date": "2024-02-01",
            "source": 1,
        },
    ]
    assert len(preference.resolve_conflicts(items)) == 2


def test_conflict_resolution_matches_plural_topics():
    items = [
        {
            "text": "I love gin cocktails.",
            "topics": ["gin", "cocktails"],
            "polarity": "like",
            "date": "2024-01-01",
            "source": 0,
        },
        {
            "text": "I don't like gin cocktail.",
            "topics": ["gin", "cocktail"],
            "polarity": "dislike",
            "date": "2024-02-01",
            "source": 1,
        },
    ]
    resolved = preference.resolve_conflicts(items)
    assert len(resolved) == 1
    assert resolved[0]["polarity"] == "dislike"


def test_conflicting_preference_resolves_to_later_statement():
    items = [
        {
            "text": "I love gin.",
            "topics": ["gin"],
            "polarity": "like",
            "date": "2024-01-01",
            "source": 0,
        },
        {
            "text": "I don't like gin any more.",
            "topics": ["gin"],
            "polarity": "dislike",
            "date": "2024-05-01",
            "source": 4,
        },
    ]
    resolved = preference.select_relevant(items, "Recommend a gin cocktail")
    assert len(resolved) == 1
    assert resolved[0]["polarity"] == "dislike"


def test_render_uses_neutral_framing_and_provenance():
    text = preference.render(
        [
            {
                "text": "I love gin.",
                "topics": ["gin"],
                "polarity": "like",
                "date": "2024-03-02",
                "source": 2,
            },
            {
                "text": "I hate crowds.",
                "topics": ["crowds"],
                "polarity": "dislike",
            },
        ]
    )
    assert (
        'User statement (polarity: like; date: 2024-03-02; session: 3): "I love gin."'
        in text
    )
    assert 'User statement (polarity: dislike): "I hate crowds."' in text


def test_save_and_load_requires_flag(monkeypatch, tmp_path):
    path = preference.profile_path(str(tmp_path))
    items = [{"text": "I love gin.", "topics": ["gin"], "polarity": "like"}]

    monkeypatch.delenv("MEMDIO_PREF_PROFILE", raising=False)
    preference.save_profile(path, items)
    assert not os.path.exists(path)
    assert preference.load_profile(str(tmp_path)) == []

    monkeypatch.setenv("MEMDIO_PREF_PROFILE", "1")
    preference.save_profile(path, items)
    assert preference.load_profile(str(tmp_path)) == items


def _fake_question():
    return {
        "question_id": "q1",
        "haystack_sessions": [
            [
                {"role": "user", "content": "I love Hendrick's gin."},
                {"role": "assistant", "content": "You might like vodka."},
            ]
        ],
        "haystack_dates": ["2024-03-02"],
    }


def _install_fake_storage(monkeypatch):
    class FakeStorage:
        def __init__(self, base_path=None):
            os.makedirs(base_path, exist_ok=True)

        def store(self, *args, **kwargs):
            return "mem"

    monkeypatch.setattr(ingest, "StorageManager", FakeStorage)


def test_ingest_writes_preference_sidecar_only_when_enabled(monkeypatch, tmp_path):
    _install_fake_storage(monkeypatch)

    monkeypatch.delenv("MEMDIO_PREF_PROFILE", raising=False)
    _storage, db_dir, _created, _sidecar = ingest.ingest_question(_fake_question(), base_dir=str(tmp_path / "off"))
    assert not os.path.exists(preference.profile_path(db_dir))

    monkeypatch.setenv("MEMDIO_PREF_PROFILE", "1")
    _storage, db_dir, _created, _sidecar = ingest.ingest_question(_fake_question(), base_dir=str(tmp_path / "on"))
    items = preference.load_profile(db_dir)
    assert [i["text"] for i in items] == ["I love Hendrick's gin."]
    assert items[0]["date"] == "2024-03-02"


def test_answer_prompt_uses_profile_only_for_preference_questions(monkeypatch):
    monkeypatch.setenv("MEMDIO_PROMPT_V2", "1")

    prompt, _ = answer._build_answer_prompt(
        "Can you recommend a cocktail?",
        "context",
        preference_profile="- Likes: gin",
    )
    assert "## User Preference Profile" in prompt
    assert "- Likes: gin" in prompt

    off_topic, _ = answer._build_answer_prompt(
        "How many kits did I build?",
        "context",
        preference_profile="- Likes: gin",
    )
    assert "## User Preference Profile" not in off_topic
    assert off_topic == answer.AGGREGATION_PROMPT.format(
        context="context",
        question="How many kits did I build?",
        question_date="",
    )


def test_answer_prompt_is_unchanged_without_profile(monkeypatch):
    monkeypatch.setenv("MEMDIO_PROMPT_V2", "1")
    prompt, _ = answer._build_answer_prompt(
        "Can you recommend a cocktail?", "context"
    )
    assert prompt == answer.PREFERENCE_PROMPT.format(
        context="context", question="Can you recommend a cocktail?", question_date=""
    )


@pytest.mark.parametrize("flag, expected", [(None, False), ("0", False), ("1", True)])
def test_enabled_reads_flag(monkeypatch, flag, expected):
    if flag is None:
        monkeypatch.delenv("MEMDIO_PREF_PROFILE", raising=False)
    else:
        monkeypatch.setenv("MEMDIO_PREF_PROFILE", flag)
    assert preference.enabled() is expected
