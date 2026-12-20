# P5-C4-L15-24-BI-S26 — verbatim L15–L24 of both C4 evidence files

**Task:** Quote lines 15–24 of **both** C4 evidence files verbatim (byte-exact).
**Files:**
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (RUST0 leg)
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (RUST1 leg)

**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C4 commands were **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256 (16-prefix)** | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |

Both files are 34 lines; L15–L24 is a **10-line** interior window covering the **output block**
(BEGIN/END FULL OUTPUT frame, the pytest-asyncio deprecation warning, the progress bar, the pass
summary, and the `Exit code: 0` line). The window is pure ASCII; L24 is an empty line.

## 2. Lines 15–24 — RUST0 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L15** | `--- BEGIN FULL OUTPUT ---` |
| **L16** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L17** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| **L18** | *(empty line)* |
| **L19** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L20** | `............                                                             [100%]` |
| **L21** | `12 passed in 14.66s` |
| **L22** | `--- END FULL OUTPUT ---` |
| **L23** | `Exit code: 0` |
| **L24** | *(empty line)* |

## 3. Lines 15–24 — RUST1 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L15** | `--- BEGIN FULL OUTPUT ---` |
| **L16** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L17** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| **L18** | *(empty line)* |
| **L19** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L20** | `............                                                             [100%]` |
| **L21** | `12 passed in 9.34s` |
| **L22** | `--- END FULL OUTPUT ---` |
| **L23** | `Exit code: 0` |
| **L24** | *(empty line)* |

## 4. Line-by-line diff (RUST0 vs RUST1, L15–L24)

A live `diff <(sed -n '15,24p' RUST0) <(sed -n '15,24p' RUST1)` shows **exactly one differing
line** in this window:

| Line | RUST0 | RUST1 | Reason |
|---:|---|---|---|
| **L21** | `12 passed in 14.66s` | `12 passed in 9.34s` | Different wall-time of the run (the RUST1 run completed faster) |

**L15–L20 and L22–L24 are byte-identical** between the two files:
the output frame (`BEGIN FULL OUTPUT`, L15), the two-line `pytest_asyncio` deprecation warning
(L16–L17), the blank (L18), the `warnings.warn(...)` tail (L19), the 12-dot `[100%]` progress bar
(L20), the `END FULL OUTPUT` frame (L22), `Exit code: 0` (L23), and the trailing blank (L24).

## 5. Line-level reading

- **L15** — the **`--- BEGIN FULL OUTPUT ---`** frame: opens the captured raw output block (the
  pytest stdout/stderr as run).
- **L16–L17** — the **`pytest_asyncio` deprecation warning** (the `PytestDeprecationWarning` line
  about the unset `asyncio_default_fixture_loop_scope`, and its explanatory text). **Informational**
  — the codec-parity-matrix tests do not exercise the asyncio path; the plugin emits the warning at
  import regardless.
- **L18** — blank line (inside the warning block).
- **L19** — the **`warnings.warn(...)`** tail of the warning (the `PytestDeprecationWarning`
  constructor with the `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` reason token).
- **L20** — the progress bar: **12 dots** + `[100%]` — 12 tests collected/passed, converged at 100 %
  of the suite.
- **L21** — the **pytest summary**: `12 passed in <T>` — **12/12 pass** (the full
  `test_codec_parity_matrix.py` module), no `failed`/`skipped` tokens. The wall-time `T` is the
  **only** cross-file difference in this window (RUST0 = **14.66 s**, RUST1 = **9.34 s**). This 1
  char (`14.66s` = 6 chars vs `9.34s` = 5 chars) is also the source of the 1-byte total file-size
  delta between the two files.
- **L22** — the **`--- END FULL OUTPUT ---`** frame: closes the raw output block.
- **L23** — the **`Exit code: 0`** line — the process exit code, the criterion-4 "proof exits 0"
  verdict for this leg.
- **L24** — a trailing **empty line** (separates the output block from the next section of the
  evidence file, which continues to L34).

## 6. Cross-check

- Identity (34 L / 2,818 B / `8787971e…` for RUST0; 34 L / 2,817 B / `8d94c63b…` for RUST1) and the
  L15–L24 content match the earlier C4 tasks this session (the C4 header-lines task and the C4
  L1–L14 task) — **live re-measure confirms 0 drift**.
- The L21 durations (14.66 s / 9.34 s) are the same values identified as the sole cross-file
  difference in the earlier **C4 L1–L14** task's whole-file diff (which found exactly L1, L2, L8,
  and L21 differ across the two files). This window confirms that **L21 is the only difference in
  L15–L24** and that **L15–L20 / L22–L24 are byte-identical**.
- The **12 dots** on L20 and the **`12 passed`** on L21 are consistent: 12 tests = the
  `test_codec_parity_matrix.py` module (criterion 4), and **`Exit code: 0`** (L23) is the required
  criterion-4 "proof exits 0" verdict.

## 7. Conclusion

Both C4 evidence files are **34 lines** each (RUST0 = 2,818 B / sha `8787971e…`; RUST1 = 2,817 B / sha
`8d94c63b…`), **tracked, clean**. **Lines 15–24** of each are quoted byte-exact above: the
`BEGIN FULL OUTPUT` frame (L15), the informational `pytest_asyncio` deprecation warning (L16–L17,
L18–L19), the 12-dot `[100%]` bar (L20), the **`12 passed`** summary (L21 — the **only** cross-file
difference: 14.66 s vs 9.34 s), the `END FULL OUTPUT` frame (L22), **`Exit code: 0`** (L23), and a
trailing blank (L24). A live `diff` confirms **only L21 differs** in this window; L15–L20 and
L22–L24 are **byte-identical**. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C4 commands were not re-executed.*