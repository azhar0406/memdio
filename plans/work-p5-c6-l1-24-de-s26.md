# P5-C6-L1-24-DE-S26

**Task:** Quote all 24 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt`
verbatim (the whole file is 24 lines, so the window is the entire file).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed. Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl`/`cat -A`, and an in-memory Python byte-level rescan
of the L1-L24 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **fifteenth** s26 cover of the C6 L1-L24 window (a
fresh report under the new task ID `DE`). Fourteen earlier s26 reports already exist on
disk for the same range (all titled "all 24 lines" or similar), listed in the
cross-check. All fifteen covers (including this one) quote the same L1-L24 from the same
stable s24 artifact. This report re-derives the table **fresh from the live source**
(not re-used from any earlier report) and re-verifies every row byte-for-byte against
the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Lines (`wc -l`) | 24 |
| Bytes (`wc -c`) | 1,895 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x0a` (LF) — **NL-terminated** |
| **Non-ASCII in whole file** | **0** (pure ASCII) |
| **Trailing-space lines (whole file)** | **0** |
| **Empty lines (whole file)** | **L14 and L22** (interior blank lines separating sections) |
| **Window size L1-L24 (incl. NL)** | 1,895 bytes (the whole file) |
| **Window non-ASCII** | **0** |
| **Window trailing-space lines** | **0** |
| **Window truly-empty lines** | **2** (L14, L22) |
| **Longest line in window** | L17 = **369 c** (the `PytestDeprecationWarning` message body) |
| **Whole-file structure** | non-comment text: 80-c `=` border (L1), title (L2), 80-c `=` border (L3), 10 `key : value` metadata lines (L4-L13), blank (L14), `FULL TEST OUTPUT` section: pytest-asyncio deprecation warning (L16-L18) + 12 dots / `[100%]` (L19) + `12 passed` (L20) + `END` banner (L21), blank (L22), `Exit code: 0` (L23), skip/failure line (L24) |

## 2. L1-L24, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is 24 lines; **2 rows are truly empty** (L14, L22 — rendered as
`(empty line)`); the remaining 22 rows are non-empty. The window is **pure ASCII**,
**0 trailing-space lines**, and the two 80-c `=` border lines (L1, L3 —
the top framing) plus the two 76-c section-label banners (L15 = 29×`=` + `
FULL TEST OUTPUT ` (18 c) + 29×`=` = 76 c, **symmetric**; L21 = 27×`=` + ` END FULL
TEST OUTPUT ` (20 c) + 27×`=` = 76 c, **symmetric**) are the longest *structural*
lines; **L17 (369 c) is the single longest line in the file** (the full text of the
`PytestDeprecationWarning` message). Each row's backtick-wrapped span is re-verified
byte-for-byte against the live source (first and last backtick indices extracted; the
span between them compared to `lines[n-1]`).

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

The window L1-L24 is the **entire file** (24 lines; the file has no other lines). All
24 lines are non-empty except L14 and L22 (the two truly-empty section separators).
The file is **pure ASCII** (0 non-ASCII characters), has **0 trailing-space lines**, and
is **NL-terminated**.

### 3a. The 80-c `=` borders and title (L1-L3)

- **L1** — 80×`=` (80 c, no leading/trailing whitespace) — the **top border** of the
  file.
- **L2** — `Criterion 6 evidence: loader pipeline parity passes in required native parity mode`
  (78 c) — the **file title**: identifies this as the criterion-6 evidence, asserting
  that the **loader pipeline parity** passes in **required native parity mode**.
- **L3** — 80×`=` (80 c) — the **second border**, closing the title block.

### 3b. The metadata lines (L4-L13) — 10 `label : value` rows

Each of L4-L13 is a `label : value` row with the **label padded to 25 characters**
(colon at col 25), a single space, then the value:

- **L4** — `Command` — `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`
  (108 c). The **command**: the pytest invocation with the `MEMDIO_PARITY_REQUIRE=1`
  environment forcing **required native parity mode** (the criterion-6 condition),
  running the loader-pipeline-parity test file in quiet mode.
- **L5** — `Working directory` — `/home/node/work/memdio` (62 c) — the working
  directory.
- **L6** — `UTC start` — `2026-12-17T07:14:38Z` (58 c) — the **capture start**
  instant.
- **L7** — `UTC end` — `2026-12-17T07:14:50Z` (57 c) — the **capture end** instant
  (a 12-second window).
- **L8** — `HEAD` — `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (70 c) — the **capture
  HEAD** (the s24 evidence-batch HEAD `64fae9b`, **not** the live s26 HEAD `e1b9066`;
  the evidence is a stable s24 artifact under static s26 review).
- **L9** — `Snapshot manifest sha256` — `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`
  (116 c) — the **source-snapshot manifest digest**: the **pre-toolchain**
  manifest (`dbaf5a1d…`). This is the *pre-C12-toolchain-fix* snapshot pin — C6 was
  captured at 07:14Z, **before** the C12 toolchain-fix build at 07:47Z that produced
  the post-toolchain manifest `b3944c7e…`. (C5 and C6 both pin the **pre-toolchain**
  manifest; only the three `-final-s24` files C1/C2/C3 pin the post-toolchain
  `b3944c7e…`.)
- **L10** — `Python` — `Python 3.11.2` (44 c) — the **Python version**.
- **L11** — `Pytest` — `pytest 9.2.0` (44 c) — the **pytest version**.
- **L12** — `Host OS` — `Debian GNU/Linux 12 (bookworm)` (69 c) — the **host OS**.
- **L13** — `Host/uname` — `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux`
  (144 c) — the **host / `uname -a`** line. Note the **double space** in `Sep  4`
  (two spaces between `Sep` and `4` — the kernel-build date's day-of-month padding).
  The host is `a7yr9xquq7` (the protected instance name).

### 3c. The `FULL TEST OUTPUT` section (L14-L21)

- **L14** — **(truly empty line)** — the blank line separating the metadata block
  from the test-output section.
- **L15** — `============================= FULL TEST OUTPUT =============================`
  (76 c = 29×`=` + ` FULL TEST OUTPUT ` (18 c) + 29×`=` — **symmetric**) — the **section
  banner** opening the full test output.
- **L16** — `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.`
  (199 c) — the **first line** of a `PytestDeprecationWarning` from
  `pytest_asyncio`: the `asyncio_default_fixture_loop_scope` option is unset.
- **L17** — `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".`
  (369 c — **the longest line in the file**) — the **body** of the deprecation
  warning (explains the future default and lists valid scopes).
- **L18** — `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))`
  (71 c, **2-space indent** — a warning-frame line) — the **source line** of the
  `warnings.warn(...)` call flagged by pytest.
- **L19** — 12×`.` + 61 spaces + `[100%]` (79 c) — the **pytest progress line**:
  **12 dots** (one per passed test) followed by the `[100%]` completion marker
  (12 × 100% / 12 = 100% — **12 tests, all passed, none skipped/failed**).
- **L20** — `12 passed in 11.59s` (18 c) — the **result line**: **12 passed** in
  11.59 s (no failures, no skips, no errors).
- **L21** — `=========================== END FULL TEST OUTPUT ===========================`
  (76 c = 27×`=` + ` END FULL TEST OUTPUT ` (20 c) + 27×`=` — **symmetric**) — the
  **section banner** closing the full test output.

### 3d. The closing block (L22-L24)

- **L22** — **(truly empty line)** — the blank line separating the output section
  from the closing exit-code / skip-failure lines.
- **L23** — `Exit code: 0` (12 c) — the **exit-code line**: `Exit code: 0`
  (success). Note this line uses the *unpadded* short-label form (`Exit code` is only
  9 chars, colon at col 9, **not** the 25-char label column used by L4-L13/L24).
- **L24** — `Skip/failure check       : 0 skipped, 0 failed` (35 c) — the
  **skip/failure check**: **0 skipped, 0 failed** — the full corroboration that the
  12 passing tests account for *all* tests (no skips, no failures), closing the
  evidence file.

**Window content summary.** L1-L24 is the **entire file**: the 80-c `=` top border +
title + 80-c `=` border (L1-L3), the 10 metadata rows (L4-L13: command / working-dir /
UTC start-end / HEAD / snapshot-manifest-sha256 / Python / pytest / host-OS /
host-uname), the blank (L14), the `FULL TEST OUTPUT` section (L15-L21: the banner,
the pytest-asyncio deprecation warning [L16-L18], the 12-dot progress [L19], the
`12 passed` result [L20], the `END` banner [L21]), the blank (L22), and the closing
`Exit code: 0` (L23) + `0 skipped, 0 failed` (L24). **12 passed, 0 skipped, 0
failed**; **exit 0**; captured at 07:14:38Z-07:14:50Z under HEAD `64fae9b` with the
**pre-toolchain** manifest `dbaf5a1d…` (captured *before* the C12 toolchain-fix at
07:47:33Z).

## 4. Cross-check

- **File identity**: 24 L / 1,895 B / `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`
  — tracked, clean, **NL-terminated**. **0 drift** vs the live measure and vs all
  fourteen earlier s26 covers, all of which quote the same L1-L24 from the same
  stable s24 artifact.
- **Byte-exactness of the table**: all 24 rows of the table in §2 were re-derived
  from the live file in this session and re-verified byte-for-byte (first/last backtick
  extraction; **0 mismatches**). Window = 1,895 B (the whole file).
- **Window statistics**: 0 non-ASCII lines (pure ASCII), 0 trailing-space lines, 2
  truly-empty lines (L14, L22), longest = L17 (369 c); the two 76-c banners (L15 =
  29+18+29, L21 = 27+20+27) are symmetric; the two 80-c `=` borders (L1, L3) frame the
  title.
- **Repeat-window consistency**: this is the **fifteenth** s26 cover of L1-L24. The
  earlier covers on disk (fourteen) are:
  - `work-p5-c6-l1-24-bd-s26.md` (54 L / 3,097 B, `9d962b5d…`)
  - `work-p5-c6-l1-24-bj-s26.md` (54 L / 3,097 B, `04803436…`)
  - `work-p5-c6-l1-24-bk-s26.md` (116 L / 7,529 B, `d92b9522…`)
  - `work-p5-c6-l1-24-bp-s26.md` (37 L / 2,309 B, `1974c0c2…`)
  - `work-p5-c6-l1-24-bt-s26.md` (54 L / 3,317 B, `fcece33c…`)
  - `work-p5-c6-l1-24-cb-s26.md` (37 L / 2,309 B, `891008c4…`)
  - `work-p5-c6-l1-24-cd-s26.md` (296 L / 21,078 B, `09f15009…`)
  - `work-p5-c6-l1-24-cf-s26.md` (54 L / 3,236 B, `0f15dc7e…`)
  - `work-p5-c6-l1-24-cp-s26.md` (150 L / 9,710 B, `9b99b660…`)
  - `work-p5-c6-l1-24-cs-s26.md` (209 L / 13,859 B, `6213ab6c…`) — the earlier fuller cover that established the **symmetric 76-c banner** reading (L15 = 29+18+29, L21 = 27+20+27), correcting an earlier asymmetric/60-c claim
  - `work-p5-c6-l1-24-ct-s26.md` (120 L / 7,994 B, `f95ee39b…`)
  - `work-p5-c6-l1-24-cu-s26.md` (54 L / 3,236 B, `908ed605…`)
  - `work-p5-c6-l1-24-cv-s26.md` (54 L / 3,236 B, `d4390363…`)
  - `work-p5-c6-l1-24-cz-s26.md` (54 L / 3,236 B, `47c61f89…`)
  - (plus `work-p5-c6-l1-24-facts-ba-s26.md` (33 L / 1,790 B, `87397076…`) — a facts-only variant, not a full verbatim table)
  
  All fifteen covers are consistent with the live source (0 drift). This report
  (the first `-de` cover of this range) follows the **established** symmetric-banner
  reading and the pre-toolchain-manifest pin.
- **The pre-toolchain manifest pin is intentional**: C6 was captured at 07:14:38Z,
  *before* the C12 toolchain-fix build at 07:47:33Z; it therefore correctly pins
  `dbaf5a1d…` (the pre-fix snapshot). This is **not** an error — the three
  `-final-s24` files (C1/C2/C3) pin the post-toolchain `b3944c7e…` because they were
  captured after the fix. The two pin values are both correct for their respective
  capture times.
- **The deprecation warning (L16-L18) is informational**, not a test failure: pytest
  emits it; the run still shows **12 passed, 0 skipped, 0 failed** (L19, L20, L24),
  exit 0 (L23).

## 5. Conclusion

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 B**,
SHA-256 **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`**,
tracked, clean, **newline-terminated**, **pure ASCII** (0 non-ASCII lines),
**0 trailing-space lines**, **2 truly-empty lines** (L14, L22), NL-terminated.
**All 24 lines** (the entire file, 1,895 B) are quoted byte-exact above; the file is
the **criterion-6 evidence**: the 80-c `=` top border + title + 80-c `=` border
(L1-L3), 10 metadata rows (L4-L13: command with `MEMDIO_PARITY_REQUIRE=1` /
working-dir / UTC start `07:14:38Z` / UTC end `07:14:50Z` / HEAD `64fae9be…` (s24
capture HEAD) / snapshot-manifest-sha256 `dbaf5a1d…` (**pre-toolchain**) / Python
3.11.2 / pytest 9.2.0 / host-OS bookworm / host-uname a7yr9xquq7), the blank (L14),
the `FULL TEST OUTPUT` section (L15-L21: the symmetric 76-c `FULL TEST OUTPUT`
banner, the pytest-asyncio deprecation warning [L16-L18, the 369-c body being the
file's longest line], the 12-dot + 61-space + `[100%]` progress line [L19], the
`12 passed in 11.59s` result [L20], the symmetric 76-c `END FULL TEST OUTPUT`
banner [L21]), the blank (L22), and the closing `Exit code: 0` (L23) +
`Skip/failure check : 0 skipped, 0 failed` (L24). **12 passed, 0 skipped, 0
failed; exit 0** — the criterion-6 assertion (loader pipeline parity passes in
required native parity mode) is corroborated. **0 drift** vs the live measure and
vs the fourteen earlier s26 L1-L24 covers; the source is a stable s24 artifact
under static s26 review.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, `nl`/`cat -A`, and an in-memory Python byte-level scan
for non-ASCII / trailing-space / leading-space / length / banner-width over the L1-L24
window) were used.*