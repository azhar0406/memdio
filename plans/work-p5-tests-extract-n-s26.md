# P5-TESTS-Extract-N-S26 — test function count + file size of tests/test_extract.py

**Task:** Count the test functions in `tests/test_extract.py` live and record the file size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network. No test body or benchmark was
executed (`--collect-only` and `grep` are read-only collection / inspection).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `tests/test_extract.py` |
| Lines (`wc -l`) | **180** |
| Bytes (`wc -c`) | **6,075** |
| SHA-256 | `f567bb300b1b76b725ba…` (prefix) |
| Git | tracked, clean |
| `@pytest.mark.parametrize` markers | **0** |

## 2. Test-function count (two independent methods, agree)

| Method | Result |
|---|---|
| `grep -c "def test_"` | **11** |
| `pytest --collect-only -q` | **11 tests collected** (exit 0) |

**Count = 11.** No parametrization, so each function collects to exactly one test (11 → 11).

## 3. The 11 test functions (line numbers)

| # | Line | Test function |
|---|---:|---|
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

## 4. Grouping (by concern)

- **Facts parsing** (#1–#2): strips prefixes / drops none, returns a multiline fact block.
- **Fact extraction via fake client** (#3–#4): parses client lines; returns empty list when the
  client keeps failing.
- **Environment-driven config** (#5–#6, #11): reads the "extraction enabled" env, reads the model
  env with a default, and honours a max-tokens env override.
- **V4 chat retry / truncation policy** (#7–#10): retries only confirmed truncation, preserves the
  complete original lines on retry failure, drops the partial line on the responses double-cap, and
  does not retry when the gate is off or the finish is unknown.

Eight functions take the `monkeypatch` fixture (#4, #5, #6, #7, #8, #9, #10, #11); three take none
(#1, #2, #3).

## 5. Conclusion

`tests/test_extract.py` is **180 lines / 6,075 bytes** (tracked, clean, sha `f567bb30…`) and
contains **11 test functions** (no parametrization), confirmed by `grep -c` (11) and a read-only
`pytest --collect-only` (11 collected, exit 0). **0 discrepancies.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark or test body run.*