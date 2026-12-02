# Preference profile — opt-in implementation note

Status: **implemented, unit-tested, NOT benchmark-validated.** The flag is off by
default and no accuracy claim is made. Do not cite this as an improvement.

## Why this exists

`MEMDIO_PREF_V3` was a net-zero intervention on the full 30-question preference
set (15/30 control, 15/30 A/A repeat, 15/30 variant; 12/30 flips vs a 2/30 A/A
floor). The diagnosis in
[`v3_extraction_failure_analysis.md`](v3_extraction_failure_analysis.md) is
**topic matching**, not flag propagation: a gin preference was injected into an
entertainment recommendation (`32260d93`), and the on-topic preference for
`d6233ab6` was never extracted. That lever is CLOSED. This work is a different,
narrower mechanism; it does not reopen or validate PREF_V3.

## What changed

- `memdio/core/preference.py` — new opt-in module:
  - first-person user-preference extraction (assistant turns ignored),
  - common negated forms (`I don't like`, `I do not enjoy`, `I never eat`,
    `I'm not a (big) fan (of)`, `I'm not into`) captured with negative
    polarity, including stacked adverbs ("I'm not really very into ..."),
  - quoted speech and third-party framing (`my friend said "..."`,
    `she told me ...`) ignored rather than attributed to the user,
  - contrastive clauses split so "I love X, but I hate Y" yields two
    preferences with the correct polarity,
  - contiguous user turns and bare continuation lines joined before sentence
    splitting so an embedded-newline preference is still attributed,
  - later contradictory statements supersede *all* older statements about the
    same object (subset or high topic overlap), so no conflicting pair is left
    injected together, while distinct preferences that merely share a broad
    word both survive,
  - sidecar JSON profile (`preference_profile.json`) written at ingest,
  - strict topic gate that injects only preferences sharing a specific content
    keyword with the question (singular/plural aware),
  - neutral quoted rendering with polarity, date, and 1-based source-session
    provenance (`User statement (...): "..."`), not an asserted "Likes" label.
- `benchmarks/longmemeval/ingest.py` — when `MEMDIO_PREF_PROFILE=1`, extract
  preferences from user turns and write the sidecar. The memories table and
  retrieval pool are untouched.
- `benchmarks/longmemeval/run.py` — when the flag is on and the question
  classifies as `preference`, load the sidecar and inject only topic-matched
  items. No match → no profile → control behavior.
- `benchmarks/longmemeval/answer.py` — `PREFERENCE_PROFILE_PROMPT` is used only
  when a matched profile is present and `MEMDIO_PROMPT_V2=1`. The original
  `PREFERENCE_PROMPT` and every non-preference route are byte-identical.
- `tests/test_preference.py` — 28 tests covering extraction, affirmative and
  negated polarity (including `not a big fan`/`not into` and stacked adverbs),
  quoted/third-party rejection, contrastive clauses, multiline and
  embedded-newline attribution, dedupe, safe conflict resolution (including
  removal of all older conflicts), off-topic rejection (`32260d93` shape),
  on-topic retention, neutral provenance rendering, flag gating, ingest
  sidecar, and prompt selection.

## Opt-in boundary

`MEMDIO_PREF_PROFILE=1` enables both ingest-side extraction and answer-side
injection. With the flag unset or `0`:

- no sidecar is written,
- no profile is loaded,
- `generate_answer(..., preference_profile=None)` renders the same prompt bytes
  as before.

## Known limitations

1. **No benchmark result.** This has not been run at n=30 or n=500. Unit tests
   only prove the mechanics; they cannot establish an accuracy gain.
2. **Requires `MEMDIO_PROMPT_V2=1`.** The profile prompt is a preference-route
   variant. If V2 routing is off, the profile is ignored.
3. **Regex extraction.** English first-person phrasing only; the negation and
   stacked-adverb lists are finite, so uncommon phrasings and nuanced/implied
   preferences can be missed. A bare polarity statement with no object
   ("I'm not a big fan.") is dropped because it has no topic to inject. That is
   the same class of extraction miss that hurt `d6233ab6`.
4. **Quoted/third-party detection is heuristic.** Only double/smart quotes are
   treated as quotations, and the third-party cue list is finite. Indirect
   paraphrase ("a friend once raved about gin") can still be misattributed.
5. **Multiline attribution is partial.** Contiguous user turns and bare
   continuation lines are joined, but an assistant turn or date header in the
   middle of a statement still breaks attribution. Joining also merges separate
   consecutive user statements into one sentence, which can distort polarity if
   they contain no punctuation or contrastive conjunction.
6. **Conflict resolution is heuristic.** Later-by-date/source wins only when
   statements concern the same object. Mixed polarity inside one clause without
   a contrastive conjunction ("I love X and hate Y") is not split, and negation
   scope inside a long sentence is not parsed.
7. **Conservative topic gate.** A preference with no specific keyword overlap is
   dropped. This trades recall for avoiding cross-topic contamination; it may
   leave easy wins on the table.
8. **Sidecar only.** The profile is not part of production `remember()` or the
   general memory API; it is benchmark-scoped until validated.
9. **Shared-file coordination.** Changes touch `ingest.py`, `run.py`, and
   `answer.py`, which the multi-session work may also edit. Re-run the full
   suite after merging both branches.
