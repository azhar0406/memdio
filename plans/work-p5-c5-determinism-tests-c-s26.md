# WORK — C5 determinism test-function count, live (s26-C)

**Task:** count the test functions in `tests/test_codec_determinism.py` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse` and in-memory Python. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test was run and no
`pytest --collect-only` was invoked (that would write `__pycache__`); no benchmark.

**Capture:** 2026-12-17T15:00:33Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` (top-level functions whose name starts with
`test`), `grep -c '^def test'`, and `grep -cE '^[[:space:]]*def test_|^[[:space:]]*async def test_'`.
The file has no test classes (`class Test…`), no `async def test…`, no indented/nested test
functions and no `@pytest.mark.parametrize`, so each test function is one case (1:1).

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_codec_determinism.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Lines / size | 222 lines / 7,668 B |
| SHA-256 | `e572c857…` (consistent with prior core-codec count note) |
| Commit / mtime | `dfdef82` / 2026-12-16T18:55:15Z |
| Top-level functions | 11 (4 tests + 7 helpers) |
| **Test functions** | **4** |

### The four test functions

| Line | Function |
|---:|---|
| L108 | `test_ecc_reedsolo_equals_handrolled` |
| L181 | `test_codec_fresh_processes_have_identical_sha256` |
| L189 | `test_bench_ordering_matches_h1_goldens` |
| L205 | `test_native_ecc_matches_both_python_implementations` |

The 7 helper functions (not counted) are `_native_module` (L30), `_load_bench_goldens` (L42),
`_find_golden` (L55), `_require_golden` (L72), `_golden_gate_bytes` (L82), `_golden_codec_orders`
(L92), and `_fresh_process_digest` (L129). No `skipif` markers on the test functions.

## Consistency with existing reports

The count **4** matches every prior record: `plans/work-p5-c5-test-count-s26.md:31`,
`plans/work-p5-c5-exit-check-s26.md:17,64` (read-only `--collect-only` = 4 items, exit 0),
`plans/work-p5-c7-optout-claims-s26.md:30` and `plans/work-p5-c7-optout-claims-check-s26.md:33`
(12 + 4 = 16, matching the recorded `16 passed` for the two core codec modules), and
`plans/work-p5-c4-c7-mapping-s23.md:152`. No conflicting count claim found.

## Verdict

Live count: **4 test functions** in `tests/test_codec_determinism.py` (L108, L181, L189, L205),
with 7 helper functions excluded. The count is stable across AST and two grep formulations and
agrees with all cited reports. This was a read-only static count — no test run and no pytest
collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-determinism-tests-c-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
