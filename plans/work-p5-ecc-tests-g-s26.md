# WORK — Core ECC test-function count, live (s26-G)

**Task:** count the test functions in `tests/test_ecc.py` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked (it would write `__pycache__`); no benchmark.

**Capture:** 2026-12-17T15:10:47Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`. This re-measures the same file checked earlier this session as
`plans/work-p5-core-ecc-tests-c-s26.md`; the live state is unchanged.

**Important structural note:** this file uses a **test class** (`TestReedSolomonECC`, L4) whose test
cases are **methods** with `self`, not top-level `def test…` functions. A naive `grep -c '^def test'`
returns **0** here and would be wrong. Test functions are therefore counted including class methods,
via Python `ast.parse`/`ast.walk` and an indented `def test_` grep.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_ecc.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Lines / size | 25 lines / 758 B |
| SHA-256 | `76badd2445fd7e70707409afb00fbeef983331aba4484c3badad1b76d68b12ec` |
| Commit / mtime | `c2c4834` / 2026-12-16T12:27:45Z |
| Top-level functions | 0 |
| Test classes | 1 (`TestReedSolomonECC`, L4) |
| **Test functions (methods)** | **3** |
| Helper functions | 0 |

### The three test functions (methods of `TestReedSolomonECC`)

| Line | Method | What it checks |
|---:|---|---|
| L5 | `test_round_trip(self)` | `ReedSolomonECC().encode(b"Hello, World!")` decodes back to the original |
| L11 | `test_error_correction(self)` | corrupts a few bytes of the encoding (within RS capacity) and still decodes correctly |
| L22 | `test_large_data(self)` | round-trips `bytes(range(256)) * 10` |

The file has no module-level test functions, no helpers, no `async` tests, no `@pytest.mark.*`
decorators and no `@pytest.mark.parametrize`, so each test function is one case (1:1). All three
instantiate `memdio.core.ecc.ReedSolomonECC` (the Python ECC implementation, not the native parity
extension).

## Consistency with existing reports

`plans/phase5-harness-verify.md:91` describes this file as "`ReedSolomonECC` (reedsolo-based):
round_trip, error_correction, large_data | L1–25" — the same three test names and line span, and
notes it is a different ECC implementation from native parity. The earlier same-session report
`plans/work-p5-core-ecc-tests-c-s26.md` recorded the identical count and identity. No conflicting
claim found.

## Verdict

Live count: **3 test functions** in `tests/test_ecc.py` — all methods of the single class
`TestReedSolomonECC` (L5 `test_round_trip`, L11 `test_error_correction`, L22 `test_large_data`).
There are **0** top-level test functions; a `^def test` grep returning 0 is an artifact of the
class-based layout, not the true count. The count is stable across AST inspection and an indented
`def test_` grep and is consistent with the existing harness-verification note. This was a read-only
static count — no test run and no pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-ecc-tests-g-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
