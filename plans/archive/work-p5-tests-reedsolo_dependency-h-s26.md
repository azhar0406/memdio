# WORK — Reedsolo-dependency test-function count and file size, live (s26-H)

**Task:** count the test functions in `tests/test_reedsolo_dependency.py` live and record the file
size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`grep`, `git status/ls-files/log`, Python `ast.parse`, `sha256sum` and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test was run
and no `pytest --collect-only` was invoked (it would write `__pycache__`); no benchmark.

**Capture:** 2026-12-17T15:16:22Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live facts

| Property | Live |
|---|---|
| File | `tests/test_reedsolo_dependency.py` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| **Size** | **18,098 bytes** (`stat` = 18,098; `wc -c` = 18,098) |
| Lines | 414 (`wc -l` = 414; `splitlines()` = 414) |
| SHA-256 | `4bf37654f3e10a8c49b185de042cdb0c602b016585a41a82ffe4f7d887aaee86` |
| Commit / mtime | `7d93cd8` / 2026-12-16T12:27:45Z |
| Top-level functions | 20 (16 tests + 4 helpers) |
| Test classes | 0 |
| **Test functions** | **16** |

**Counting method:** a test function = a top-level `def test…` or `async def test…`. Counted three
independent ways, all in agreement: Python `ast.parse` with `ast.walk` (16), `grep -c '^def test'`
(16), and an indented `def test_` grep (16). No `class Test…`, no `async` tests, no nested test
functions, and **no `@pytest.mark.parametrize`** — so each test function is one case (1:1).

### The 16 test functions (all top-level)

| Line | Function | Line | Function |
|---:|---|---:|---|
| L103 | `test_dependency_present_produces_rs_framed_payload` | L260 | `test_zlib_only_legacy_blob_fails_loudly_not_silent` |
| L129 | `test_dependency_present_decode_backward_compatible` | L287 | `test_zlib_only_blob_is_rejected_not_misread` |
| L145 | `test_dependency_absent_encode_fails_loudly` | L298 | `test_zlib_only_blob_then_rs_framed_decodes` |
| L168 | `test_dependency_absent_decode_fails_loudly` | L362 | `test_recovery_recovers_valid_historical_blob` |
| L186 | `test_corrupt_encoded_blob_raises_decode_error` | L369 | `test_recovery_rejects_oversized_compressed_output` |
| L207 | `test_packaging_declares_reedsolo_dependency` | L383 | `test_recovery_rejects_trailing_data_after_zlib_stream` |
| L216 | `test_packaging_wheel_metadata_requires_reedsolo` | L395 | `test_recovery_rejects_truncated_payload` |
| L236 | `test_reedsolo_package_installed` | L406 | `test_recovery_rejects_crc_mismatch` |

The 4 helper functions (not counted) are `block_reedsolo` (L65, `@pytest.fixture`), `valid_blob`
(L88, `@pytest.fixture`), `_build_zlib_only_blob` (L246), and `recovery_zlib_only_blob` (L320). The
two fixture-decorated items are setup helpers, not test functions.

## Consistency with existing reports

- Size **18,098 B** matches `plans/e6-staging-integrity.md:47` (staging-integrity row for this file,
  listed as MATCH against the recorded size).
- The historical "pytest 45/45" gate in `plans/phase-plan-r2.md:55` (and r3/r4/r5) ran a **two-file
  subset** — `test_multichannel.py` + `test_reedsolo_dependency.py` — so the 45 is not the count for
  this file alone; the 16 measured here is consistent with that being only part of the 45.
- No existing report states a conflicting per-file test-function count.

## Verdict

Live results: **16 test functions** in `tests/test_reedsolo_dependency.py` (L103–L406), with 4 helper
functions (2 of them fixtures) excluded, and a file size of **18,098 bytes**. The function count is
stable across AST inspection and two grep formulations; the size is confirmed by `stat` and `wc -c`
and matches the staging-integrity record. No parametrize, so functions = cases 1:1. This was a
read-only static count and identity check — no test run and no pytest collection performed.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-tests-reedsolo_dependency-h-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
