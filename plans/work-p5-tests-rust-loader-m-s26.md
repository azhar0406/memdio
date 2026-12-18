# P5-TESTS-RUST-LOADER-M-S26 — Test functions in `tests/test_rust_loader_optin.py` (live count)

**Task:** Count the test functions in `tests/test_rust_loader_optin.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, `grep`,
and `pytest --collect-only` (collect only — no test bodies executed).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_rust_loader_optin.py` has **7 test functions**. All are **top-level / standalone functions**
(0 classes, 0 methods). A read-only `pytest --collect-only` confirms the same total: **7**.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_rust_loader_optin.py` |
| Lines / bytes | 172 / 8,350 |
| SHA-256 | `472ab1a4e87cdbf9abc700d283de828effbf25484a8c9e2bfb6bf0b52efb8a27` |
| Git blob | `b6d86de6a98db917da0ff9da50fe82672fa64589` |
| Tracked / clean | yes / 0 changes |

## The 7 test functions

| Line | Function |
|---|---|
| 74 | `test_optin_rust_activates_native_backend` |
| 89 | `test_unset_optin_falls_back_to_python` |
| 100 | `test_native_and_fallback_coexist_separate_namespaces` |
| 117 | `test_fallback_roundtrips_through_python_backend` |
| 129 | `test_fallback_reason_present_when_python` |
| 138 | `test_native_skips_when_unavailable` |
| 153 | `test_native_distribution_is_separate_from_fallback` |

## Non-test symbols (for completeness)

- `_native_available()` (L28) — helper returning `bool`; **not** a test (name does not start with
  `test`).
- `_reload_loader(monkeypatch, **env_overrides)` (L44) — helper; **not** a test.

## Cross-check

- `grep -cE '(^|\s)def (test|Test)'` → **7** (all at column 0 → all standalone; 0 methods; excludes the
  two `_`-prefixed helpers).
- `grep -cE '^\s*def '` → **9** = 7 `test_*` functions + 2 helpers (`_native_available`, `_reload_loader`).
- `.venv/bin/python -m pytest -q --collect-only tests/test_rust_loader_optin.py` → **7** collected (no
  bodies run). No `class` definitions exist, so there are no test methods.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source file was modified; no Git-mutating command was run; no
test body was executed and no benchmark ran (`--collect-only` only). The only new artifact is this
report.

## Conclusion

`tests/test_rust_loader_optin.py` has **7 test functions**, all standalone (top-level), none methods,
plus two helper functions (`_native_available`, `_reload_loader`) that are not tests. The count is
confirmed by grep and by a read-only `pytest --collect-only`.
