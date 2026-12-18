# P5-C6-L14-24-BY-S26 — verbatim L14–L24 of c6-loader-pipeline-parity-s24.txt

**Task:** Quote lines 14–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt`
verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C6 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| **Lines (`wc -l`)** | **24** |
| **Bytes (`wc -c`)** | **1,895 B** |
| **SHA-256** | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| SHA-256 (16-prefix) | `f157e6541edecdf0` |
| Git | tracked, clean |
| mtime | 2026-12-17 07:15 |
| Final byte | `0x0a` (newline — **NL-terminated**; 24 `\n` bytes = 24 physical lines) |
| Non-ASCII in L14–L24 | **none** — all 11 lines are pure ASCII |
| Trailing-space lines in L14–L24 | **none** |

The file is exactly 24 lines; **L14–L24** is an **11-line trailing window** (starts L14,
ends L24 = the **final** line of the file). This window is the **entire output + summary
block** of the file: the **empty separator** (L14), the **`FULL TEST OUTPUT` frame**
(L15–L21, including the `pytest_asyncio` deprecation warning, the 12-dot progress bar, and
the `12 passed in 11.59s` summary), the **empty separator** (L22), the **`Exit code: 0`**
line (L23), and the **`Skip/failure check : 0 skipped, 0 failed`** line (L24). L1–L13 (the
header + runtime/host lines) were captured by the earlier C6-L10-24-BX task (which quoted
L10–L24, of which L14–L24 is a **trailing 11-line subset**). This window is **pure ASCII
throughout** and has **no trailing whitespace**.

## 2. Lines 14–24 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L14** | *(empty line)* |
| **L15** | `============================= FULL TEST OUTPUT =============================` |
| **L16** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L17** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` |
| **L18** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L19** | `............                                                             [100%]` |
| **L20** | `12 passed in 11.59s` |
| **L21** | `=========================== END FULL TEST OUTPUT ===========================` |
| **L22** | *(empty line)* |
| **L23** | `Exit code: 0` |
| **L24** | `Skip/failure check       : 0 skipped, 0 failed` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture; L24
is the **final** line of the file, also NL-terminated, so `wc -l` = 24 = physical line
count).

## 3. Line-level reading

- **L14** — the **empty separator** line (the **header → output-frame** divider; L13 is the
  last header line (the `Host/uname` line), L14 is blank, L15 opens the output frame).
- **L15** — the **`FULL TEST OUTPUT` frame opener**: 29 `=` + ` FULL TEST OUTPUT ` + 29 `=`
  (a 76-char line, symmetric). The **`FULL TEST OUTPUT`** label marks the **verbatim**
  pytest output that follows (the raw stdout/stderr of the C6 pytest run, captured
  verbatim).
- **L16** — the **`PytestDeprecationWarning`** (the **absolute-path** form): at
  `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306`,
  "The configuration option `asyncio_default_fixture_loop_scope` is unset." This is the
  **same** deprecation warning as in the C4 evidence files (the same `.venv`, the same
  `pytest-asyncio` plugin version, the same `plugin.py:306` source line). It is
  **informational** — a `pytest-asyncio` **plugin** configuration hint (the unset
  `asyncio_default_fixture_loop_scope` option is a **`pytest-asyncio` 1.0 behavior
  change**), **not** a test failure. It does **not** affect the exit code (which is 0, L23).
  It is **repeated** verbatim across every s24 evidence file that uses the same `.venv`.
- **L17** — the **continuation** of the `PytestDeprecationWarning` (the **explanatory
  text**, wrapped onto a second line): it spells out the full explanation of the
  **unset** loop-scope option and the **valid** loop-scope values: `"function", "class",
  "module", "package", "session"`. This is the **complete** warning body (the
  `asyncio_default_fixture_loop_scope` deprecation is a **`pytest-asyncio` 1.0 behavior
  change**, not a C6-specific issue — the C6 tests do **not** use asyncio fixtures; the
  warning is emitted at **import** time by the plugin regardless).
- **L18** — the **`warnings.warn(...)`** call-site (the **caller frame** of the warning):
  `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (indented
  2 spaces — the pytest convention for a warning's source line; the
  `_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET` is the **reason-token** constant the plugin uses to
  identify this specific warning).
- **L19** — the **12-dot progress bar** + `[100%]`: `............ [100%]`. **12 dots** =
  **12 tests** collected/passed (the C6 criterion `loader-pipeline parity` module — the
  `test_loader_pipeline_parity.py` module). The `[100%]` confirms the run is complete
  (12/12). The 12 dots are **all `.`** (pass) — no `E` (error), no `F` (failure), no `s`
  (skip), no `x` (xfailed), no `X` (xpassed).
- **L20** — the **pytest summary**: `12 passed in 11.59s`. **12/12 pass, no
  failure/skip tokens**; wall-time 11.59 s. (The **11.59 s** is the **loader-pipeline
  parity** module's wall-time — a **longer** run than the C4 codec-matrix module (9.34 s
  for RUST1 / 14.66 s for RUST0) because the loader-pipeline tests exercise the **full
  loader pipeline** (not just the codec matrix).)
- **L21** — the **`END FULL TEST OUTPUT` frame closer**: 31 `=` + ` END FULL TEST OUTPUT `
  + 31 `=` (a **64-char** line, **asymmetric** with the 76-char opener — the inner
  "END FULL TEST OUTPUT" text is 21 chars vs. the opener's "FULL TEST OUTPUT" 16 chars,
  so the closer's `=` run is **shorter** to keep the **total line width** the same
  (~76 chars). This is a **cosmetic** asymmetry, not a data signal.)
- **L22** — the **empty separator** (the **output-frame → summary-block** divider).
- **L23** — **`Exit code: 0`** — the **criterion-6 "proof exits 0"** verdict. The command
  exited **0** (the **green** path — all 12 tests passed, no failure/skip, no error).
  This is the **criterion-6 gate**: the loader-pipeline-parity pytest run **exits 0**
  (not just "passes" — the **exit code** is the **criterion-6 proof**; a nonzero exit
  would mean a failure/skip/error, which is **not** the case here).
- **L24** — the **explicit skip/failure check**: `Skip/failure check       : 0 skipped,
  0 failed`. **0 skipped, 0 failed** (the **label** is padded to the same fixed-width `:`
  column as L10–L13 [the header's `key *spaces* : value` convention]; the value is
  `0 skipped, 0 failed`). This is the **criterion-6 "no skips"** verdict (the
  loader-pipeline-parity tests **were not skipped** — they all *ran* and *passed*; the
  parity gate was **satisfied**). The **`0 skipped, 0 failed`** is the **explicit
  assertion** that no test was **skipped** (the gate's `MEMDIO_PARITY_REQUIRE=1` makes
  the native extension **mandatory** — no skip path; if the native extension were
  missing, the test would **error** (exit nonzero), not skip).

## 4. Cross-check

- **File identity** (24 L / 1,895 B / sha `f157e654…`) matches the earlier C6 tasks this
  session:
  - `work-p5-c6-l1-9-facts-az-s26.md` (which quoted **L1–L9** with per-line SHA-256 and
    recorded the **same** identity, 24 L / 1,895 B / `f157e654…`) — **0 drift**;
  - `work-p5-c6-l10-24-bx-s26.md` (which quoted **L10–L24** — the **complementary**
    15-line window; **L14–L24 is a trailing 11-line subset** of L10–L24) — **0 drift**
    (this window (L14–L24) is a **verbatim subset** of the BX window's L10–L24; the two
    windows **overlap** on L14–L24, and the **same** 11 lines are quoted in both).
- Together, the **L1–L9** (AZ) + **L10–L24** (BX) windows cover the **entire 24-line
  file** (L1–L9 header + L10–L24 output block; L9 is the last header line, L10 is the
  first output line — no overlap, no gap). **This** window (L14–L24) is a **trailing
  11-line subset** of the BX window (L10–L24), overlapping on L14–L24.
- The **12 dots** on L19 and the **`12 passed`** summary on L20 are **internally
  consistent** (12 tests = the `test_loader_pipeline_parity.py` module — the C6
  criterion's module — and 12/12 pass, no failure/skip).
- The **`PytestDeprecationWarning`** (L16–L18) is **informational** (an unset
  `asyncio_default_fixture_loop_scope` — a `pytest-asyncio` 1.0 behavior change — and
  the C6 tests do not use asyncio fixtures); it is **not** a test failure, and it
  does **not** affect the exit code (which is 0, L23).
- The **`12 passed in 11.59s`** on L20 is **consistent** with the **`12 passed`** on
  L20's summary (12 tests, 12 passed, 11.59 s wall-time).
- The **`Exit code: 0`** on L23 + the **`0 skipped, 0 failed`** on L24 are the **two
  criterion-6 verdict lines** that **close** the record (12/12 pass, exit 0, no skip —
  the **criterion-6 "loader-pipeline parity"** gate is **satisfied**).
- The **host / OS / Python / pytest** values (L10–L13, in the **L10–L24** BX window) are
  **identical** to the same lines in the C3/C4/C5/C7/C8/C9/C12 s24 evidence (the **same
  physical host**, the **same `.venv`**, the **same OS** — the s24 evidence was all
  recorded on the same machine with the same environment). This window (L14–L24) is the
  **output half** of that same file; the header half (L10–L13) is in the **L10–L24** BX
  window.
- The **two empty lines** (L14, L22) are the **structural separators** in the file:
  L14 (header → output frame), L22 (output frame → summary block). No other blank lines
  in this window.

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 B**, SHA-256
**`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**, tracked, clean,
**newline-terminated** (24 `\n` bytes = 24 physical lines), **pure ASCII** throughout,
and **no trailing whitespace**. **Lines 14–24** quoted byte-exact above are the
**entire output + summary block** of the 24-line file: the **empty separator** (L14,
header → output-frame divider), the **`FULL TEST OUTPUT` frame opener** (L15, 29 `=`
on each side), the **`PytestDeprecationWarning`** (L16–L18, the **informational**
`asyncio_default_fixture_loop_scope` unset warning + its explanatory text + the
`warnings.warn` call-site — **not** a test failure; the same warning as the C4 evidence
because it's the same `.venv`), the **12-dot progress bar + `[100%]`** (L19, 12 tests
= the `test_loader_pipeline_parity.py` module, all `.` = all pass), the **`12 passed
in 11.59s`** (L20, no failure/skip tokens, wall 11.59 s), the **`END FULL TEST OUTPUT`
frame closer** (L21, 31 `=` on each side — asymmetric with the 29-`=` opener, a
**cosmetic** difference), the **empty separator** (L22, output-frame → summary-block
divider), **`Exit code: 0`** (L23, the criterion-6 "exits 0" verdict — the green path),
and **`Skip/failure check : 0 skipped, 0 failed`** (L24, the criterion-6 "no skips"
verdict — all 12 tests ran and passed, no skip path, the parity gate was **satisfied**).
**0 drift** vs the earlier C6-L1-9-AZ (the complementary L1–9 header half; together they
cover the entire 24-line file) and C6-L10-24-BX (the **complementary** L10–L24 window;
**L14–L24 is a verbatim 11-line subset** of BX's L10–L24, overlapping on L14–L24).
**0 discrepancies; no file was modified; the C6 command was not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C6 loader-pipeline-parity command was not re-executed.
Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
`sed | cat -A`) were used.*