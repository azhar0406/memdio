# WORK — all 11 lines verbatim of c8-native-green-run.txt (s26-BU)

**Task:** quote all 11 lines verbatim of `phase5-results/c8-native-green-run.txt` (whole file).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run (the pytest command quoted below
is evidence text, not a check executed here).

**Capture:** 2026-12-17T18:38:20Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c8-native-green-run.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,212 B** |
| Lines | **11 lines** (`wc -l` = 11 = `splitlines()`; newline-terminated) — the whole file |
| SHA-256 | **`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`** |
| MD5 | `277d730f7e5d9b53ec856ebe4e9fb196` |
| Git blob / commit / mtime / mode | `441bd6c8e1c0a8465263fd37996988de96f41b47` / `dfdef82` / 2026-12-17T03:35:21Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 4 byte-identical copies: the live file plus three snapshot copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

## L1–11 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|#UTC 2026-12-17T03:34:42Z
2|# CMD: MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py
3|# --- successful native run (memdio_rs wheel installed) ---
4|/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
5|The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
6|
7|  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
8|........................................................................ [ 88%]
9|.........                                                                [100%]
10|81 passed in 38.12s
11|# exit: 0
```

All 11 lines' content bytes (UTF-8, excluding LF) sum to **1,201 B** (plus 11 LF = 1,212 B). L1 uses
a `#UTC` marker without a following space; L2–L3 and L11 use `# ` comment markers; L4–L5 are the raw
warning text at column 0; L6 is empty; L7 has a **2-space indent**; L8–L10 are the pytest progress /
result lines at column 0. The file is pure ASCII.

The file is the criterion-8 **green control** evidence (native `memdio_rs` wheel installed): L1 the
UTC stamp; L2 the exact command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q` over five test
files (`test_native_python_byte_parity.py`, `test_codec_determinism.py`, `test_codec_parity_matrix.py`,
`test_loader_pipeline_parity.py`, `test_rust_dsp_cross_language.py`); L3 the
`--- successful native run (memdio_rs wheel installed) ---` banner; L4–L7 a pytest-asyncio
`PytestDeprecationWarning` (`asyncio_default_fixture_loop_scope` unset) with its two-space-indented
`warnings.warn(...)` source line; L8–L9 the progress lines ending `[ 88%]` and `[100%]`; L10
`81 passed in 38.12s`; L11 `# exit: 0`. The paired **red leg** is `c8-red-leg-scratch-venv.txt`
(35,134 B / 634 lines, SHA `c2c29cfb…97a46`), which fails with exit 1 when the native wheel is absent.

## Byte-exact verification

A programmatic diff of all 11 quoted lines against the source `splitlines()` confirms **L1–L11 are
byte-exact**, including the `#UTC` marker on L1, the 241-byte command line (L2), the full 429-byte
warning paragraph (L5), the empty L6, the two-space indent on L7, the progress lines ending
`[ 88%]` and `[100%]` (L8/L9; 72 and 9 dots respectively),
the exact `81 passed in 38.12s` timing (L10) and `# exit: 0` (L11). Line count confirmed two ways:
`wc -l` = 11 and `splitlines()` = 11. The whole file is quoted; no lines omitted.

## Consistency with existing reports

- Identity (1,212 B / 11 lines / SHA `49e12730…d057f` / MD5 `277d730f…fb196` / blob `441bd6c8` /
  `dfdef82` / mtime 03:35:21Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-header-s26.md:14`, `review-work-p5-c8-evidence-sha-s26.md:11`,
  `review-work-p5-c8-files-s26.md:9`, `work-p5-c8-approval-facts-bp-s26.md:11`,
  `work-p5-c8-approval-repro-au-s26.md:11`, `work-p5-c8-approval-status-check-s26.md:32`,
  `work-p5-c8-approval-status-s26.md:30,79`, `work-p5-c8-evidence-facts-aq-s26.md:19`, and the prior
  whole-file reports `work-p5-c8-green-l1-11-bd-s26.md` / `-bg-s26.md` / `-full-az-s26.md`.
- Quoted content matches prior line-level quotes: the five-file command at L2
  (`work-p5-c8-green-command-lines-av-s26.md`), the header/banner (L1–L3,
  `work-p5-c8-green-header-exact-au-s26.md`, `work-p5-c8-green-header-e-s26.md`), the
  `PytestDeprecationWarning` text (L4–L7, `work-p5-c8-green-content-s-s26.md`), and the
  `81 passed in 38.12s` / `# exit: 0` result (L10–L11). No conflicting quote found.
- Context note: this is the C8 **green control** — red leg fails (exit 1, native wheel absent,
  `MEMDIO_PARITY_REQUIRE=1`) while this green run passes with the native wheel installed. Criterion 8
  is `phase5-exit-criteria.md:12`. This report merely quotes lines; it makes no criterion-status
  claim.

No discrepancy found.

## Verdict

All 11 lines of `phase5-results/c8-native-green-run.txt` are quoted verbatim above and verified
byte-exact. Source file: 11 lines / 1,212 B / SHA-256 `49e12730…d057f` (MD5 `277d730f…fb196`) / blob
`441bd6c8…1b47`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:35:21Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-green-l1-11-bu-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
