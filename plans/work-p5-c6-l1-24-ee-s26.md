# P5-C6-L1-24-EE-S26

**Task:** Quote all 24 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim (the
whole file is 24 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the
L1-L24 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **twenty-second** s26 cover of the C6 L1-L24 window
(a fresh report under the new task ID `EE`). Twenty-one earlier s26 reports already
exist on disk for the same range (twenty full `-l1-24-` verbatim covers plus one
facts-only variant — all listed with their sizes and SHA-256 prefixes in §4). All
twenty-two covers (including this one) quote the same L1-L24 from the same stable s24
artifact. This report re-derives the table **fresh from the live source** (not re-used
from any earlier report) and re-verifies every row byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Logical lines (`wc -l`) | 24 |
| Bytes (`wc -c`) | 1,895 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **0** (pure ASCII; the two em-dash-free banners and the two blank lines are ASCII) |
| **Trailing-space lines (whole file)** | **0** |
| **Truly-empty lines (whole file)** | **2** — L14 (separator between header and `FULL TEST OUTPUT` frame) and L22 (separator between the frame and the exit/skip lines) |
| **Window size L1-24 (incl. NL)** | 1,895 B (the window is the whole file) |
| **Window non-ASCII** | **0** |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **2** (L14, L22) |
| **Longest line in window** | L17 = **369 c** (the pytest-asyncio deprecation warning body) |
| **Header column width (L4-L13)** | 25 characters — label + spaces + colon (e.g. `Command                  : `) |

## 2. L1-L24, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 24 lines; **2 rows are truly empty** (L14 and L22, each rendered as
`(empty line)`); the remaining 22 rows are non-empty. The file is **pure ASCII** (0
non-ASCII characters anywhere) and has **0 trailing-space lines**. Each row's
backtick-wrapped span is re-verified byte-for-byte against the live source (first and
last backtick indices extracted; the span between them compared to `lines[n-1]`).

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

The window L1-L24 **is the entire file** (24 logical lines / 1,895 B), and it is the
criterion-6 evidence: **loader pipeline parity passes in required native parity
mode**. Structure: an 80-character `=`-bordered title block (L1-L3), a 10-line
**padded-column** header (L4-L13: 25-char label + colon), blank line (L14), a 7-line
`FULL TEST OUTPUT` frame (L15-L21) containing a 2-line pytest-asyncio deprecation
warning (L16-L18) plus the 12-dot `[100%]` progress line (L19) and the `12 passed in
11.59s` result (L20), blank line (L22), and the closing two lines: `Exit code: 0`
(L23) and `Skip/failure check : 0 skipped, 0 failed` (L24).

- **L1** — 80×`=` border (top of the title block).
- **L2** — `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` (82 c — 2 c past an 80-char border) — the title line.
- **L3** — 80×`=` border (bottom of the title block).
- **L4** — `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` (117 c) — the **test command**: pytest with `MEMDIO_PARITY_REQUIRE=1` (required native parity mode — the criterion-6 condition) running `tests/test_loader_pipeline_parity.py` in quiet mode. The label column is exactly 25 characters (`Command` + 18 spaces before the colon).
- **L5** — `Working directory        : /home/node/work/memdio` (49 c) — the cwd (repo root).
- **L6** — `UTC start                : 2026-12-17T07:14:38Z` (47 c) — capture start.
- **L7** — `UTC end                  : 2026-12-17T07:14:50Z` (47 c) — capture end (a **12-second** window).
- **L8** — `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` (67 c) — the s24 capture HEAD `64fae9b` (**not** the live s26 HEAD `e1b9066`; the evidence is a stable s24 artifact under static s26 review).
- **L9** — `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` (91 c) — the snapshot-manifest pin: the **pre-toolchain** manifest `dbaf5a1d…`. C6 was captured at 07:14:38Z, **before** the C12 toolchain-fix build at 07:47:33Z, so it correctly pins the **pre-fix** manifest. (Only the three `-final-s24` files C1/C2/C3 pin the post-toolchain `b3944c7e…`, because those were captured after the fix; C5 pins the same pre-toolchain `dbaf5a1d…`.)
- **L10** — `Python                   : Python 3.11.2` (40 c) — the Python version.
- **L11** — `Pytest                   : pytest 9.2.0` (39 c) — the pytest version.
- **L12** — `Host OS                  : Debian GNU/Linux 12 (bookworm)` (57 c) — the host OS.
- **L13** — `Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` (137 c) — the `uname -a` string; note the **double space** in `Sep  4` (the kernel-build date's day-of-month padding).
- **L14** — **(truly empty line)** — separator between the header and the test-output frame.
- **L15** — `============================= FULL TEST OUTPUT =============================` (76 c) — the **open banner**: 29×`=` + ` FULL TEST OUTPUT ` (18 c) + 29×`=` — **symmetric** (29/29).
- **L16** — `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` (185 c) — the **pytest-asyncio deprecation warning** header.
- **L17** — `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".` (369 c — **the longest line in the file**) — the warning body.
- **L18** — `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (76 c, 2-space indent) — the warning source line.
- **L19** — `............` + 61×` ` + `[100%]` (79 c) — the **pytest progress line**: **12 dots** (one per passed test) followed by the `[100%]` completion marker, i.e. **12 tests, all passed**.
- **L20** — `12 passed in 11.59s` (19 c) — the **result line**: 12 passed in 11.59 s (no failures, no skips, no errors).
- **L21** — `=========================== END FULL TEST OUTPUT ===========================` (76 c) — the **close banner**: 27×`=` + ` END FULL TEST OUTPUT ` (20 c) + 27×`=` — **symmetric** (27/27).
- **L22** — **(truly empty line)** — separator between the frame and the closing two lines.
- **L23** — `Exit code: 0` (12 c) — the **exit code**: `0` (success).
- **L24** — `Skip/failure check       : 0 skipped, 0 failed` (46 c) — the **skip/failure check**: **0 skipped, 0 failed** (same 25-char padded-column convention as L4-L13). **The window ends here** — the file has no lines past L24.

**Result.** **12 passed in 11.59s; exit 0; 0 skipped, 0 failed** — the criterion-6
assertion (loader pipeline parity passes in required native parity mode) is
corroborated.

## 4. Cross-check

- **File identity**: 24 L / 1,895 B / `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` — tracked, clean, **NL-terminated**. **0 drift** vs the live re-measure (re-measured moments ago in this session). This is the **twenty-second** s26 cover of the C6 L1-L24 window: twenty-one earlier s26 covers already exist on disk (twenty full `-l1-24-` verbatim covers — `-bd/-bj/-bk/-bp/-bt/-cb/-cd/-cf/-cp/-cs/-ct/-cu/-cv/-cz/-db/-de/-dh/-dk/-dp/-dt` — plus the facts-only `-facts-ba` variant); all are listed below and all cite the same stable s24 identity.
- **Byte-exactness of the table**: all 24 rows of the table in §2 were re-derived fresh from the live file in this session and re-verified byte-for-byte (first/last backtick extraction; **0 mismatches**). Window = 1,895 B (the whole file).
- **Window statistics**: pure ASCII (0 non-ASCII lines), 0 trailing-space lines, 2 truly-empty lines (L14, L22), longest line L17 (369 c; next longest L13 137 c and L4 117 c). The two banners are symmetric (L15 = 29+18+29; L21 = 27+20+27, both 76 c).
- **Pre-toolchain manifest pin is intentional (not a defect)**: L9 pins `dbaf5a1d…`. The capture time (07:14:38Z) is **before** the C12 toolchain-fix build (07:47:33Z), so the evidence file correctly records the pre-fix manifest. The three `-final-s24` files (C1/C2/C3) pin the post-toolchain `b3944c7e…` because they were captured after the fix; C5 (06:50:49Z) also pins the pre-toolchain `dbaf5a1d…`. No drift across the s24 corpus.
- **12-dot / 12-passed / 0-skipped-0-failed consistency**: L19 shows 12 dots + `[100%]`; L20 says `12 passed`; L24 says `0 skipped, 0 failed`; L23 says `Exit code: 0` — all four statements agree (12 tests, 12 passed, 0 skipped, 0 failed, exit 0).
- **Prior s26 covers of the same window** (all on disk, listed for reproducibility):
  - `work-p5-c6-l1-24-bd-s26.md` (3,097 B, `9d962b5d…`)
  - `work-p5-c6-l1-24-bj-s26.md` (3,097 B, `04803436…`)
  - `work-p5-c6-l1-24-bk-s26.md` (7,529 B, `d92b9522…`)
  - `work-p5-c6-l1-24-bp-s26.md` (2,309 B, `1974c0c2…`)
  - `work-p5-c6-l1-24-bt-s26.md` (3,317 B, `fcece33c…`)
  - `work-p5-c6-l1-24-cb-s26.md` (2,309 B, `891008c4…`)
  - `work-p5-c6-l1-24-cd-s26.md` (21,078 B, `09f15009…`)
  - `work-p5-c6-l1-24-cf-s26.md` (3,236 B, `0f15dc7e…`)
  - `work-p5-c6-l1-24-cp-s26.md` (9,710 B, `9b99b660…`)
  - `work-p5-c6-l1-24-cs-s26.md` (13,859 B, `6213ab6c…`)
  - `work-p5-c6-l1-24-ct-s26.md` (7,994 B, `f95ee39b…`)
  - `work-p5-c6-l1-24-cu-s26.md` (3,236 B, `908ed605…`)
  - `work-p5-c6-l1-24-cv-s26.md` (3,236 B, `d4390363…`)
  - `work-p5-c6-l1-24-cz-s26.md` (3,236 B, `47c61f89…`)
  - `work-p5-c6-l1-24-db-s26.md` (3,236 B, `264b65e3…`)
  - `work-p5-c6-l1-24-de-s26.md` (17,176 B, `3359731d…`)
  - `work-p5-c6-l1-24-dh-s26.md` (3,236 B, `c29a814d…`)
  - `work-p5-c6-l1-24-dk-s26.md` (3,236 B, `531a213b…`)
  - `work-p5-c6-l1-24-dp-s26.md` (3,236 B, `2ecbe835…`)
  - `work-p5-c6-l1-24-dt-s26.md` (3,236 B, `27c98543…`)
  - facts-only variant: `work-p5-c6-l1-24-facts-ba-s26.md` (1,790 B, `87397076…`)

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 logical lines / 1,895 B**,
SHA-256 **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**,
tracked, clean, **NL-terminated**, **pure ASCII** (0 non-ASCII characters), **0
trailing-space lines**, **2 truly-empty lines** (L14, L22). **All 24 lines** are quoted
byte-exact above. The file is the criterion-6 evidence: the 80-char `=`-bordered title
(L1-L3), the 10-line 25-char-padded-column header (L4-L13: command with
`MEMDIO_PARITY_REQUIRE=1 … test_loader_pipeline_parity.py` / cwd / UTC start 07:14:38Z /
UTC end 07:14:50Z / HEAD `64fae9be…` (s24 capture HEAD) / snapshot-manifest pin
`dbaf5a1d…` (pre-toolchain, correct for this capture time) / Python 3.11.2 / pytest
9.2.0 / Debian bookworm / uname with `Sep  4` double-space), the blank line (L14), the
7-line `FULL TEST OUTPUT` frame (L15-L21: symmetric 76-c open banner 29+18+29, the
2-line pytest-asyncio deprecation warning — L16 185 c + L17 369 c + L18 2-space-indented
`warnings.warn` line — the 12-dot `[100%]` progress line, `12 passed in 11.59s`, the
symmetric 76-c close banner 27+20+27), the blank line (L22), `Exit code: 0` (L23) and
`Skip/failure check : 0 skipped, 0 failed` (L24). **12 passed in 11.59s, exit 0, 0
skipped, 0 failed** — the criterion-6 assertion (loader pipeline parity passes in
required native parity mode) is corroborated. **0 drift** vs the live source and the
the twenty-one earlier s26 covers of this window; the recorded `pytest -q` command was
**not**
re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan for
non-ASCII / trailing-space / leading-space / length over the L1-L24 window) were used.*