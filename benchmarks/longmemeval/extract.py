"""Ingest-time fact extraction: turn raw conversation sessions into atomic,
dated, self-contained facts about the user. Each fact becomes its own memory,
so multi-session aggregation ("how many X", "total Y") reduces to retrieving
and counting discrete facts instead of re-reading raw session dumps.
"""

import os
import time

from openai import OpenAI


class EmptyResponseError(RuntimeError):
    """Provider returned no text; never treat this as a valid extraction."""


EXTRACT_PROMPT = """Extract atomic FACTS about the USER from the conversation below.

Rules:
- Output one fact per line. No numbering, no bullets, no preamble.
- Each fact must be self-contained (name the subject) and specific.
- Record CONCRETE, durable facts about the USER: things done, bought, owned, attended,
  decided, or firmly preferred — with quantities/weights/prices/dates and named items
  (e.g. "The user bought a 20-pound bag of layer feed", "The user built a Tamiya 1/48
  Spitfire model kit"). Preserve the specifics needed to later count or total them.
- ALSO record specific, notable things the ASSISTANT told or recommended to the user
  (named recommendations, resources, concrete advice, or direct answers) — e.g.
  "The assistant recommended the book 'Matthew for Everyone' by N.T. Wright".
- IGNORE vague intentions/interest ("looking for ideas", "is interested in") and
  generic filler.
- Keep any date in the fact text.
- If the conversation contains no durable facts, output the single word: NONE

Conversation date: {date}

Conversation:
{session}

Facts (one per line):"""

# Experimental: keep the champion prompt unchanged unless V4 is explicitly enabled.
EXTRACT_PROMPT_V4 = EXTRACT_PROMPT.replace(
    "- Keep any date in the fact text.",
    """- Preserve incidental mentions when the user explicitly used, acquired, built,
  visited, or completed a named thing, even when it is not the main topic. Emit
  one concise fact per distinct evidenced event or state, including any supported
  category, name, quantity, action, status, and stated date. Distinguish a current
  total from a later addition; do not invent a new total or resolve relative dates.
  Preserve uncertainty and distinguish recommendations, considerations, existing
  ownership, and actual acquisitions. A brand mention alone does not imply use.
  Collapse paraphrases of the same event, but keep explicitly separate events.
  Do not emit synonym-only facts or facts about every named entity. Prioritize
  explicit totals, updates, and actual user events over assistant advice when the
  output budget is tight. Use only evidence from the conversation.
- Keep any date in the fact text.""",
)


def _v4_truncated(resp, provider: str) -> bool:
    """Only retry on an explicit provider indication, not missing usage data."""
    if provider == "openai":
        details = getattr(resp, "incomplete_details", None)
        reason = details.get("reason") if isinstance(details, dict) else getattr(details, "reason", None)
        return getattr(resp, "status", None) == "incomplete" and reason == "max_output_tokens"
    return getattr(resp.choices[0], "finish_reason", None) == "length"


def _v4_complete_lines(text: str) -> str:
    """Discard the possibly incomplete final line of a capped response."""
    if not text or text.endswith("\n"):
        return text or ""
    return text.rpartition("\n")[0]


def extract_facts(
    client: OpenAI,
    model: str,
    session_text: str,
    session_date: str = "",
    provider: str = "openrouter",
    max_retries: int = 3,
) -> list[str]:
    """Extract a list of atomic user facts from one session. Empty list on failure."""
    v4 = os.getenv("MEMDIO_EXTRACT_V4_PROMPT") == "1"
    template = EXTRACT_PROMPT_V4 if v4 else EXTRACT_PROMPT
    prompt = template.format(date=session_date or "unknown", session=session_text)
    extract_max = int(os.getenv("MEMDIO_EXTRACT_MAX_TOKENS", "700"))
    retry_max = int(os.getenv(
        "MEMDIO_EXTRACT_RETRY_MAX_TOKENS", str(max(1400, extract_max * 2))
    ))
    for attempt in range(max_retries):
        try:
            if provider == "openai":
                resp = client.responses.create(model=model, input=prompt, max_output_tokens=extract_max)
                text = resp.output_text
            else:
                resp = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0,
                    max_tokens=extract_max,
                )
                text = resp.choices[0].message.content
            if text is None or not str(text).strip():
                details = getattr(resp, "incomplete_details", None)
                reason = getattr(details, "reason", None)
                raise EmptyResponseError(
                    f"empty extract response (status={getattr(resp, 'status', None)}, "
                    f"reason={reason}, max_tokens={extract_max})"
                )
            if v4 and _v4_truncated(resp, provider):
                # One bounded retry replaces, rather than appends to, the first
                # response. If it fails, retain complete lines from the first.
                fallback = _v4_complete_lines(text)
                try:
                    if provider == "openai":
                        retry = client.responses.create(model=model, input=prompt, max_output_tokens=retry_max)
                        text = retry.output_text
                    else:
                        retry = client.chat.completions.create(
                            model=model, messages=[{"role": "user", "content": prompt}],
                            temperature=0, max_tokens=retry_max,
                        )
                        text = retry.choices[0].message.content
                    if text is None or not str(text).strip():
                        text = fallback
                    elif _v4_truncated(retry, provider):
                        text = _v4_complete_lines(text)
                except Exception:
                    text = fallback
            return _parse_facts(text)
        except EmptyResponseError:
            # A blank provider response is an infrastructure failure, not an
            # empty fact set. Surface it so the question is marked with an error.
            raise
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2 ** (attempt + 1))
            else:
                print(f"  extract failed: {e}")
                return []
    return []


def _parse_facts(text: str) -> list[str]:
    if not text:
        return []
    facts = []
    for line in text.splitlines():
        line = line.strip().lstrip("-*0123456789. ").strip()
        if not line or line.upper() == "NONE":
            continue
        facts.append(line)
    return facts


def extraction_enabled() -> bool:
    return os.getenv("MEMDIO_EXTRACT") == "1"


def extract_model() -> str:
    return os.getenv("MEMDIO_EXTRACT_MODEL", "google/gemini-2.5-flash")
