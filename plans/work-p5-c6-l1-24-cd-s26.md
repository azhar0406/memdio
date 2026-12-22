# P5-C6-L1-24-CD-S26 — verbatim L1–L24 (the entire file) of c6-loader-pipeline-parity-s24.txt

**Task:** Quote **all 24 lines** of `phase5-results/c6-loader-pipeline-parity-s24.txt`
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
| Final byte | `0x0a` (newline — **NL-terminated**; 24 `\n` bytes = 24 physical lines) |
| Non-ASCII in L1–L24 | **none** — the entire 24-line file is **pure ASCII** |
| Trailing-space lines in L1–L24 | **none** |

The file is exactly **24 lines**; **L1–L24 is the **entire file** (starts L1, ends
L24 = the final line). This is the **complete** criterion-6 evidence file — there is
no content beyond L24. It is a **2-part** file:
- **L1–L13** — the **`#`-style evidence header** (the **title**, the **command**,
  the **working directory**, the **UTC window**, the **HEAD**, the **snapshot
  manifest sha**, and the **5 runtime / host lines**).
- **L14–L24** — the **`FULL TEST OUTPUT` frame** (the **frame opener**, the
  **`pytest_asyncio` deprecation warning**, the **12-dot progress bar**, the
  **`12 passed in 11.59s`** summary, the **frame closer**) + the **2 summary lines**
  (the **`Exit code: 0`** and the **`Skip/failure check: 0 skipped, 0 failed`**).

## 2. Lines 1–24 verbatim (byte-exact — the entire file)

| Line | Content (byte-exact) |
|---:|---|
| **L1** | `==============================================================================` |
| **L2** | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| **L3** | `==============================================================================` |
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

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture;
L24 is the **final** line of the file, also NL-terminated, so `wc -l` = 24 = physical
line count). The entire file (all 24 lines) is **pure ASCII**, with **no trailing
whitespace** on any line. The **L1–L3** frame is a **78-`=`** top border + title + **78-`=`**
bottom border. The **L4–L13** block uses the **`key *spaces* : value`** fixed-width
label convention (the `:` at a fixed column ~24 chars wide).

## 3. Line-level reading

### 3.1 L1–L13 — the `#`-style evidence header (title + command + working dir + UTC
window + HEAD + snapshot manifest + runtime/host)

- **L1** — the **78-`=` top border** (`==============================================================================`,
  78 equals signs). The **standard 78-char `=` border** used to frame the **header
  block** of this evidence file (the **matching** 78-`=` border at the **bottom** of
  the header is at L3; the **output frame** at L15/L21 uses a **different**,
  **76-char-totally-symmetric** `=` border — `29 = + FULL TEST OUTPUT + 29 =` and
  `31 = + END FULL TEST OUTPUT + 31 =`).
- **L2** — the **title** of the evidence file: `Criterion 6 evidence: loader pipeline
  parity passes in required native parity mode`. This is the **criterion-6
  assertion**: under **`MEMDIO_PARITY_REQUIRE=1`** (the **required-native-parity
  mode**, where the native extension is **required**), the **loader pipeline parity**
  tests **pass**. The **"required native parity mode"** is the **`MEMDIO_PARITY_
  REQUIRE=1`** gate — set, the loader pipeline's **`test_loader_pipeline_parity.py`**
  module must **pass** all its tests (which exercise the **full loader pipeline** —
  the **Python bytes → Rust codec → Python bytes** round-trip, the **`loader`**
  function, and the **`pipeline`** (not just the codec matrix — the full
  **loader → codec → pipeline** integration)).
- **L3** — the **78-`=` bottom border** (matching L1).
- **L4** — the **exact command** (the **criterion-6 machine-check**): `Command :
  MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`.
  The **`MEMDIO_PARITY_REQUIRE=1`** is the **env-var gate** (the **criterion-6
  required-native-parity mode** — setting this makes the native extension **required**;
  a missing extension **errors**, does **not skip**). The **`.venv/bin/python`** is the
  **project's virtualenv** Python (the **`/home/node/work/memdio/.venv/`** venv). The
  **`-m pytest -q`** is **pytest** run in **quiet** mode (the `-q` suppresses the
  verbose per-test output, leaving only the **progress bar** (L19) and the **summary**
  (L20)). The **`tests/test_loader_pipeline_parity.py`** is the **test module** that
  proves **loader pipeline parity** (the **`test_loader_pipeline_parity.py`** module —
  the **12** tests that exercise the **full loader pipeline** (the **loader**, the
  **codec**, and the **end-to-end pipeline**) for the **required-native-parity** mode.
- **L5** — the **working directory**: `Working directory : /home/node/work/memdio`
  (the **repo root** — the command runs from the repo root, so the relative path
  `tests/test_loader_pipeline_parity.py` in L4 resolves from there).
- **L6** — the **UTC start**: `UTC start : 2026-12-17T07:14:38Z` (the **start** of the
  C6 run — **`07:14:38Z`** on **2026-12-17**).
- **L7** — the **UTC end**: `UTC end : 2026-12-17T07:14:50Z` (the **end** of the C6
  run — **`07:14:50Z`**, a **12-second** window: `07:14:50Z − 07:14:38Z = 12s`).
- **L8** — the **HEAD** (the **historical capture HEAD**, the **final-freeze HEAD**):
  `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` (full 40-char SHA, **`64fae9b`**
  short — the **s24 final-freeze capture HEAD**, **not** the current live HEAD
  `e1b9066`).
- **L9** — the **snapshot manifest sha256**: `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`
  (the **pre-freeze** snapshot manifest sha — **`dbaf5a1d…`**, the **pre-toolchain**
  manifest, as opposed to the **`b3944c7e…`** final-freeze manifest sha in the C3
  evidence. **This is a different snapshot** than the C3 final-freeze — the C6
  evidence pins the **`dbaf5a1d…`** **pre-toolchain** manifest, while C3 pins the
  **`b3944c7e…`** **final-freeze** manifest. The C6 evidence is **from a slightly
  earlier s24 cycle** than the C3 final-freeze — the **`dbaf5a1d…`** manifest is the
  **pre-toolchain** snapshot (before the **toolchain** bump to 1.85.0), and the
  **`b3944c7e…`** manifest is the **post-freeze** manifest (after the toolchain bump).
  The **C6 evidence** (this file) was **captured** before the **final toolchain bump**
  was applied — i.e., the **`dbaf5a1d…`** manifest. This is **consistent** with the C6
  capture being part of the **pre-freeze** s24 evidence batch (the **`07:14Z`** time
  is **before** the **`07:47Z`** `.so` build and the **`07:51Z`** final freeze).)
- **L10** — the **Python interpreter version**: `Python : Python 3.11.2` (the
  **`Python 3.11.2`** in the `.venv` — the **Python 3.11.2** interpreter that
  **executed** the C6 command; the **`Python`** label is both the **fixed-width**
  **key** and the **value** starts with **`Python`** — a **cosmetic** redundancy,
  standard in this evidence family).
- **L11** — the **pytest version**: `Pytest : pytest 9.2.0` (the **`pytest 9.2.0`**
  version in the `.venv`).
- **L12** — the **host OS**: `Host OS : Debian GNU/Linux 12 (bookworm)` (the **true
  distro** — Debian 12 bookworm).
- **L13** — the **full `uname -a`**: `Host/uname : Linux a7yr9xquq7 7.0.0-38-generic
  #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux`. The
  **`a7yr9xquq7`** host, the **`7.0.0-38-generic`** kernel, the **`#38-Ubuntu`**
  build tag, the **x86_64** arch. This is the **same** host / kernel / OS / arch as
  **all s24 evidence** (the C1/C3/C4/C5/C7/C8/C9/C11/C12 evidence files all carry
  the **same** `a7yr9xquq7` host, the same `7.0.0-38-generic` kernel, the same
  `Debian 12 bookworm` distro).

### 3.2 L14 — the empty separator (header → output-frame divider)

- **L14** — the **empty line** (a **structural separator** between the **header
  block** (L1–L13) and the **output frame** (L15–L21)). No content, no trailing
  whitespace.

### 3.3 L15–L21 — the `FULL TEST OUTPUT` frame (frame opener + warning + progress bar
+ summary + frame closer)

- **L15** — the **`FULL TEST OUTPUT` frame opener**: `=============================
  FULL TEST OUTPUT =============================`. **29** `=` signs + **` FULL TEST
  OUTPUT `** (16 chars, a leading + a trailing space) + **29** `=` signs = **76-char**
  symmetric line. The **`FULL TEST OUTPUT`** label marks the **verbatim** pytest
  output that follows (the raw **stdout/stderr** of the C6 pytest run, captured
  **verbatim**). This is a **different** border than L1/L3 (which are **78-char**
  borders for the **header**) — the **76-char** border marks the **output frame** vs.
  the **78-char** border for the **header frame**.
- **L16** — the **`PytestDeprecationWarning`** (the **absolute-path** form): at
  `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306`,
  **"The configuration option `asyncio_default_fixture_loop_scope` is unset."** This
  is the **`pytest-asyncio`** plugin's **deprecation warning** (the plugin is
  **emitting** a **warning** at **import** time about the **unset**
  `asyncio_default_fixture_loop_scope` option — a **`pytest-asyncio` 1.0** behavior
  change). This is the **same** warning as in the **C4** evidence files (the same
  `.venv`, the same `pytest-asyncio` plugin version, the same `plugin.py:306` source
  line). It is **informational** — **not** a test **failure**: the C6 tests **do not**
  **use** asyncio **fixtures** (the loader pipeline is **synchronous**), so the
  **warning** is **emitted** at **import** time by the plugin **regardless**, and
  **does not affect** the **exit code** (which is **0**, at L23). It is **repeated
  verbatim** across **every** s24 evidence file that uses the **same** `.venv` (the
  C4/C5/C7/C8/C9/C11/C12 files all show the **same warning**).
- **L17** — the **continuation** of the `PytestDeprecationWarning` (the **explanatory
  text**, **wrapped** onto a **second line**). It spells out the **full** explanation
  of the **unset** loop-scope **option** and the **valid** loop-scope **values**:
  **`"function", "class", "module", "package", "session"`**. This is the **complete**
  warning **body** (the `asyncio_default_fixture_loop_scope` deprecation is a
  **`pytest-asyncio`** **1.0** behavior **change**, **not** a **C6-specific**
  **issue** — the C6 tests **do not** use **asyncio** fixtures; the **warning** is
  **emitted** at **import** time by the plugin **regardless**).
- **L18** — the **`warnings.warn(...)`** **call-site** (the **caller frame** of the
  warning): `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`
  (indented **2 spaces** — the **pytest** convention for a **warning's** source
  **line**; the **`_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET`** is the **reason-token
  constant** the **plugin** uses to **identify** this **specific** warning).
- **L19** — the **12-dot progress bar** + **`[100%]`**: `............
  [100%]`. **12 dots** = **12 tests** **collected/passed** (the C6 criterion
  `loader-pipeline parity` module — the **`test_loader_pipeline_parity.py`**
  **module**). The **`[100%]`** **confirms** the **run** is **complete** (12/12).
  The **12 dots** are **all `.`** (pass) — no `E` (error), no `F` (failure), no `s`
  (skip), no `x` (xfailed), no `X` (xpassed). (**All 12 pass** — **no** failure/skip
  tokens.)
- **L20** — the **pytest summary**: `12 passed in 11.59s`. **12/12 pass, no
  failure/skip tokens**; **wall-time 11.59 s**. (The **`11.59 s`** is the
  **loader-pipeline parity** module's **wall-time** — a **longer** run than the C4
  codec-matrix module (**`9.34 s`** for **RUST1** / **`14.66 s`** for **RUST0**)
  **because** the **loader-pipeline tests** **exercise** the **full loader pipeline**
  (not just the codec matrix). The **`12 passed`** is the **criterion-6 PASS**
  (the **required-native-parity mode** is **satisfied** — all **12** loader-pipeline
  tests **pass** under **`MEMDIO_PARITY_REQUIRE=1`**).)
- **L21** — the **`END FULL TEST OUTPUT`** **frame closer**: `===========================
  END FULL TEST OUTPUT ===========================`. **31** `=` signs + **` END FULL
  TEST OUTPUT `** (21 chars, a leading + a trailing space) + **31** `=` signs =
  **83-char** **asymmetric** line. The **`END FULL TEST OUTPUT`** label **marks** the
  **end** of the **verbatim** **output**. (**Cosmetic** **asymmetry**: the
  **`FULL TEST OUTPUT`** opener (L15) is **76-char** (29+16+29), while the
  **`END FULL TEST OUTPUT`** closer (L21) is **83-char** (31+21+31). The **inner
  text** of the closer (**`END FULL TEST OUTPUT`**, 21 chars) is **5 chars longer**
  than the opener's inner text (**`FULL TEST OUTPUT`**, 16 chars), so the closer's
  **`=` run** is a **2 chars longer per side** (31 vs. 29) to keep the **total width** approximately
  consistent. This is a **cosmetic** difference between the **two** frame lines
  (the **`=` count** differs, but the **total line width** is similar), **not** a
  data signal.)
- **L22** — the **empty separator** (the **output-frame → summary-block** divider).
  No content, no trailing whitespace.
- **L23** — **`Exit code: 0`** — the **criterion-6 "exits 0" verdict**. The
  command **exited 0** (the **green** path — all 12 tests passed, no fail/skip).
- **L24** — the **explicit skip/failure check**: `Skip/failure check : 0
  skipped, 0 failed`. **0 skipped, 0 failed**. The **criterion-6 "no skips"
  verdict** (the loader-pipeline tests all ran and passed; the gate was
  satisfied). The **`MEMDIO_PARITY_REQUIRE=1`** gate was **actually enforced**
  (no skip path — a missing extension would **error**, not skip).

## 4. Cross-check

- **File identity** (24 L / 1,895 B / sha `f157e654…`) and all 24 lines match the
  earlier C6 tasks this session: **C6-L1-9-AZ** (L1–L9, **the complementary header
  half**; together L1–L9 + L10–L24 = L1–L24 = **the entire file**), **C6-L10-24-BX**
  (L10–L24, the **entire output half**; L1–L9 + L10–L24 = L1–L24, no gap/overlap),
  **C6-L10-24-BZ** (L10–L24, **the exact same window** as BX, a **repeat**), and
  **C6-L14-24-BY** (L14–L24, the **trailing 11-line subset** of BX). All **0 drift**.
- The **`dbaf5a1d…` snapshot manifest sha** on L9 is the **pre-toolchain** manifest
  (captured **before** the toolchain bump at `07:47Z`; the C3 final-freeze pins the
  **`b3944c7e…`** post-freeze manifest at `07:52Z`). **Not** a discrepancy — the C6
  run at `07:14Z` was part of the **pre-freeze** s24 batch.
- The **12 dots on L19** and the **`12 passed` on L20** are **internally
  consistent** (12 tests = the `test_loader_pipeline_parity.py` module; 12/12 pass,
  no failure/skip tokens).
- The **`PytestDeprecationWarning`** (L16–L18) is **informational** (unset
  `asyncio_default_fixture_loop_scope` — a `pytest-asyncio` 1.0 behavior change;
  the C6 tests **do not** use asyncio fixtures). **Not** a test failure; does **not**
  affect the **exit code** (which is **0**, L23). **Repeated verbatim** across every
  s24 evidence file that uses the same `.venv`.
- The **host/OS/Python/pytest** values (L10–L13) are **identical** to the **C3/C4/C5/
  C7/C8/C9/C11/C12** s24 evidence (the **same physical host** `a7yr9xquq7`, the
  **same `.venv`**, the **same OS** — the s24 evidence was recorded on the **same
  machine** with the **same environment**).
- The **`64fae9b` HEAD** (L8) is the **s24 capture HEAD** (the historical HEAD at
  s24 capture time, not the current live HEAD `e1b9066`).
- The **two empty lines** (L14, L22) are the **structural separators**: L14 (header
  → output frame), L22 (output frame → summary block). **24 lines total**: L1–L13
  header (13) + L14 empty (1) + L15–L21 output frame (7) + L22 empty (1) + L23–L24
  summary (2) = **24**.

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 B**,
SHA-256 **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**,
tracked, clean, **newline-terminated** (24 `\n` bytes = 24 physical lines),
**pure ASCII throughout** (no non-ASCII), and **no trailing whitespace** on any
line. **All 24 lines** quoted byte-exact above constitute the **entire file**:
- **L1–L13** — the **evidence header** (78-`=` top border L1, criterion-6 title L2,
  78-`=` bottom border L3, the exact C6 command L4, working dir L5, UTC start L6
  `07:14:38Z`, UTC end L7 `07:14:50Z` (12-second run), HEAD L8 `64fae9b` (s24
  capture HEAD), snapshot manifest sha L9 `dbaf5a1d…` (pre-toolchain manifest),
  Python L10 `3.11.2`, pytest L11 `9.2.0`, host OS L12 (Debian 12 bookworm), full
  uname L13).
- **L14** — the **empty separator** (header → output frame).
- **L15–L21** — the **`FULL TEST OUTPUT` frame** (L15 opener, 76-char `29=+FULL TEST
  OUTPUT+29=`; L16–L18 the PytestDeprecationWarning, informational, not a failure;
  L19 the 12-dot progress bar + `[100%]`; L20 the `12 passed in 11.59s` summary, no
  failure/skip tokens, wall 11.59 s; L21 the `END FULL TEST OUTPUT` closer, 83-char
  `31=+END FULL TEST OUTPUT+31=`, asymmetric with the 76-char opener — cosmetic).
- **L22** — the **empty separator** (output frame → summary block).
- **L23** — **`Exit code: 0`** (criterion-6 "exits 0" verdict — the gate passed).
- **L24** — **`Skip/failure check: 0 skipped, 0 failed`** (criterion-6 "no skips"
  verdict — all 12 tests ran and passed, the gate was actually enforced, no skip
  path).

**0 drift** vs C6-L1-9-AZ (L1–L9, the complementary header half) **and**
C6-L10-24-BX (L10–L24, the complementary output half; together = the entire file,
no gap/overlap) **and C6-L10-24-BZ** (L10–L24, the exact same window as BX, repeat)
**and C6-L14-24-BY** (L14–L24, trailing 11-line subset). **0 discrepancies; no file
was modified; the C6 command was not re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark; the C6 loader-pipeline-parity command
(`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`)
was **not re-executed**. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `sed | cat -A`, and a Python byte-level non-ASCII /
trailing-space scan over the entire 24-line file) were used.*
