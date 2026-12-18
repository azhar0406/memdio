# WORK — L41–73 verbatim of c3-native-python-byte-parity-final-s24.txt (s26-CZ)

**Task:** quote lines 41–73 verbatim of `phase5-results/c3-native-python-byte-parity-final-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the pytest command and test counts quoted below are evidence text, not checks executed
here).

**Capture:** 2026-12-17T20:34:40Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same range was quoted earlier as tasks `-cp`
and `-ct`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **5,516 B** |
| Lines | **73 lines** (`wc -l` = 73 = `splitlines()`; newline-terminated) — L41–73 is the final 33 lines (tail), ending at the last line |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** |
| MD5 | `1af5cd8a9b120ced37d4ce5dde9810a1` |
| Git blob / commit / mtime / mode | `c26f0384ac698f46b40b2020ae26d190a78fc58f` / `dfdef82` / 2026-12-17T07:52:14Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 3 non-ASCII bytes in the whole file, all on L1 — this slice is pure ASCII |
| Copies | 1 copy (the live file; no snapshot-tree copy) |

## L41–73 — verbatim (line number + `|` prefix added only for display)

```
41|#     memdio-rs/src/multichannel.rs: bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a
42|# Versions:
43|#   Python: Python 3.11.2 (3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0])
44|#   Python executable: /home/node/work/memdio/.venv/bin/python
45|#   rustc: rustc 1.85.0 (4d91de4e4 2025-02-17)
46|#   cargo: cargo 1.85.0 (d73d2caf9 2024-12-31)
47|#   rustup active toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
48|#   maturin: maturin 1.16.0
49|#   pytest: pytest 9.2.0
50|# Commands to run:
51|#   MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
52|# Environment: MEMDIO_PARITY_REQUIRE=1 (native-required gate; missing .so fails hard)
53|#
54|================================================================================
55|RUN 1
56|command: /home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py
57|cwd: /home/node/work/memdio
58|env_extra: MEMDIO_PARITY_REQUIRE=1 (MEMDIO_PARITY_REQUIRE removed unless set here)
59|UTC start: 2026-12-17T07:52:13Z
60|UTC end: 2026-12-17T07:52:14Z
61|exit code: 0
62|stdout+stderr (verbatim, merged; complete):
63|/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
64|The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
65|
66|  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
67|...........                                                              [100%]
68|11 passed in 1.29s
69|
70|================================================================================
71|VERIFY SUMMARY:
72|  run 1: exit code 0; output_bytes=793
73|  C3-VERDICT=PASS
```

L41–73 content bytes (UTF-8, excluding LF) sum to **2,073 B**. L65 and L69 are empty lines; L66, L72
and L73 have 2 leading spaces; all other lines are at column 0. The `|` prefixes are display-only
additions.

The slice is the closing section of the C3 native/Python byte-parity record: L41 the last build-input
hash (`memdio-rs/src/multichannel.rs`); L42–L49 the `Versions` block (Python 3.11.2 with build string,
executable, rustc/cargo 1.85.0, rustup active toolchain, maturin 1.16.0, pytest 9.2.0); L50–L52 the
`Commands to run` and `Environment` notes (native-required gate); L54–L72 `RUN 1` (command, cwd,
env_extra, UTC window 07:52:13Z→07:52:14Z, exit code 0, verbatim merged stdout+stderr: the
pytest-asyncio deprecation warning with its full 429-byte L64, the two empty lines L65/L69, the
2-space-indented `warnings.warn` on L66, the 11-dot progress line L67 and `11 passed in 1.29s` on
L68); L70–L72 the `VERIFY SUMMARY` with `run 1: exit code 0; output_bytes=793`; L73 `C3-VERDICT=PASS`
(the last line). L1–L40 are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 33 quoted lines against the source `splitlines()` confirms **L41–L73 are
byte-exact**, including the last build-input hash (L41), the version strings (L42–L49), the exact
command and environment notes (L51/L52), the UTC window and exit code (L59–L61), the full 429-byte
pytest-asyncio warning line (L64), the two empty lines (L65/L69), the 2-space indents (L66/L72/L73),
the `11 passed in 1.29s` result (L68), and the `C3-VERDICT=PASS` marker (L73). Line count confirmed
two ways: `wc -l` = 73 and `splitlines()` = 73 (newline-terminated, L73 is the last). Slice content =
2,073 B. The single copy is, trivially, identical to itself.

## Consistency with existing reports

- Identity (5,516 B / 73 lines / SHA `7dbc44e7…6ce75` / MD5 `1af5cd8a…0a1` / blob `c26f0384` /
  `dfdef82` / mtime 07:52:14Z) matches `review-p5-c3-final-evidence-s24.md:10`,
  `review-work-p5-c123-recheck-s26.md:12`, `review-work-p5-c3-approval-status-check-s26.md:26`,
  `review-work-p5-c3-evidence-header-b-s26.md:7`, `review-work-p5-c3-evidence-lines-f-s26.md:7`,
  `review-work-p5-c3-native-facts-s26.md:13`, `work-p5-c123-recheck-s26.md:36`, and the earlier exact-
  range reports `work-p5-c3-l41-73-cp/ct-s26.md`, the `l37-73` companions and the `l1-40` reports.
- Quoted content matches prior line-level quotes: the versions, `RUN 1` output, `11 passed in 1.29s`,
  `output_bytes=793` and `C3-VERDICT=PASS` appear in those companions and C3 evidence reviews. No
  conflicting quote found.
- Context note: C3 is the native/Python byte-parity evidence (11 passed, exit 0, `C3-VERDICT=PASS` at
  the pinned 1.85.0 toolchain); this slice is its versions/run/verdict tail. This report merely quotes
  lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L41–73 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` are quoted verbatim above and
verified byte-exact. Source file: 73 lines / 5,516 B / SHA-256 `7dbc44e7…6ce75` (MD5
`1af5cd8a…0a1`) / blob `c26f0384…58f`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:52:14Z. This
was a read-only quote and identity check — no test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l41-73-cz-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
