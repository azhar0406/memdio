# P5 Tests LLM L (s26) — revised report per review

**Task:** Count test functions in `tests/test_llm.py` live and record the file size, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
Only this report written.
**Capture:** 2026-12-17T15:30Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File

`tests/test_llm.py` — **2,081 bytes**, SHA-256 `656b59800dc13e323eab888c245b7c5eb946a03cd446aff3878c59d0e1347031`, tracked and unmodified.

## Test function count (static definition count — this is static inspection)

**8** `def test_` functions (grep `^def test_`, line-anchored); no test classes, no async test functions. The `clear_env` autouse fixture is not a test.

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

## Collection result — removed

The original report included a `pytest --collect-only` invocation alongside the static count and
labelled the task read-only. That invocation imports the test module and executes its top-level code
— including imports and `pytest.importorskip("openai")` (line 7) — so it is a **collection/import
check, not a static/read-only count**. The review notes the exact collection output was not
independently reproduced during review, and the earlier report did not reproduce it precisely
either. Per the review's alternative, this revised report drops the collection result entirely and
retains only the static definition count above.

## Verdict

Static count confirmed: 8 test functions in a 2,081-byte file. No collection/import result is
stated here; readers should not infer a collection-level test count from this report.
