# P5-TESTS-LLM-H-S26 — Test functions in `tests/test_llm.py` (live count)

**Task:** Count the test functions in `tests/test_llm.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
`python -c import`, and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_llm.py` **defines 8 test functions**, all top-level / standalone functions (0 classes,
0 methods). One further top-level function, `clear_env` (L10–17), is an autouse **fixture**
(`@pytest.fixture(autouse=True)`) and is **not** a test.

> **Important caveat about `pytest --collect-only`:** it reports **0 collected / 1 skipped** here.
> The module contains `pytest.importorskip("openai")` (L7); the `openai` package is **not installed**
> in this environment's `.venv`, so pytest skips the *entire module* at import time and collects no
> items. The **8 test functions are defined in the source** and are counted from the file directly —
> this is a definition count, not a runtime collection count.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_llm.py` |
| Lines / bytes | 62 / 2,081 |
| SHA-256 | `656b59800dc13e323eab888c245b7c5eb946a03cd446aff3878c59d0e1347031` |
| Git blob | `cad20d2b773eefaeb50b20de51d7699f4c5ae98e` |
| Tracked / clean | yes / 0 changes |

## The 8 test functions

| Line | Function |
|---|---|
| 20 | `test_none_when_no_config` |
| 24 | `test_hosted_openai_compat_requires_key` |
| 30 | `test_openrouter_selected_with_key` |
| 36 | `test_local_provider_needs_no_key` |
| 42 | `test_custom_base_url` |
| 47 | `test_auto_detect_prefers_openrouter` |
| 54 | `test_store_llm_off_by_default` |
| 59 | `test_store_llm_opt_in` |

## Non-test symbols (for completeness)

- **Fixture:** `clear_env` (L10–17) — `@pytest.fixture(autouse=True)`, not a test.
- **Module docstring** (L1): "Tests for default_llm provider selection (no network — clients are lazy)."
- No `class` definitions exist.

## Cross-check

- `grep -cE '(^|\s)def (test|Test)'` → **8** (all at column 0 → all standalone; 0 methods; excludes
  the `clear_env` fixture which is not a `test_*` name).
- `pytest --collect-only` → **0 collected / 1 skipped**, because `pytest.importorskip("openai")`
  skips the whole module when `openai` is unavailable (confirmed: `import openai` raises
  `ModuleNotFoundError` in `.venv`). This is a collection-time skip, not a statement that the file
  lacks test functions.
- `grep -cE '^\s*def '` → **9** = 8 `test_*` functions + 1 `clear_env` fixture.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run;
no test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_llm.py` **defines 8 test functions**, all standalone (top-level), none methods; plus one
autouse fixture (`clear_env`) that is not a test. The grep definition count is **8**. Note that
`pytest --collect-only` reports **0** only because `pytest.importorskip("openai")` (L7) skips the whole
module — `openai` is not installed in this venv — not because the tests are absent.
