# WORK — Opt-out/selfcheck test-function counts, live (s26-B)

**Task:** count the test functions in `tests/test_rust_loader_optin.py` and
`tests/test_rust_loader_selfcheck.py` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse` and in-memory Python. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test was run (not
even collection), and no benchmark.

**Capture:** 2026-12-17T14:58:21Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (top-level functions whose name starts with
`test`), `grep -c '^def test'`, and `grep -cE '^[[:space:]]*def test_|^[[:space:]]*async def test_'`.
No test classes (`class Test…`), no `async def test…`, no indented/nested test functions, and no
`@pytest.mark.parametrize` exist in either file, so no hidden or multiplied cases.

## Live counts

| File | Lines | Size | Tracked / clean | Test functions | Helper functions |
|---|---:|---:|---|---:|---:|
| `tests/test_rust_loader_optin.py` | 172 | 8,350 B | yes / yes (`6f7ba48`, mtime 2026-12-16T12:27:45Z) | **7** | 2 |
| `tests/test_rust_loader_selfcheck.py` | 58 | 1,509 B | yes / yes (`a015535`, mtime 2026-12-16T12:27:45Z) | **4** | 1 |
| **Combined** | 230 | 9,859 B | — | **11** | 3 |

### `tests/test_rust_loader_optin.py` — 7 test functions

| Line | Function | Note |
|---:|---|---|
| L74 | `test_optin_rust_activates_native_backend` | `@pytest.mark.skipif` (L73) |
| L89 | `test_unset_optin_falls_back_to_python` | `@pytest.mark.skipif` (L88) |
| L100 | `test_native_and_fallback_coexist_separate_namespaces` | `@pytest.mark.skipif` (L99) |
| L117 | `test_fallback_roundtrips_through_python_backend` | — |
| L129 | `test_fallback_reason_present_when_python` | — |
| L138 | `test_native_skips_when_unavailable` | — |
| L153 | `test_native_distribution_is_separate_from_fallback` | `@pytest.mark.skipif` (L152) |

Helpers (not tests): `_native_available` (L28), `_reload_loader` (L44).

### `tests/test_rust_loader_selfcheck.py` — 4 test functions

| Line | Function | Note |
|---:|---|---|
| L22 | `test_selfcheck_accepts_correct_codec` | — |
| L29 | `test_selfcheck_rejects_wrong_roundtrip` | — |
| L41 | `test_selfcheck_rejects_raising_codec` | — |
| L53 | `test_fallback_reason_matches_backend` | — |

Helper (not test): `_identity_codec` (L12). No skipif markers in this file.

**Note on the skipif markers:** four of the seven `optin` tests carry
`@pytest.mark.skipif(not _native_available(), …)` decorators (at L73, L88, L99, L152). A skipif
decorator changes whether a test *executes*, not whether it is a test function — all seven are
counted. The marker at L152 precedes the function at L153; `test_native_skips_when_unavailable`
(L138) is undecorated. This was verified from the decorator line numbers, not assumed.

## Verdict

Live counts: **7 test functions** in `test_rust_loader_optin.py` and **4** in
`test_rust_loader_selfcheck.py` — **11 combined**, with three helper functions excluded. The counts
are stable across AST and two grep formulations. No existing plan/report states a conflicting count
for these two files. This was a read-only static count — no test or pytest collection was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-optout-test-count-b-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
