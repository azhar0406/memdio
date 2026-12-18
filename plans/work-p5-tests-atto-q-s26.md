# WORK — Atto-benchmark test-function count and file size, live (s26-Q)

**Task:** count the test functions in `tests/test_atto_benchmark.py` live and record the file size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked (it would write `__pycache__`) — a prior report's
`--collect-only` result is cited only as corroboration; no benchmark was run.

**Capture:** 2026-12-17T15:34:12Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_atto_benchmark.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **5,202 bytes** (`stat` = 5,202; `wc -c` = 5,202) |
| Lines | 139 (`wc -l` = 139; `splitlines()` = 139; ends with `\\n`) |
| SHA-256 | `3f1b2813934c47c1e5865fe695a6a332e887c3eab27024d1b79f5c661b6f47ad` |
| Commit / mtime | `c1c4848` / 2026-12-16T12:27:45Z |
| Top-level functions | 10 |
| Test classes | 0 |
| **Test functions** | **10** |
| Helper functions | 0 |

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (10), `grep -c '^def test'` (10), and an
indented `def test_` grep (10). No `class Test…`, no `async` tests, no nested test functions, no
helper functions, and **no decorators at all** (no `@pytest.mark.*`, no `parametrize`, no fixtures),
so each test function is one case (1:1) — 10 functions → 10 cases.

### The ten test functions (all top-level)

| Line | Function |
|---:|---|
| L29 | `test_rank_metrics_single_relevant` |
| L38 | `test_rank_metrics_multi_relevant_recall` |
| L45 | `test_rank_metrics_empty_relevance_is_safe` |
| L51 | `test_select_questions_is_balanced_and_deterministic` |
| L66 | `test_format_session_matches_memdio_layout` |
| L74 | `test_summarize_metrics_uses_all_resumed_rows_for_every_system` |
| L100 | `test_paired_bootstrap_resamples_matched_questions` |
| L111 | `test_paired_bootstrap_ci_is_tighter_than_unpaired_for_correlated_data` |
| L125 | `test_paired_bootstrap_rejects_mismatched_lengths` |
| L130 | `test_fts_search_prefers_exact_term` |

## Consistency with existing reports

The count **10** and identity (139 lines / 5,202 B / SHA-256 `3f1b2813…`) match
`plans/work-p5-tests-atto_benchmark-h-s26.md:12,55`, which also lists the same ten functions as
standalone and records `pytest --collect-only` = 10 (no bodies run) — corroboration only; this report
did not re-run collection. The SHA-256 also matches the snapshot tree copy in
`plans/work-p5-evidence-header-audit-fix-s24.md:831`. No conflicting claim found.

## Verdict

Live results: **10 test functions** in `tests/test_atto_benchmark.py` (L29–L130) and a file size of
**5,202 bytes**. The function count is stable across AST inspection and two grep formulations and is
consistent with the existing report. No classes, async tests, helpers, or decorators, so functions =
cases 1:1. This was a read-only static count and identity check — no test or benchmark run and no
pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-atto-q-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
