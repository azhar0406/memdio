"""Ingest-time fact extraction: turn raw conversation sessions into atomic,
dated, self-contained facts about the user. Each fact becomes its own memory,
so multi-session aggregation ("how many X", "total Y") reduces to retrieving
and counting discrete facts instead of re-reading raw session dumps.
"""

import hashlib
import os
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:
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
    client: "OpenAI",
    model: str,
    session_text: str,
    session_date: str = "",
    provider: str = "openrouter",
    max_retries: int = 3,
    question_id: str | None = None,
    run_id: str | None = None,
    source_ordinal: int | None = None,
) -> list[str]:
    """Extract a list of atomic user facts from one session. Empty list on failure.

    When ``MEMDIO_EXTRACT_V4`` (the V4 bundle) is active, each API attempt is recorded
    to the telemetry file (see ``build_extract_record``/``write_extract_record``) with
    run_id, source ordinal and question id for provenance/latency/cost analysis.
    Telemetry capture never changes the returned facts.
    """
    telemetry = v4_bundle_enabled()
    telemetry_path = os.getenv(
        "MEMDIO_TELEMETRY_PATH", "benchmarks/results/extract_telemetry.jsonl"
    )
    v4 = os.getenv("MEMDIO_EXTRACT_V4_PROMPT") == "1"
    template = EXTRACT_PROMPT_V4 if v4 else EXTRACT_PROMPT
    prompt = template.format(date=session_date or "unknown", session=session_text)
    extract_max = int(os.getenv("MEMDIO_EXTRACT_MAX_TOKENS", "700"))
    retry_max = int(os.getenv(
        "MEMDIO_EXTRACT_RETRY_MAX_TOKENS", str(max(1400, extract_max * 2))
    ))
    start = time.time()
    last_resp = None
    for attempt in range(max_retries):
        try:
            if provider == "openai":
                resp = client.responses.create(model=model, input=prompt, max_output_tokens=extract_max)
                text = resp.output_text
                last_resp = resp
            else:
                resp = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0,
                    max_tokens=extract_max,
                )
                text = resp.choices[0].message.content
                last_resp = resp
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
            facts = _parse_facts(text)
            if telemetry:
                record = build_extract_record(
                    question_id, session_text, session_date, facts, last_resp,
                    provider, model, extract_max, retry_max, attempt,
                    run_id=run_id, source_ordinal=source_ordinal,
                )
                record["latency"] = round(time.time() - start, 3)
                write_extract_record(record, telemetry_path)
            return facts
        except EmptyResponseError:
            # A blank provider response is an infrastructure failure, not an
            # empty fact set. Surface it so the question is marked with an error.
            if telemetry and last_resp is not None:
                record = build_extract_record(
                    question_id, session_text, session_date, [], last_resp,
                    provider, model, extract_max, retry_max, attempt,
                    run_id=run_id, source_ordinal=source_ordinal,
                )
                record["error"] = "empty response"
                record["latency"] = round(time.time() - start, 3)
                write_extract_record(record, telemetry_path)
            raise
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2 ** (attempt + 1))
            else:
                print(f"  extract failed: {e}")
                if telemetry:
                    record = build_extract_record(
                        question_id, session_text, session_date, [], last_resp,
                        provider, model, extract_max, retry_max, attempt,
                        run_id=run_id, source_ordinal=source_ordinal,
                    )
                    record["error"] = f"{type(e).__name__}: {e}"
                    record["latency"] = round(time.time() - start, 3)
                    write_extract_record(record, telemetry_path)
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


def v4_bundle_enabled() -> bool:
    """True when the coordinated V4 bundle is active.

    ``MEMDIO_EXTRACT_V4`` is the single toggle that names the bundle (extraction
    provenance sidecar + extraction telemetry). Both ``ingest.py`` (sidecar) and
    ``extract.py`` (telemetry) defer to this helper so the bundle turns both on
    together, and with the flag unset the control path never writes a sidecar or
    telemetry file. Defined here so ingest.py can import it without a circular import.
    """
    return os.getenv("MEMDIO_EXTRACT_V4") == "1"


def extract_model() -> str:
    return os.getenv("MEMDIO_EXTRACT_MODEL", "google/gemini-2.5-flash")


def _prompt_hash(prompt: str) -> str:
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()


def build_extract_record(question_id, session_text, session_date, result,
                         response, provider, model, extract_max, retry_max, attempt,
                         run_id=None, source_ordinal=None):
    """Capture extraction telemetry for one attempt, per the V4 design §6.

    Records run_id, question_id, source_ordinal, session hash, prompt hash, model,
    provider, input chars, an approximate input token count (whitespace-split word
    count; a real tokenizer would be more exact), output tokens, parsed fact count,
    latency, error, truncation flags, and provider-specific fields (Responses
    `incomplete_details.reason`/`usage.output_tokens`; Chat
    `choices[0].finish_reason`/`usage.completion_tokens`). Missing usage is recorded as
    `truncated: None` ("unknown, not zero/not-truncated") — never assumed truncation.
    """
    record = {
        "run_id": run_id,
        "question_id": question_id,
        "source_ordinal": source_ordinal,
        "session_hash": hashlib.sha256(session_text.encode("utf-8")).hexdigest(),
        "session_date": session_date,
        "provider": provider,
        "model": model,
        "attempt": attempt,
        "extract_max_tokens": extract_max,
        "retry_max_tokens": retry_max,
        "input_chars": len(session_text),
        "input_tokens": len(session_text.split()),
        "parsed_facts": len(result) if result else 0,
        "error": None,
        "truncated": None,
        "cap_hit": False,
        "usage": {},
        "prompt_hash": _prompt_hash(
            f"{provider}:{model}:{session_date}:{session_text}"
        ),
    }

    # Truncation detection (design §6: only on explicit provider indication).
    if provider == "openai":
        details = getattr(response, "incomplete_details", None)
        reason = details.get("reason") if isinstance(details, dict) else getattr(details, "reason", None)
        status = getattr(response, "status", None)
        record["usage"]["output_tokens"] = _usage_field(response, "output_tokens")
        record["truncated"] = status == "incomplete" and reason == "max_output_tokens"
        record["cap_hit"] = record["truncated"]
        record["provider_detail"] = {"reason": reason, "status": status}
    else:
        choices = getattr(response, "choices", [None])
        finish = getattr(choices[0], "finish_reason", None) if choices else None
        record["usage"]["completion_tokens"] = _usage_field(response, "completion_tokens")
        record["truncated"] = finish == "length" if finish is not None else None
        record["cap_hit"] = bool(record["truncated"])
        record["provider_detail"] = {"finish_reason": finish}

    return record


def _usage_field(response, field):
    """Best-effort extraction of a usage count; None when the field is absent."""
    usage = getattr(response, "usage", None)
    if isinstance(usage, dict):
        return usage.get(field)
    return None


def write_extract_record(record, telemetry_path):
    """Append one extraction record to a JSONL telemetry file (opt-in)."""
    import json as _json
    line = _json.dumps(record, separators=(",", ":"))
    with open(telemetry_path, "a", encoding="utf-8") as handle:
        handle.write(line + "\n")
