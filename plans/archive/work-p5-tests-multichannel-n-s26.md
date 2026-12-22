# WORK — Multichannel test-function count and file size, live (s26-N)

**Task:** count the test functions in `tests/test_multichannel.py` live and record the file size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked (it would write `__pycache__`); no benchmark.

**Capture:** 2026-12-17T15:29:22Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

**Important structural note:** this file uses a **test class** (`TestMultiChannelEncoder`, L7) whose
test cases are **methods** with `self`, not top-level `def test…` functions. A naive
`grep -c '^def test'` returns **0** here and would be wrong. Test functions are therefore counted
including class methods, via Python `ast.parse`/`ast.walk` and an indented `def test_` grep.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_multichannel.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **4,523 bytes** (`stat` = 4,523; `wc -c` = 4,523) |
| Lines | 110 (`wc -l` = 110; `splitlines()` = 110) |
| SHA-256 | `5c3bec4dbf8b0bc90fa37da9cb4006367302bff790e2930d99fe3cdb5ab39583` |
| Commit / mtime | `7d93cd8` / 2026-12-16T12:27:45Z |
| Top-level functions | 0 |
| Test classes | 1 (`TestMultiChannelEncoder`, L7) |
| **Test functions (methods)** | **11** |
| Helper functions | 0 |

**Counting method:** a test function = a `def test…` (or `async def test…`), whether top-level or a
class method. Counted three independent ways: Python `ast.parse` with `ast.walk` (11), an indented
`def test_` grep (11), and a `grep -c '^def test'` (0 — the class-based layout artifact, recorded for
contrast). There is one test class, no `async` tests, no nested test functions and no helper
functions. All 11 methods instantiate `memdio.core.multichannel.MultiChannelEncoder` (the Python
core-engine implementation, not native parity).

### The 11 test functions (methods of `TestMultiChannelEncoder`)

| # | Line | Method | Parametrization |
|---:|---:|---|---|
| 1 | L8 | `test_ascii_round_trip` | — |
| 2 | L13 | `test_unicode_round_trip` | — |
| 3 | L18 | `test_large_text` | — |
| 4 | L23 | `test_corruption_recovery` | — |
| 5 | L35 | `test_smaller_signal_than_single_channel` | — |
| 6 | L42 | `test_truncated_raises` | — |
| 7 | L48 | `test_unicode_sample_regression` | — |
| 8 | L64 | `test_multibyte_unicode_round_trip` | — |
| 9 | L72 | `test_ascii_across_lengths` | `@pytest.mark.parametrize` — 15 lengths (L69–71) |
| 10 | L89 | `test_high_value_bytes_round_trip` | `@pytest.mark.parametrize` — 5 texts (L79–88) |
| 11 | L93 | `test_seed_randomized_mixed_round_trip` | — |

## Caveat — functions vs collected cases

The task asks for **test functions**, which is **11**. Two of them are parametrized, so a pytest
*collection* would yield more **cases** than functions:

| Function | Cases |
|---|---:|
| `test_ascii_across_lengths` (L72) — `[1,2,3,10,30,45,55,61,62,63,64,100,128,200,300]` | 15 |
| `test_high_value_bytes_round_trip` (L89) — `"a"`, `"ÿ"`, `"\ufffd"`, `"a"*61`, `"a"*63` | 5 |
| Remaining 9 unparametrized methods | 9 × 1 = 9 |
| **Total collected items (if run)** | **29** |

So **11 functions → 29 cases**. No collection was actually run; the 29 figure is a static derivation
from the literal parametrize lists (L69–71 and L79–88). This distinction is recorded so the function
count is not mistaken for a pass/case count.

## Consistency with existing reports

- The count **11** and identity (4,523 B / 110 lines / SHA-256 `5c3bec4d…`) match
  `plans/work-p5-tests-multichannel-h-s26.md` exactly, including its two parametrizations (15 and 5
  cases → 29 expanded).
- The SHA-256 `5c3bec4d…` is also recorded in `plans/work-p5-evidence-header-audit-fix-s24.md:851`
  (snapshot tree copy with preserved content).
- The historical "pytest 45/45" gate in `plans/phase-plan-r2.md:55` (and r3/r4/r5) ran a **two-file
  subset** — `test_multichannel.py` + `test_reedsolo_dependency.py` — so 45 is not the count for this
  file alone; the 11 functions / 29 cases measured here are only part of that historical run.
- `plans/phase5-harness-verify.md:92` describes this file as core-engine `MultiChannelEncoder`
  roundtrips (not native parity), consistent with the class observed.

## Verdict

Live results: **11 test functions** in `tests/test_multichannel.py` — all methods of the single class
`TestMultiChannelEncoder` (L8–L93) — and a file size of **4,523 bytes**. There are **0** top-level
test functions; a `^def test` grep returning 0 is an artifact of the class-based layout, not the
true count. The count is stable across AST inspection and an indented `def test_` grep and is
consistent with the existing reports. This was a read-only static count and identity check — no test
run and no pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-multichannel-n-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
