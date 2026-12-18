# P5 Extract Tests G (s26)

**Task:** Count test functions in `tests/test_extract.py` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:10:57Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_extract.py` — 6,075 B, SHA-256 `f567bb300b1b76b725babce926b1db48fe4733531779407a887d0aa3276d811d`, tracked and unmodified.

## Test function count

**11** `def test_` functions (`grep -c '^def test_'`), confirmed by a read-only collection: `11 tests collected` (exit 0).

| # | Line | Test |
|---:|---:|---|
| 1 | 6 | `test_parse_facts_strips_prefixes_and_drops_none` |
| 2 | 21 | `test_parse_facts_returns_multiline_fact_block` |
| 3 | 35 | `test_extract_facts_returns_parsed_lines_from_fake_client` |
| 4 | 61 | `test_extract_facts_returns_empty_list_when_client_keeps_failing` |
| 5 | 86 | `test_extraction_enabled_reads_env` |
| 6 | 94 | `test_extract_model_reads_env_with_default` |
| 7 | 102 | `test_v4_chat_retries_only_confirmed_truncation` |
| 8 | 120 | `test_v4_retry_failure_preserves_complete_original_lines` |
| 9 | 137 | `test_v4_responses_double_cap_drops_partial_line` |
| 10 | 151 | `test_v4_gate_off_and_unknown_finish_do_not_retry` |
| 11 | 169 | `test_extract_max_tokens_env_override` |

## Verdict

Confirmed: 11 test functions.
