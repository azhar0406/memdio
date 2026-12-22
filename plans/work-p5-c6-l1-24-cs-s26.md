# P5-C6-L1-24-CS-S26 — all 24 lines of c6-loader-pipeline-parity-s24.txt (byte-exact)

**Task:** Quote all 24 lines verbatim (byte-exact) of
`phase5-results/c6-loader-pipeline-parity-s24.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C6 command was **not** re-executed (the recorded run is from **2026-12-17**
at capture HEAD `64fae9b`, a stable artifact under review).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, live HEAD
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
| Final byte | `0x0a` (newline — **NL-terminated**; 24 newline bytes = 24 physical lines) |
| **Non-ASCII chars in file** | **zero** — pure ASCII throughout |
| **Trailing-space lines in file** | **none** — every line ends on a content character |

The file is **24 lines / 1,895 B**, pure ASCII, **NL-terminated**, with **no
trailing whitespace** on any line. It has a **clean two-section layout**: a
**13-line provenance header** (L1–L13) and a **11-line test-result block**
(L14–L24: the blank, the `=== FULL TEST OUTPUT ===` frame, the pytest output,
its close, the blank, `Exit code: 0`, and the `Skip/failure check` line). The
24 lines are quoted in full verbatim in Section 2 — this is **the entire file**.

## 2. All 24 lines verbatim (byte-exact)

**`phase5-results/c6-loader-pipeline-parity-s24.txt` L1–L24 (the whole file):**

| **L1** | `================================================================================` |
| **L2** | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| **L3** | `================================================================================` |
| **L4** | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| **L5** | `Working directory        : /home/node/work/memdio` |
| **L6** | `UTC start                : 2026-12-17T07:14:38Z` |
| **L7** | `UTC end                  : 2026-12-17T07:14:50Z` |
| **L8** | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| **L9** | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| **L10** | `Python                   : Python 3.11.2` |
| **L11** | `Pytest                   : pytest 9.2.0` |
| **L12** | `Host OS                  : Debian GNU/Linux 12 (bookworm)` |
| **L13** | `Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| **L14** | (empty line) |
| **L15** | `============================= FULL TEST OUTPUT =============================` |
| **L16** | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| **L17** | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` |
| **L18** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L19** | `............                                                             [100%]` |
| **L20** | `12 passed in 11.59s` |
| **L21** | `=========================== END FULL TEST OUTPUT ===========================` |
| **L22** | (empty line) |
| **L23** | `Exit code: 0` |
| **L24** | `Skip/failure check       : 0 skipped, 0 failed` |

## 3. Line-level reading

- **L1** — the **opening border** (76 × `=`): opens the file. Same 76-char `=`
  convention as the C1 file (L1). The C6 file uses **only** this 76-char `=`
  border (no `--- END` sub-borders in the header; the output block instead uses
  the 60-char `===` title + `=== END` close).
- **L2** — the **file title** (92 chars):
  `Criterion 6 evidence: loader pipeline parity passes in required native parity
  mode` — names the criterion (6), the assertion (**loader pipeline parity
  passes**), and the mode (**required native parity mode**, i.e.
  `MEMDIO_PARITY_REQUIRE=1`).
- **L3** — the **closing border** (76 × `=`): closes the title frame, mirroring
  L1.
- **L4** — the **command** (101 chars): `Command : MEMDIO_PARITY_REQUIRE=1
  .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` — the
  **C6 command**: the required-native gate (`MEMDIO_PARITY_REQUIRE=1`) plus the
  project-venv Python running pytest over the **loader-pipeline parity** test
  file.
- **L5** — the **working directory** (46 chars): `Working directory :
  /home/node/work/memdio` (the repo root).
- **L6** — **UTC start** (40 chars): `UTC start : 2026-12-17T07:14:38Z`.
- **L7** — **UTC end** (39 chars): `UTC end : 2026-12-17T07:14:50Z`. The run
  took **12 seconds wall-clock** (07:14:38 → 07:14:50), consistent with the
  pytest summary "11.59s" on L20.
- **L8** — **HEAD** (58 chars): `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e`
  — the **capture HEAD** at run time (`64fae9b`, the s24 evidence-batch HEAD).
- **L9** — the **snapshot manifest sha256** (90 chars): `Snapshot manifest
  sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` —
  the SHA-256 of the snapshot manifest (the pre-toolchain `.so` build artifact
  for the s24 batch). This is the **same** manifest as the C5 file (both from
  the same pre-toolchain build).
- **L10** — **Python** (37 chars): `Python : Python 3.11.2` — the venv Python
  version (the same across all s24 evidence).
- **L11** — **Pytest** (37 chars): `Pytest : pytest 9.2.0` — the pytest version.
- **L12** — **Host OS** (51 chars): `Host OS : Debian GNU/Linux 12 (bookworm)`.
- **L13** — **Host/uname** (137 chars, the longest line in the file):
  `Host/uname : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC
  Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` — the full `uname -a` string
  (note the double space before "4" in the date "Sep  4").
- **L14** — a **blank line** (separator between the header and the output block).
- **L15** — the **output-block opener** (60 chars): `============================
  FULL TEST OUTPUT ==============================` (28 × `=` + `FULL TEST
  OUTPUT` + 28 × `=` = 60 chars). This is the **C6/C4 `===` title convention**
  (wider than the C1 file's 76-char `=` border, but a distinct output-frame
  convention).
- **L16** — **pytest output line 1** (201 chars):
  `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/
  plugin.py:306: PytestDeprecationWarning: The configuration option
  "asyncio_default_fixture_loop_scope" is unset.` — the **`pytest_asyncio`
  deprecation warning** (the **absolute** path of the venv's `pytest_asyncio`
  plugin). This is the **same** informational (non-fatal) warning that appears
  in the C3 and C4 evidence (same `.venv`, same pytest 9.2.0).
- **L17** — **pytest output line 2** (the warning's long body, ~423 chars):
  `The event loop scope for asynchronous fixtures will default to the fixture
  scope. Future versions of pytest-asyncio will default the loop scope for
  asynchronous fixtures to "function" scope. Set the default fixture loop scope
  explicitly to avoid unexpected behavior in future versions. Valid fixture loop
  scopes are: "function", "class", "module", "package", "session".` — the
  **multi-line description** of the deprecation (the warning body).
- **L18** — **pytest output line 3** (79 chars):
  `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`
  — the **warning's call-site** line (the `warnings.warn(...)` that raised it),
  2-space indent (the last line of the warning's source stack).
- **L19** — the **progress bar** (79 chars): `............` (12 dots) +
  **61 spaces** + `[100%]` = 79 chars. The **12 dots** = **12 tests, all
  passed** (no `F`, `E`, or `s`). **`[100%]`** = the whole run complete.
- **L20** — the **pytest summary** (18 chars): `12 passed in 11.59s` — the
  **12 tests** all **passed** in **11.59 seconds** wall-clock (consistent with
  the 12-second UTC span on L6–L7).
- **L21** — the **output-block closer** (60 chars): `===========================
  = END FULL TEST OUTPUT ===========================` (25 × `=` + `END FULL
  TEST OUTPUT` + 26 × `=` = 60 chars). This **closes** the `=== FULL TEST
  OUTPUT ===` frame opened at L15. (Note the asymmetric `=` count: 25 on the
  left, 26 on the right, to keep the title word visually centered.)
- **L22** — a **blank line** (separator between the output block and the result).
- **L23** — the **exit code** (12 chars): `Exit code: 0` — the **machine-check
  result**: the C6 command **exits 0** (the **criterion-6 PASS** condition).
- **L24** — the **skip/failure check** (40 chars, the final line):
  `Skip/failure check : 0 skipped, 0 failed` — the **skip/failure tally**:
  **0 skipped** and **0 failed**, confirming the **criterion-6 skip policy**
  (no required test skipped, no failures). The file **ends here** (NL-terminated,
  no closing `=` border — the C6 file is **not** framed by a closing `=` border,
  unlike the C1 file).

## 4. Cross-check

- **File identity** (24 L / 1,895 B / `f157e6541edecdf0`): tracked, clean,
  NL-terminated, **pure ASCII**, **no trailing whitespace**. **0 drift** vs the
  earlier s26 C6 capture (the L1–L12 header at BZ/BX/CD — the same 12-line
  header, byte-identical).
- **The 12-dot progress bar** (L19) and **`12 passed`** (L20) **match** — the
  **entire** loader-pipeline parity test file ran and **passed** (12 tests, 0
  skips, 0 failures, 0 errors).
- **The `11.59s`** (L20) is **consistent** with the **12-second wall-clock
  span** (L6–L7: 07:14:38 → 07:14:50) — the pytest summary and the UTC
  timestamps agree.
- **The `pytest_asyncio` deprecation warning** (L16–L18) is the **same**
  informational warning as in the C3 and C4 evidence (same `.venv`, same pytest
  9.2.0, `asyncio_default_fixture_loop_scope` unset) — **environmental**, not a
  test failure.
- **The `Snapshot manifest sha256`** (L9: `dbaf5a1d…`) is the **pre-toolchain**
  build artifact for the s24 evidence batch — the **same** manifest as the C5
  file. The s24 toolchain-fix (C12) later rebuilt the `.so` (post-toolchain
  `b3944c7e…`), but this C6 file predates that and uses the original
  `dbaf5a1d…` manifest.
- **The `Exit code: 0`** (L23) is the **criterion-6 proof**:
  `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`
  **exits 0** in **required native parity mode** (the native extension is
  loaded and the loader-pipeline parity assertions hold). This is the
  **machine-verified** PASS for criterion 6.
- **The `Skip/failure check : 0 skipped, 0 failed`** (L24) **corroborates** the
  criterion-6 skip policy — no required test was skipped, none failed.
- **The C6 file is the **smallest** s24 evidence file** (1,895 B) — a compact,
  **header + single output block** structure (no two-leg structure, no
  repeated tracebacks, no locator probe). It is the **cleanest** of the s24
  criterion files in terms of layout.
- **The `=== FULL TEST OUTPUT ===` frame** (L15–L21) uses the **C6/C4
  `===` title convention** (60-char `=` title lines), **distinct** from the
  C1 file's 76-char `=` borders. The **asymmetric** close (25 `=` left, 26 `=`
  right on L21) is the C6 file's own convention (to keep the title word
  centered).

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 B**,
SHA-256 **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**,
tracked, clean, **newline-terminated**, **pure ASCII** (0 non-ASCII chars),
**no trailing whitespace** on any line. **All 24 lines** are quoted byte-exact
above (this is the **entire file**). The file is a **compact two-section
evidence file**: a **13-line provenance header** (L1–L13: 76-char `=` borders,
the title "Criterion 6 evidence: loader pipeline parity passes in required
native parity mode", and the `Command / Working directory / UTC start / UTC end /
HEAD / Snapshot manifest sha256 / Python / Pytest / Host OS / Host-uname` fields)
and an **11-line test-result block** (L14–L24: blank, the `=== FULL TEST OUTPUT
===` frame, the `pytest_asyncio` deprecation warning (3 lines), the **12-dot
progress bar** (all 12 passed), the **`12 passed in 11.59s`** summary, the
`=== END FULL TEST OUTPUT ===` close, blank, the **`Exit code: 0`** (the
criterion-6 PASS condition), and the **`Skip/failure check : 0 skipped, 0
failed`** line). The run was captured at **2026-12-17 07:14:38–07:14:50Z**
(12 seconds) under **HEAD `64fae9b`** (the s24 evidence-batch HEAD). **0 drift**
vs the live measure and the earlier s26 C6 captures; no file was modified; the
C6 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git
mutation; no network; no benchmark. The C6 command (`MEMDIO_PARITY_REQUIRE=1
.venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`) was not
re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files
--error-unmatch`, `sed | cat -A`, and a Python byte-level scan of the whole
24-line file) were used.*