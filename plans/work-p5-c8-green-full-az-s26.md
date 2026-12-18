# WORK — All 11 lines verbatim + hashes of c8-native-green-run.txt (s26-AZ)

**Task:** quote all 11 lines of `phase5-results/c8-native-green-run.txt` verbatim, with hashes.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts). No source, test, evidence, plan, decision or review file was
edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:23:35Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity + hashes (live)

| Property | Live |
|---|---|
| File | `phase5-results/c8-native-green-run.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | **1,212 B** / **11 lines** (`wc -l` = 11 = `splitlines()`; newline-terminated) |
| **SHA-256** | **`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`** (`sha256sum` = `hashlib`, identical) |
| MD5 | `277d730f7e5d9b53ec856ebe4e9fb196` |
| Git blob / commit / mtime / mode | `441bd6c8e1c0a8465263fd37996988de96f41b47` / `dfdef82` / 2026-12-17T03:35:21Z / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |

## All 11 lines — verbatim (line number + `|` prefix added only for display)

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

Byte counts (content, excluding LF): L1 25, L2 241, L3 59, L4 185, L5 429, L6 0 (blank), L7 76,
L8 79, L9 79, L10 19, L11 9 — **sum 1,201 B**; + 11 LF = **1,212 B** = the file size. Pure ASCII.
The file is the C8 **green leg**: L1 UTC header, L2 the exact five-file native-required command, L3
the "successful native run (wheel installed)" banner, L4–L7 the pytest-asyncio deprecation warning
(L6 blank, L7 indented `warnings.warn(...)`), L8–L9 progress (`[ 88%]` / `[100%]`, 72 + 9 = 81 dots),
L10 `81 passed in 38.12s`, L11 `# exit: 0`.

## Byte-exact verification

A programmatic diff of the 11 quoted lines against the source `splitlines()` confirms **L1–L11 are
byte-exact**, including L6's blank line, the 3-space indent on L7, the exact dot/spacing in L8 and L9,
and the final `# exit: 0`. Line count confirmed two ways: `wc -l` = 11 and `splitlines()` = 11
(newline-terminated). Content bytes (1,201) + 11 LF = 1,212 B, matching `stat`.

## Consistency with existing reports

- Identity (1,212 B / 11 lines / SHA `49e12730…d057f` / blob `441bd6c8` / `dfdef82` / mtime
  03:35:21Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-header-s26.md:14`, `review-work-p5-c8-evidence-sha-s26.md:11`,
  `review-work-p5-c8-files-s26.md:9`, `work-p5-c8-approval-status-check-s26.md:32`,
  `work-p5-c8-approval-status-s26.md:30,79`, `work-p5-c8-approval-status-fix-s26.md:37,88`,
  `work-p5-c8-evidence-facts-aq-s26.md:19`, and
  `work-p5-c11-interpretation-crosscheck-fix-s24.md:76,138`.
- Quoted content matches prior descriptions: `#UTC 2026-12-17T03:34:42Z`, the five-file `# CMD:`,
  `81 passed in 38.12s`, `# exit: 0` (`work-p5-c8-approval-status-check-s26.md:39`,
  `work-p5-c11-test-evidence-s24.md:90`, `review-p5-c8-rerun-s23.md:42`,
  `review-work-p5-c8-approval-status-s26.md:12`). No conflicting quote found.
- Context note: this green run is the **broader 81-test, five-file, pre-C12** native-present capture,
  retained alongside the C8 red leg (`c8-red-leg-scratch-venv.txt`); it is marked PENDING/pre-C12 in
  `work-p5-c11-test-evidence-s24.md:90` and is **not** the 11-passed G5 evidence. No criterion
  closure is claimed here.

No discrepancy found.

## Verdict

All 11 lines of `phase5-results/c8-native-green-run.txt` are quoted verbatim above and verified
byte-exact. Source file: 11 lines / 1,212 B / SHA-256 `49e12730…d057f` (MD5 `277d730f…6be4`) / blob
`441bd6c8…1b47`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:35:21Z, pure ASCII. This was a
read-only quote and hash check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-green-full-az-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
