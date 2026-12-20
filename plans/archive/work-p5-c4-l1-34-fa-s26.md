# P5-C4-L1-34-FA-S26 — All 34 lines (verbatim) of both `c4-codec-matrix` evidence files

**Task:** Quote all 34 lines verbatim of both criterion-4 codec-matrix evidence files:
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both files are **34 lines** each and are the criterion-4 "codec matrix, including exact signal
normalization and MC3M framing, passes" LOCAL evidence for session s24, produced under two values of the
`MEMDIO_USE_RUST` gate:

| File | USE_RUST | Bytes | SHA-256 | Git blob |
|---|---|---:|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `MEMDIO_USE_RUST=0` (Python) | 2,818 | `8787971e…748b` | `46270b04…` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | `MEMDIO_USE_RUST=1` (native) | 2,817 | `8d94c63b…f246` | `0b56d602…` |

Both are **tracked and clean** (0 changes). The two files are **identical except for three lines**: line 1
(`USE_RUST=0` vs `USE_RUST=1`), line 8 (`MEMDIO_USE_RUST=0` vs `MEMDIO_USE_RUST=1` in the command prefix),
and line 21 (the pytest wall time `14.66s` vs `9.34s`).

Each file is structured as: a comment header (lines 1–14) describing the criterion, evidence path,
recorded UTC time, working directory, exact command, interpreter, pytest/host/`uname` versions, and the
`MEMDIO_PARITY_REQUIRE=1` gate; a `--- BEGIN FULL OUTPUT ---` marker (line 15); the full merged
stdout+stderr of a `pytest -q tests/test_codec_parity_matrix.py` run (the `pytest_asyncio` deprecation
warning block on lines 16–17, a blank line 18, the `warnings.warn(...)` source line 19, the
`............ [100%]` progress line 20, and the `12 passed in …s` summary line 21); a `--- END FULL OUTPUT
---` marker (line 22); `Exit code: 0` (line 23); a blank line (line 24); and a trailing comment block
(lines 25–34) recording the PASS verdict, the statement that "skipped" does not appear in the output, the
12 required-test names, and the skip-policy verdict.

The window is **not pure ASCII**: each line carries em dashes (—, U+2014, shown `M-bM-^@M-^T` under
`cat -A`) on lines 1 (×2), 4, 11, 13, and 25. No line carries trailing whitespace (confirmed via `cat -A`,
which shows a single `$` line-terminator per line).

## File identities

### `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`

| Property | Value |
|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| Size (bytes) | 2,818 |
| Lines (`wc -l`) | 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` |
| Tracked / clean | yes / 0 changes |

### `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`

| Property | Value |
|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Size (bytes) | 2,817 |
| Lines (`wc -l`) | 34 |
| SHA-256 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines (RUST0) | `wc -l c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 34 |
| Bytes (RUST0) | `wc -c c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 |
| SHA-256 (RUST0) | `sha256sum c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `8787971e…748b` |
| Lines (RUST1) | `wc -l c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 34 |
| Bytes (RUST1) | `wc -c c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 |
| SHA-256 (RUST1) | `sha256sum c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | `8d94c63b…f246` |

## All 34 lines — `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`

| Line | Content |
|---:|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` |
| 3 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| 4 | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| 6 | `# Working directory: /home/node/work/memdio` |
| 7 | `# Exact command (env-assignment prefix included, verbatim as run):` |
| 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| 9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| 10 | `# pytest: pytest 9.2.0` |
| 11 | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| 12 | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 13 | `#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)` |
| 14 | `# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)` |
| 15 | `--- BEGIN FULL OUTPUT ---` |
| 16 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 17 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 18 | *(blank)* |
| 19 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 20 | `............                                                             [100%]` |
| 21 | `12 passed in 14.66s` |
| 22 | `--- END FULL OUTPUT ---` |
| 23 | `Exit code: 0` |
| 24 | *(blank)* |
| 25 | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` |
| 26 | `# the string "skipped" does not appear anywhere in the run output.` |
| 27 | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| 28 | `#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,` |
| 29 | `#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,` |
| 30 | `#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,` |
| 31 | `#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,` |
| 32 | `#   test_no_numeric_tolerance_predicates` |
| 33 | `# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is` |
| 34 | `# skipped" rule does not trigger; this evidence file stands as PASS.`

## All 34 lines — `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`

| Line | Content |
|---:|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| 3 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact` |
| 4 | `#   signal normalization and MC3M framing, passes." — Local-only). Session s24.` |
| 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` |
| 6 | `# Working directory: /home/node/work/memdio` |
| 7 | `# Exact command (env-assignment prefix included, verbatim as run):` |
| 8 | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| 9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` |
| 10 | `# pytest: pytest 9.2.0` |
| 11 | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| 12 | `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 13 | `#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)` |
| 14 | `# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)` |
| 15 | `--- BEGIN FULL OUTPUT ---` |
| 16 | `/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.` |
| 17 | `The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.` |
| 18 | *(blank)* |
| 19 | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| 20 | `............                                                             [100%]` |
| 21 | `12 passed in 9.34s` |
| 22 | `--- END FULL OUTPUT ---` |
| 23 | `Exit code: 0` |
| 24 | *(blank)* |
| 25 | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` |
| 26 | `# the string "skipped" does not appear anywhere in the run output.` |
| 27 | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| 28 | `#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,` |
| 29 | `#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,` |
| 30 | `#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,` |
| 31 | `#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,` |
| 32 | `#   test_no_numeric_tolerance_predicates` |
| 33 | `# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is` |
| 34 | `# skipped" rule does not trigger; this evidence file stands as PASS.`

## Lines where the two files differ

| Line | RUST0 | RUST1 |
|---:|---|---|
| 1 | `…LOCAL evidence (USE_RUST=0)` | `…LOCAL evidence (USE_RUST=1)` |
| 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 …` | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 …` |
| 21 | `12 passed in 14.66s` | `12 passed in 9.34s` |

All other 31 lines are identical between the two files.

## Notes on the window

- **Lines 1–14** — the comment header. Line 1 is the H1-ish `#` title; line 3–4 wrap the criterion-4
  quotation (`"Codec matrix, including exact signal normalization and MC3M framing, passes."`) across two
  lines; line 4 carries the em dash before `Local-only`; line 11 the em dash before `/etc/os-release`;
  line 12 the full `uname -a` (note `Fri Sep  4` with **two spaces** between `Sep` and `4`); line 13 the
  em dash before `never "ubuntu"`; line 14 the `MEMDIO_PARITY_REQUIRE=1` gate.
- **Line 15** — `--- BEGIN FULL OUTPUT ---`.
- **Lines 16–17** — the `pytest_asyncio` deprecation warning (line 16 the plugin warning line, line 17 the
  multi-line explanation).
- **Line 18** — blank.
- **Line 19** — `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (two-space
  indent).
- **Line 20** — `............ [100%]` (12 dots, spaces, `[100%]`).
- **Line 21** — the pytest summary: `12 passed in 14.66s` (RUST0) / `12 passed in 9.34s` (RUST1).
- **Line 22** — `--- END FULL OUTPUT ---`.
- **Line 23** — `Exit code: 0`.
- **Line 24** — blank.
- **Lines 25–34** — the trailing comment block: the PASS verdict line (25, with em dash before
  `see the summary`), the "skipped" string note (26), the required-test set header (27) and its six
  continuation lines (28–32, 12 test names), and the skip-policy verdict (33–34).
- Every line begins with `# ` (a comment), or is one of the literal output lines/blank lines; no line
  carries trailing whitespace (confirmed via `cat -A`).

## Non-ASCII inventory (each file, L1–34)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 1 (×2), 4, 11, 13, 25 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94) in both files.
There are no other non-ASCII characters in either file (the `·`, `§`, `–` glyphs seen in other Phase-5
files are absent here).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 34 lines of both criterion-4 codec-matrix evidence files are quoted verbatim above. The two files are
identical except on three lines — line 1 (`USE_RUST=0`/`1`), line 8 (`MEMDIO_USE_RUST=0`/`1`), and line 21
(pytest wall time `14.66s`/`9.34s`) — and each records a PASS: `12 passed / 0 failed / 0 skipped / 0
errored` for the `tests/test_codec_parity_matrix.py` run under `MEMDIO_USE_RUST=0` (RUST0, 2,818 B,
sha256 `8787971e…`) and under `MEMDIO_USE_RUST=1` (RUST1, 2,817 B, sha256 `8d94c63b…`). Both are tracked
and clean. The only non-ASCII in either file is the em dash (U+2014) on lines 1, 4, 11, 13, and 25; no
line carries trailing whitespace.
