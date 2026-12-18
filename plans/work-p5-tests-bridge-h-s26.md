# P5-TESTS-BRIDGE-H-S26 — Test functions in `tests/test_bridge.py` (live count)

**Task:** Count the test functions in `tests/test_bridge.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_bridge.py` has **4 test functions**. All are **top-level / standalone** — specifically
`async def test_...` coroutines (0 classes, 0 methods). A read-only `pytest --collect-only` confirms
the same total: **4**.

> **Note:** a naive `grep 'def test_'` matches **0** here, because these tests are declared as
> `async def test_...` (they begin with the `async` keyword). Use `grep -nE '(^|\s)def (test|Test)'` or
> `pytest --collect-only` to catch them.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_bridge.py` |
| Lines / bytes | 99 / 3,067 |
| SHA-256 | `1be623e96258037822829833f0c85fc86c971394e6c83ffcab50e7887075ae5d` |
| Git blob | `e3eef446b09929fad4cd2f5361116488615d5626` |
| Tracked / clean | yes / 0 changes |

## Test functions (4, all `async def`, top-level)

| Line | Function |
|---|---|
| 42 | `test_bridge_skips_events_below_confidence_threshold` |
| 59 | `test_bridge_debounces_duplicate_tags_within_window` |
| 79 | `test_poster_does_not_retry_permanent_4xx` |
| 89 | `test_poster_retries_transient_5xx_then_succeeds` |

## Not-test symbols (for completeness)

The file defines two helper classes, `FakePoster` (L9) and `RecordingClient` (L17), plus two
top-level helper functions `_poster_with` (L29) and `_resp` (L37). **None** of these are test
functions.

## Cross-check

- `grep -cE '(^|\s)def (test|Test)'` → **4** (all `async def`, all at column 0 → standalone; 0 methods).
- `.venv/bin/python -m pytest -q --collect-only tests/test_bridge.py` → **4** collected (no bodies run).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_bridge.py` has **4 test functions**, all top-level `async def` coroutines, none methods. The
count is confirmed by grep (using the `async def` pattern) and by a read-only `pytest --collect-only`.
