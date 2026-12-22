# P5-TESTS-PREF_COMPARISON-H-FIX-S26 — Test functions in `tests/test_pref_comparison.py` (live count)

**Task:** Count the test functions in `tests/test_pref_comparison.py` live and record the file size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git
mutation; no benchmark. Reads used `wc`, `sha256sum`, `git ls-files`/`git status`/`git
rev-parse`, and `grep` (static text inspection only).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`tests/test_pref_comparison.py` has **3 test functions**, all **top-level / standalone
functions** (0 classes, 0 methods). One of them is **parametrized** with 2 parameter sets, so a
static derivation of the pytest collection expands them into **4 test items**
(3 static function definitions; the parametrize decorator contributes a second item). This is
**static counting / inspection** — it is not the result of a pytest collection run.

| Quantity | Meaning |
|---|---|
| **3** | `def test_*` functions (all top-level, none are methods) |
| **1** | parametrized function (2 parameter sets) |
| **4** | derived pytest test items (3 static functions, after the parametrize decorator's 2 sets) |

Note: the expanded item count (4) is a static derivation from the two listed parameter sets; it
is **not** the result of a `pytest --collect-only` run, which was not executed. The assigned
task is a read-only function-count and file-size check.

## File identity

| Property | Value |
|---|---|
| Path | `tests/test_pref_comparison.py` |
| Lines / bytes | 54 / 2,283 |
| SHA-256 | `22756acb2967ea2a37ad24194a62a9c62368fc8de5e28fd9c0cde6b6c1ecd1d4` |
| Git blob | `814b789cbbbb78102ed0a0ef7cc149fdcf2ea130` |
| Tracked / clean | yes / 0 changes |

## The 3 test functions

| Line | Function | Items |
|---|---|---:|
| 15 | `test_flips_join_by_id_with_duplicate_question_text` | 1 |
| 27 | `test_error_records_without_question_or_memory_count` | 1 |
| 41 | `test_main_reports_unmatched_ids` | 2 (parametrized) |

The parametrized function (L39–41):

```python
@pytest.mark.parametrize("gate_args, verdict", [([], "target>=85%  FAIL"),
                                               (["--gate", "0.5"], "target>=50%  PASS")])
def test_main_reports_unmatched_ids(monkeypatch, capsys, gate_args, verdict):
```

yielding the two items
`test_main_reports_unmatched_ids[gate_args0-target>=85%  FAIL]` and
`test_main_reports_unmatched_ids[gate_args1-target>=50%  PASS]`
(item names inferred statically from the decorator and function name — not from a pytest run).

## Cross-check (static)

- `grep -cE '(^|\s)def (test|Test)'` → **3** (all at column 0 → all standalone; 0 methods).
- `grep -cE '^\s*def '` → **4** = 3 `test_*` functions + 1 helper `record` (L10, not a test).

## Non-test symbol (for completeness)

- `record` (L10) — top-level helper function `record(qid, label, **extra)`, **not** a test.
- No `class` definitions exist.

## Read-only confirmation

`git status --porcelain --untracked-files=no` shows only the pre-existing tracked modifications
` M memdio-issues.md` and ` M status.md` (shared-worktree baseline, present before this task and
untouched by it). No source file was modified; no Git-mutating command was run; no benchmark
ran; **no pytest collection or import was executed** (`--collect-only` was not run) — count is
from static inspection only. The only new artifact is this report.

## Conclusion

`tests/test_pref_comparison.py` has **3 test functions**, all top-level standalone (none are
methods), plus one helper function (`record`, L10) that is not a test. One function
(`test_main_reports_unmatched_ids`, L41) is parametrized with 2 sets, so the **static
derivation** yields **4** pytest items. File is 2,283 bytes / 54 lines, SHA-256
`22756acb2967ea2a37ad24194a62a9c62368fc8de5e28fd9c0cde6b6c1ecd1d4`, tracked and clean.
