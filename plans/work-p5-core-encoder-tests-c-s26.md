# P5-CORE-ENCODER-TESTS-C-S26 — Test functions in `tests/test_encoder.py` (live count)

**Task:** Count the test functions in `tests/test_encoder.py` live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
`sed`, and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_encoder.py` contains **9 test functions** — all are methods on two test classes (0
standalone module-level `test_` functions):

- **`TestSimpleEncoder`** — 2 tests
- **`TestBinaryEncoder`** — 7 tests

A read-only `pytest --collect-only` confirms the same total: **9** collected. No test body was run.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_encoder.py` |
| Lines / bytes | 81 / 2,531 |
| SHA-256 | `60397ea7b11c82ab58fd4f22b82bd074a9ecaf23a363e01c3380dcc6f91312d9` |
| Git blob | `1cd7142be15fdf73d4837982bdc929d9949e55c2` |
| Tracked / clean | yes / 0 changes |

## Test functions (9)

**`TestSimpleEncoder`** (class at L17) — 2 tests:

| Line | Test |
|---|---|
| 18 | `test_round_trip` |
| 25 | `test_unknown_char_fallback` |

**`TestBinaryEncoder`** (class at L31) — 7 tests:

| Line | Test |
|---|---|
| 32 | `test_ascii_round_trip` |
| 37 | `test_unicode_round_trip` |
| 42 | `test_empty_string_rejected` |
| 49 | `test_large_text` |
| 54 | `test_corruption_recovery` |
| 67 | `test_truncated_data_raises` |
| 74 | `test_corrupt_blob_raises_decode_error` |

## Cross-check

`grep -cE '^\s*def (test_|test[A-Z])'` → **9** (all indented = methods).
`.venv/bin/python -m pytest -q --collect-only tests/test_encoder.py` → **9** collected (no bodies run).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_encoder.py` has **9 test functions** — 2 in `TestSimpleEncoder` and 7 in
`TestBinaryEncoder` — all methods on classes, no standalone functions. The count is confirmed by grep
and by a read-only `pytest --collect-only`.
