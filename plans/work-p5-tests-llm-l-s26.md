# P5 Tests LLM L (s26)

**Task:** Count test functions in `tests/test_llm.py` live and record the file size, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (collect-only only). Only this report written.
**Capture:** 2026-12-17T15:25:41Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_llm.py` — **2,081 bytes**, SHA-256 `656b59800dc13e323eab888c245b7c5eb946a03cd446aff3878c59d0e1347031`, tracked and unmodified.

## Test function count

**8** `def test_` functions (`grep -c '^def test_'`); no test classes, no async tests.

| # | Line | Test |
|---:|---:|---|
| 1 | 20 | `test_none_when_no_config` |
| 2 | 24 | `test_hosted_openai_compat_requires_key` |
| 3 | 30 | `test_openrouter_selected_with_key` |
| 4 | 36 | `test_local_provider_needs_no_key` |
| 5 | 42 | `test_custom_base_url` |
| 6 | 47 | `test_auto_detect_prefers_openrouter` |
| 7 | 54 | `test_store_llm_off_by_default` |
| 8 | 59 | `test_store_llm_opt_in` |

## Collect-only caveat

`MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q --collect-only tests/test_llm.py` reports **`no tests collected`** (exit 5): L7 of the file is `pytest.importorskip("openai")`, and `openai` is not installed in this `.venv`, so the whole module is skipped at collection. The source-level count is therefore 8; collection-level count is 0 for that environmental reason, not because tests are missing.

## Verdict

Confirmed: 8 test functions in a 2,081-byte file; collect-only yields 0 due to `pytest.importorskip("openai")` (openai absent from the venv).
