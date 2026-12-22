"""Opt-in preference-profile store and topic-matched injection.

This module exists because the earlier ``MEMDIO_PREF_V3`` experiment was a
net-zero intervention: it surfaced stored preferences, but also injected
off-topic preferences (e.g. a gin preference into a "recommend a show"
question).  The failure was topic matching, not flag propagation.  See
``benchmarks/analysis/v3_extraction_failure_analysis.md``.

Everything here is **opt-in** via ``MEMDIO_PREF_PROFILE=1``.  When the flag is
unset the benchmark ingest and answer paths must behave exactly as before.  The
profile is written to a sidecar JSON file rather than the memories table so it
cannot dilute ordinary retrieval.

Design goals:
- extract asserted *user* preferences only (ignore assistant advice/mentions);
- keep the original statement/date as evidence;
- at answer time, select only preferences sharing a specific content keyword
  with the question; when nothing matches, inject nothing so the answer falls
  back to the control path.
"""
from __future__ import annotations

import json
import os
import re

PROFILE_FILENAME = "preference_profile.json"
PROFILE_ENV = "MEMDIO_PREF_PROFILE"

# A user preference assertion.  Deliberately anchored on first-person phrasing
# so assistant recommendations ("you might like ...") are never stored.
# Zero or more stacked adverbs ("I really usually like", "I'm very much into").
_ADVERBS = (
    r"(?:(?:really|also|just|usually|always|quite|very|much|truly|honestly"
    r"|definitely|absolutely|actually)\s+)*"
)

_PREF_PATTERNS = re.compile(
    # Affirmative first-person preferences.
    rf"\bI(?:'m| am)?\s+{_ADVERBS}"
    r"(?:love|like|prefer|enjoy|adore|hate|dislike|can't stand|cannot stand)\b"
    # Common negated forms: "I don't like X", "I do not enjoy X", "I never eat X".
    rf"|\bI\s+{_ADVERBS}(?:don't|do not|never)\s+{_ADVERBS}"
    r"(?:like|enjoy|prefer|use|eat|drink|watch|listen to|go to)\b"
    # "I'm not a (big) fan (of)", "I am not into".
    rf"|\bI(?:'m| am)\s+{_ADVERBS}not\s+{_ADVERBS}"
    r"(?:a\s+(?:big\s+)?fan(?:\s+of)?|into)\b"
    r"|\bmy\s+favou?rite\b"
    rf"|\bI(?:'m| am)\s+{_ADVERBS}(?:a\s+big\s+)?fan\s+of\b"
    rf"|\bI(?:'m| am)\s+{_ADVERBS}into\b"
    rf"|\bI\s+{_ADVERBS}tend\s+to\b",
    re.IGNORECASE,
)

_NEGATIVE = re.compile(
    r"\b(?:hate|dislike|avoid|never)\b"
    r"|\b(?:can't|cannot)\s+stand\b"
    rf"|\b(?:don't|do\s+not)\s+{_ADVERBS}like\b"
    rf"|\bnot\s+{_ADVERBS}a\s+(?:big\s+)?fan\b"
    rf"|\bnot\s+{_ADVERBS}into\b",
    re.IGNORECASE,
)

_SENTENCE_SPLIT = re.compile(
    r"(?<=[.!?])\s+|\n+|\s+(?=(?:but|however|although|though|yet)\b)",
    re.IGNORECASE,
)

# Third-party framing: "my friend said ...", "she told me ...", "the article
# claims ...". Quoted speech is handled separately by position.
_THIRD_PARTY = re.compile(
    r"\b(?:he|she|they|friend|mom|mother|dad|father|boss|colleague|coworker"
    r"|partner|wife|husband|boyfriend|girlfriend|son|daughter|kid|child"
    r"|article|review|post|someone|somebody|people)\b"
    r"[^.!?]{0,50}\b(?:said|says|told|tells|asked|asks|thinks|thought|claims"
    r"|claimed|mentioned|mentions|recommended|recommends|suggested|suggests)\b",
    re.IGNORECASE,
)

# Question/advice words that carry no topic signal.  A preference must share at
# least one *specific* keyword with the question to be injected.  Treating
# "show"/"movie"/"recommend" as generic is what stops the 32260d93 regression
# (a gin preference being pulled into an entertainment recommendation).
_TOPIC_STOPWORDS = frozenset(
    """
    about above absolutely actually advice after again against all also although
    always and any are anymore around but definitely however honestly quite
    though truly usually yet
    adore avoid because been before being best better between big both can cannot
    could did didn't dislike do does doesn't doing don't down during each either
    else enjoy especially even ever every fan hate i'd i'll i'm i've isn't
    wasn't weren't likes not
    favorite favourite feel find first for from get give going good got great
    had has have having help her here hers him his how idea ideas if into is it
    its just know last least less like likely little look looking lot lots love
    made make many may maybe me might mine more most much must my need new next
    nice night now off often old on once one only or other our ours out over own
    pick place plan please prefer pretty put question quite rather really
    recommend recommendation recommendations right said same say see seem shall
    she should show shows since some something sometimes soon still suggest
    suggestion suggestions sure take tell than that the their theirs them then
    there these they thing things think this those though through time times to
    today tonight too try under until up upon us use used using very want was
    ways we week weekend well were what when where which while who whole why will
    with without would year years yet you your yours
    movie movies film films watch watching watch show series tv
    anything something nothing problem
    """.split()
)


def enabled() -> bool:
    """Whether the opt-in preference profile is enabled."""
    return os.getenv(PROFILE_ENV) == "1"


def _content_words(text: str, max_words: int = 12) -> list[str]:
    """Specific (non-stopword, length>3) lowercase words, deduped in order."""
    words = re.findall(r"[a-z][a-z'-]+", text.lower())
    seen: set[str] = set()
    out: list[str] = []
    for word in words:
        if len(word) < 3 or word in _TOPIC_STOPWORDS or word in seen:
            continue
        seen.add(word)
        out.append(word)
        if len(out) >= max_words:
            break
    return out


def _word_variants(word: str) -> set[str]:
    """Singular/plural variants, mirroring the FTS5 no-stemming workaround."""
    variants = {word}
    if word.endswith("ies") and len(word) > 4:
        variants.add(word[:-3] + "y")
    elif word.endswith("es") and len(word) > 4:
        variants.add(word[:-2])
        variants.add(word[:-1])
    elif word.endswith("s") and not word.endswith("ss"):
        variants.add(word[:-1])
    else:
        variants.add(word + "s")
    return variants


def _user_turns(session_text: str):
    """Yield user-authored turn text from a formatted session block.

    A user turn's content may itself contain newlines (``format_session`` only
    prefixes the first line).  Bare continuation lines are kept while the
    current role is ``user``.  Contiguous user lines are joined before yielding
    so a preference split across lines/turns ("I really like" / "Hendrick's
    gin") is still attributed to the same user statement.
    """
    block: list[str] = []
    role: str | None = None

    def _flush():
        if block:
            yield " ".join(block)
            block.clear()

    for line in session_text.splitlines():
        stripped = line.strip()
        lower = stripped.lower()
        if lower.startswith("user:"):
            if role != "user":
                yield from _flush()
            role = "user"
            block.append(stripped.split(":", 1)[1].strip())
        elif lower.startswith("assistant:"):
            yield from _flush()
            role = "assistant"
        elif lower.startswith("[date:"):
            yield from _flush()
            role = None
        elif role == "user" and stripped:
            block.append(stripped)
    yield from _flush()


def _inside_quotes(text: str, position: int) -> bool:
    """Whether ``position`` falls inside a double/smart quote span."""
    prefix = text[:position].replace("\u201c", '"').replace("\u201d", '"')
    return prefix.count('"') % 2 == 1


def _attributed_elsewhere(sentence: str, position: int) -> bool:
    """Whether the preference at ``position`` is quoted/third-party speech."""
    return _inside_quotes(sentence, position) or bool(
        _THIRD_PARTY.search(sentence[:position])
    )


def extract_preferences(
    session_text: str, date: str | None = None, source: int | None = None
) -> list[dict]:
    """Extract asserted user preferences from one formatted session.

    Returns dicts with ``text``, ``topics``, ``polarity``, ``date`` and
    ``source`` (the session ordinal).  Only first-person user statements are
    considered; assistant turns and date headers are ignored.
    """
    items: list[dict] = []
    for turn in _user_turns(session_text):
        for sentence in _SENTENCE_SPLIT.split(turn):
            sentence = re.sub(
                r"^(?:but|however|although|though|yet)\s+", "", sentence.strip(),
                flags=re.IGNORECASE,
            )
            match = _PREF_PATTERNS.search(sentence)
            if not sentence or not match:
                continue
            if _attributed_elsewhere(sentence, match.start()):
                continue
            topics = _content_words(sentence)
            if not topics:
                continue
            items.append(
                {
                    "text": sentence,
                    "topics": topics,
                    "polarity": "dislike" if _NEGATIVE.search(sentence) else "like",
                    "date": date,
                    "source": source,
                }
            )
    return items


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def dedupe(items: list[dict]) -> list[dict]:
    """Drop exact duplicate statements, keeping the earliest occurrence."""
    seen: set[str] = set()
    out: list[dict] = []
    for item in items:
        key = _normalize(item.get("text", ""))
        if not key or key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def _recency(item: dict, index: int) -> tuple:
    source = item.get("source")
    return (item.get("date") or "", -1 if source is None else source, index)


def _singular(word: str) -> str:
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith("s") and not word.endswith("ss") and len(word) > 3:
        return word[:-1]
    return word


def _topic_stems(item: dict) -> set[str]:
    return {_singular(word) for word in (item.get("topics") or [])}


def _conflicts(first: dict, second: dict) -> bool:
    """Whether two statements are about the same object with opposite polarity.

    A single shared broad word is not enough: "I love Italian food" and "I hate
    fast food" must both survive.  Require a subset relationship or high topic
    overlap (Jaccard >= 0.6) on singularized topics.
    """
    a = _topic_stems(first)
    b = _topic_stems(second)
    if not a or not b or not (a & b):
        return False
    if a <= b or b <= a:
        return True
    return len(a & b) / len(a | b) >= 0.6


def resolve_conflicts(items: list[dict]) -> list[dict]:
    """Drop older statements contradicted by a newer statement on the same topic.

    "I love gin" followed by "I don't like gin any more" should inject the later
    statement only. Statements conflict only when they concern the same object
    (see ``_conflicts``) and have opposite polarity; the newer wins. Distinct
    preferences that merely share a broad word are preserved.
    """
    kept: list[tuple[int, dict]] = []
    for index, item in enumerate(items):
        polarity = item.get("polarity")
        superseded = False
        drop: set[int] = set()
        for kept_index, (original_index, kept_item) in enumerate(kept):
            if kept_item.get("polarity") == polarity:
                continue
            if not _conflicts(item, kept_item):
                continue
            if _recency(item, index) >= _recency(kept_item, original_index):
                # Newer statement wins; remove *every* older conflicting item.
                drop.add(kept_index)
            else:
                # An already-kept newer statement supersedes this one.
                superseded = True
        if drop:
            kept = [row for i, row in enumerate(kept) if i not in drop]
        if not superseded:
            kept.append((index, item))
    return [item for _index, item in kept]


def save_profile(path: str, items: list[dict]) -> None:
    """Write the profile sidecar (atomic replace) if the flag is enabled."""
    if not enabled():
        return
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        json.dump(items, handle, ensure_ascii=False)
    os.replace(tmp, path)


def profile_path(db_dir: str) -> str:
    return os.path.join(db_dir, PROFILE_FILENAME)


def load_profile(db_dir: str) -> list[dict]:
    """Load a profile sidecar; missing/unreadable files yield an empty list."""
    path = profile_path(db_dir)
    if not enabled() or not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return []
    return data if isinstance(data, list) else []


def select_relevant(items: list[dict], question: str, max_items: int = 3) -> list[dict]:
    """Topic-match profile items against the question.

    The gate is intentionally strict: a preference is injected only if it
    shares at least one specific content keyword with the question.  Zero
    overlap returns ``[]`` so the caller leaves the control prompt unchanged.
    """
    q_topics = set(_content_words(question))
    if not q_topics:
        return []
    q_variants: set[str] = set()
    for word in q_topics:
        q_variants |= _word_variants(word)

    matched = []
    for item in items:
        item_topics = set(item.get("topics") or [])
        item_variants: set[str] = set()
        for word in item_topics:
            item_variants |= _word_variants(word)
        if q_variants & item_variants:
            matched.append(item)

    # Later contradictory statements supersede earlier ones on the same topic.
    matched = resolve_conflicts(matched)

    scored = []
    for order, item in enumerate(matched):
        item_topics = set(item.get("topics") or [])
        item_variants = set()
        for word in item_topics:
            item_variants |= _word_variants(word)
        overlap = q_variants & item_variants
        # More shared specific terms wins; break ties by item specificity and
        # then by original order (profile order is deterministic).
        scored.append(((len(overlap), len(item_topics)), -order, item))

    scored.sort(key=lambda row: (row[0], row[1]), reverse=True)
    return [item for _score, _order, item in scored[:max_items]]


def render(items: list[dict], max_chars: int = 1200) -> str:
    """Render matched preferences as a compact prompt block, or ''."""
    if not items:
        return ""
    lines = []
    used = 0
    for item in items:
        provenance = []
        if item.get("polarity"):
            provenance.append(f"polarity: {item['polarity']}")
        if item.get("date"):
            provenance.append(f"date: {item['date']}")
        if item.get("source") is not None:
            provenance.append(f"session: {item['source'] + 1}")
        label = "User statement"
        if provenance:
            label += f" ({'; '.join(provenance)})"
        line = f'- {label}: "{item.get("text", "")}"'
        if used + len(line) + 1 > max_chars:
            break
        lines.append(line)
        used += len(line) + 1
    return "\n".join(lines)
