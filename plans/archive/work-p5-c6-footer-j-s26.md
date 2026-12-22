# P5-C6-FOOTER-J-S26 — footer lines 15–24 of c6-loader-pipeline-parity-s24.txt, live

**Task:** Verify footer lines 15–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` live.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the C6 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-confirmed)

| Field | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Lines | **24** (L24 is the last line; `awk END NR` = 24) |
| Bytes | **1,895** |
| SHA-256 | `f157e6541edecdf0…` (prefix) — same digest recorded in this session |
| Git | tracked, clean |

## 2. Footer lines 15–24 (exact, from `cat -A` / numbered dump)

| Line | Content (byte-exact) |
|---|---|
| L15 | `============================= FULL TEST OUTPUT =============================` (opening marker) |
| L16 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| L17 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` |
| L18 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| L19 | `............` (12 dots) + padding + `[100%]` |
| L20 | `12 passed in 11.59s` |
| L21 | `=========================== END FULL TEST OUTPUT ===========================` (closing marker) |
| L22 | (blank) |
| L23 | `Exit code: 0` |
| L24 | `Skip/failure check       : 0 skipped, 0 failed` |

## 3. Footer verification checks

- **L19 progress dots = 12** (`tr -cd '.' | wc -c` = **12**) and the line ends with `[100%]`
  (grep count 1) — a complete 12-test progress bar. ✓
- **L20 `12 passed in 11.59s`** — pass count **12**, matches the 12 test functions in
  `tests/test_loader_pipeline_parity.py` (confirmed in the P5-C6-TEST-NAMES task) and the 12
  progress dots on L19. ✓
- **L23 `Exit code: 0`** — the run's exit marker is present and byte-exact. ✓
- **L24 `Skip/failure check       : 0 skipped, 0 failed`** — the skip/failure verdict is present
  and confirms 0 skipped / 0 failed. ✓
- **L15 / L21** are the opening/closing `FULL TEST OUTPUT` markers bracketing the run output
  (L16–L20). L22 is the blank separator before the exit/skip verdict lines. ✓

## 4. Conclusion

Footer lines 15–24 of `c6-loader-pipeline-parity-s24.txt` (1,895 B / 24 L, tracked, sha
`f157e654…`) are verified byte-exact: the run output is bracketed by the `FULL TEST OUTPUT` markers
(L15/L21); the progress bar shows **12 dots + `[100%]`** (L19); the summary is **`12 passed in
11.59s`** (L20); the **exit line is `Exit code: 0`** (L23); and the skip/failure verdict is **`0
skipped, 0 failed`** (L24). All four key footer facts (progress, pass count, exit, skip/failure)
reproduce live. **0 defects.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark or command re-run.*