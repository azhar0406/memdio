# Local matched pilot — 2026-11-30 (NOT DECISIVE)

Status: **pilot only. No accuracy claim. Do not use for PASS/FAIL acceptance.**

## Why this run

The user directed a local validation instead of SSH on the deprecated benchmark
server. The designed V4 A/A/B treatment (`MEMDIO_EXTRACT_V4=1`) is **not
implemented**, so the pilot could not run the designed B arm. Two implemented
partial experiments were run instead, each against the same-day A/A controls:

- `BX` = `MEMDIO_EXTRACT_V4_PROMPT=1` (extraction prompt, closest implemented
  MS lever)
- `BR` = `MEMDIO_RETRIEVAL_V4=1` (retrieval-only protected RRF; explicitly not
  part of the V4 bundle)

## Provenance

| Item | Value |
|---|---|
| Host | local `Azhars-MacBook-Pro.local`, macOS 27.2.1, Python 3.14.6 |
| Date (UTC) | 2026-11-30T10:58Z |
| Dataset | `benchmarks/data/longmemeval_s_cleaned.json`, 500 records (133 multi-session) |
| Dataset sha256 | `d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442` |
| Subset | first 8 multi-session records in dataset order (`0a995998`, `3a704032`, `6d550036`, `aae3761f`, `b5ef892d`, `e831120c`, `gpt4_59c863d7`, `gpt4_d84a3211`) |
| Answer model | `openai/gpt-4o` (OpenRouter) |
| Judge model | `openai/gpt-4o` (explicit override; official prompts) |
| Extractor | `google/gemini-2.5-flash` |
| Workers | 8 |
| Run IDs | `w2loc_ms_a1_20261130a`, `w2loc_ms_a2_20261130a`, `w2loc_ms_bx_20261130a`, `w2loc_ms_br_20261130a` |
| Smoke run | `w2loc_ms_smoke_20261130a` (1 question, excluded from comparison) |

File sha256 at run time:

- `memdio/core/retrieval_v4.py` `0ae52f991121e42135a072f8dfc65fbc022c580f1ca3b6a86261bb4c64d929a0`
- `benchmarks/longmemeval/search.py` `291ad9e4a04b8e6cfcca9375958135d47e27a989edc273d926a386141590c3b4`
- `benchmarks/longmemeval/extract.py` `b5577bba39049c440241b1a2716060939a99b359c67a6b6210233a6368d62eb5`
- `benchmarks/longmemeval/run.py` `2f70daa1b984babb412368b913d52ecdc05a1611540105d8873cc85bc9302c1f`

## Champion environment (all arms)

```sh
MEMDIO_EXTRACT=1 MEMDIO_EXTRACT_MODEL=google/gemini-2.5-flash
MEMDIO_ROUTE=1 MEMDIO_TOPK=20 MEMDIO_MEMCHARS=4000 MEMDIO_RERANK=0
MEMDIO_PROMPT_V2=1 MEMDIO_EXHAUSTIVE=1 MEMDIO_MULTIWINDOW=1 MEMDIO_QUERYEXPAND=1
# unset V3/V4/PREF flags except the arm's treatment
```

## Results (n=8, row labels are PASS/FAIL per question)

| Question | A1 | A2 | BX extract | BR retrieval |
|---|---|---|---|---|
| `0a995998` | F | F | F | F |
| `3a704032` | P | F | F | F |
| `6d550036` | F | F | F | F |
| `aae3761f` | P | P | P | F |
| `b5ef892d` | P | P | P | P |
| `e831120c` | P | P | P | P |
| `gpt4_59c863d7` | F | F | P | F |
| `gpt4_d84a3211` | F | F | F | P |
| **Passes** | **4/8 (50.0%)** | **3/8 (37.5%)** | **4/8 (50.0%)** | **3/8 (37.5%)** |

Flip counts:

- A1 vs A2: **1/8** (`3a704032`) → **A/A floor = 12.5pp**
- A1 vs BX: 2/8; A2 vs BX: 1/8 (at the A/A floor)
- A1 vs BR: 3/8; A2 vs BR: 2/8

## Gate assessment

**INCONCLUSIVE — the A/A spread is 12.5pp, above the 5pp instability threshold.**
At n=8 one question is 12.5pp, so this subset cannot resolve the 8pp MS gate.
Neither B arm beats both controls (+8pp against A1 and A2); BX ties A1 and is
+1 vs A2, BR ties A2 and is -1 vs A1. No improvement is claimed.

- Zero API-error records in all four arms; zero abstentions.
- `num_memories_found` ranged 54-80; BR returned 80 on every question (protected
  exhaustive budget behavior).
- Raw result files: `benchmarks/results/<run_id>_openai_gpt-4o.json`.

## Cost

Measured from the OpenRouter key usage endpoint:

- Before pilot: `$215.764501`
- After smoke + four arms: `$219.211154`
- **Total measured: `$3.446653`** (smoke ≈ `$0.076`; A1 alone ≈ `$0.649`).
  Per-arm average after the smoke ≈ `$0.843`.

Elapsed: smoke 65s; A1 299s; A2 237s; BX 239s; BR 284s.

## Blockers / limitations

1. Designed B (`MEMDIO_EXTRACT_V4=1`) is unimplemented, so the protocol's A/A/B
   could not be run as specified; BX/BR are partial substitutes.
2. n=8 is a pilot, not a decisive run; A/A instability already exceeds the gate.
3. The local environment required `sqlite_vector`/fastembed from the project
   `venv`; the default `.venv` lacks them. Semantic retrieval was verified working.
4. No SSH server was used (per instruction).
