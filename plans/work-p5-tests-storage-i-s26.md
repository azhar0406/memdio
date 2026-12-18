# P5-TESTS-STORAGE-I-S26 — Test functions in `tests/test_storage.py` (live count)

**Task:** Count the test functions in `tests/test_storage.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_storage.py` has **13 test functions**. All are **methods on one test class**,
`TestStorageManager` (L8) — **0 standalone** functions and **0 methods on other classes**. None are
parametrized, so a read-only `pytest --collect-only` reports the same total: **13**.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_storage.py` |
| Lines / bytes | 108 / 3,951 |
| SHA-256 | `509cffe03b8b190f1b20e492cd88836bef60578d151dcfa7699735c82a46ce4f` |
| Git blob | `9fce9691f7f8cca138ea90e7d8f2b0c6d619c2db` |
| Tracked / clean | yes / 0 changes |

## The 13 test methods (class `TestStorageManager`, L8)

| Line | Test method |
|---|---|
| 9 | `test_default_embed_model_uses_384_dim_and_semantic_search_works` |
| 40 | `test_store_and_retrieve` |
| 45 | `test_store_with_tags` |
| 50 | `test_retrieve_not_found` |
| 54 | `test_search` |
| 61 | `test_list_all` |
| 67 | `test_delete` |
| 74 | `test_delete_not_found` |
| 78 | `test_get_info` |
| 87 | `test_stats` |
| 95 | `test_validation_bad_id` |
| 99 | `test_validation_oversized_content` |
| 103 | `test_semantic_search_raises_when_vector_unavailable` |

## Non-test symbols (for completeness)

- **`class TestStorageManager`** (L8) — the class that owns all 13 test methods.
- **`class FakeEmbedder`** (L12) — nested helper class; **no** `test_*` members.
- **`def embed`** (L13) — nested helper *method* on `FakeEmbedder`, **not** a test.

## Cross-check

- `grep -cE '(^|\s)def (test|Test)'` → **13** (all indented → all methods; 0 standalone).
- `grep -cE '^\s*def '` → **16** = 13 `test_*` methods + `embed` (L13, nested helper) + `FakeEmbedder`
  defines `embed` only.
- `.venv/bin/python -m pytest -q --collect-only tests/test_storage.py` → **13** collected (no bodies
  run), all `TestStorageManager`-qualified.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run;
no test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_storage.py` has **13 test functions**, all methods on the single class `TestStorageManager`
(L8); no standalone functions, no methods on other classes, none parametrized. The count is confirmed
by grep and by a read-only `pytest --collect-only` (13 collected). The nested `FakeEmbedder` helper
(L12) and its `embed` method (L13) are not tests.
