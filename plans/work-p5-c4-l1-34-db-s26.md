# P5-C4-L1-34-DB-S26 — All 34 lines (verbatim) of BOTH c4-codec-matrix evidence files

**Task:** Quote all 34 lines of **both** C4 codec-matrix evidence files verbatim:
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`sed` (line numbers), `grep -P` (non-ASCII scan), `diff`,
and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both files are **34-line codec-matrix evidence records**. `USE_RUST0` is **34 lines / 2,818 bytes**
(SHA-256 `8787971e…748b`, HEAD blob `46270b04…`); `USE_RUST1` is **34 lines / 2,817 bytes**
(SHA-256 `8d94c63b…f246`, HEAD blob `0b56d602…`). Both are tracked and clean (0 changes each).

The two files are **byte-identical on 30 of 34 lines** and differ only on **4 lines**:

| Line | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---:|---|---|
| 1 | `# … LOCAL evidence (USE_RUST=0)` | `# … LOCAL evidence (USE_RUST=1)` |
| 2 | `# Evidence file: …USE_RUST0.txt` | `# Evidence file: …USE_RUST1.txt` |
| 8 | `#   MEMDIO_USE_RUST=0 …` | `#   MEMDIO_USE_RUST=1 …` |
| 21 | `12 passed in 14.66s` | `12 passed in 9.34s` |

Every other line (3–7, 9–20, 22–34) is identical between the two files, including line 12's kernel
banner (`… Fri Sep  4 …`, two spaces after `Sep`) and line 25's em dash. The 1-byte size difference
(2,818 vs 2,817) comes from the single character on lines 1/8 (`0` vs `1`).

The file is a criterion-4 evidence record: a 7-line header (title, evidence-file path, criterion
reference, recorded-UTC, working directory, exact-command note, and the command line itself), an
interpreter/pytest line, host-OS and uname lines, a gate note, the `--- BEGIN/END FULL OUTPUT ---`
wrapper around the merged pytest stdout+stderr (deprecation warning, `warnings.warn` line, progress
dots, `12 passed` summary), the `Exit code: 0` line, and the closing `# Result: PASS` / skip-policy
verdict block. The window **is not pure ASCII**: an em dash (—, U+2014) appears on lines 1 (twice), 4,
11, 13, and 25 of each file.

## File identity

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Size (bytes) | 2,818 | 2,817 |
| Lines (`wc -l`) | 34 | 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / 0 changes | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | USE_RUST0 | USE_RUST1 |
|---|---|---|---|
| Lines | `wc -l …USE_RUST0.txt` | 34 | — |
| Lines | `wc -l …USE_RUST1.txt` | — | 34 |
| Bytes | `wc -c …USE_RUST0.txt` | 2,818 | — |
| Bytes | `wc -c …USE_RUST1.txt` | — | 2,817 |
| SHA-256 | `sha256sum …USE_RUST0.txt` | `8787971e…748b` | — |
| SHA-256 | `sha256sum …USE_RUST1.txt` | — | `8d94c63b…f246` |

## All 34 lines — `…USE_RUST0.txt` (verbatim, with line numbers)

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
| 34 | `# skipped" rule does not trigger; this evidence file stands as PASS.` |

Raw verbatim (no prefix):

```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
# Working directory: /home/node/work/memdio
# Exact command (env-assignment prefix included, verbatim as run):
#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
# pytest: pytest 9.2.0
# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)
# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)
--- BEGIN FULL OUTPUT ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 14.66s
--- END FULL OUTPUT ---
Exit code: 0

# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## All 34 lines — `…USE_RUST1.txt` (verbatim, with line numbers)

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
| 34 | `# skipped" rule does not trigger; this evidence file stands as PASS.` |

Raw verbatim (no prefix):

```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
# Working directory: /home/node/work/memdio
# Exact command (env-assignment prefix included, verbatim as run):
#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
# pytest: pytest 9.2.0
# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)
# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)
--- BEGIN FULL OUTPUT ---
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 9.34s
--- END FULL OUTPUT ---
Exit code: 0

# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## Notes on the windows

- **Lines 1–14** — the comment header. Line 1's title has two em dashes (around `codec matrix` and
  around `LOCAL evidence`); line 4's wrap carries an em dash before `Local-only`; line 11 an em dash
  before the `/etc/os-release` note; line 13 an em dash in the Debian-vs-Ubuntu clarification. Every
  header line begins with `# `.
- **Lines 15, 22** — the `--- BEGIN/END FULL OUTPUT ---` markers (three leading dashes).
- **Lines 16–17** — the `pytest_asyncio` deprecation warning across two lines (the `warnings.warn`
  source is on line 19).
- **Line 18, 24** — blank separators.
- **Line 19** — `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` (two-
  space indent).
- **Line 20** — twelve dots padded to `[100%]`.
- **Line 21** — the timing line: `12 passed in 14.66s` (`USE_RUST0`) / `12 passed in 9.34s`
  (`USE_RUST1`).
- **Line 23** — `Exit code: 0`.
- **Lines 25–34** — the closing block: the em-dashed PASS summary (line 25), the "skipped"-absent note
  (line 26), the required-test-set header (line 27), the 12 enumerated tests across lines 28–32, and
  the skip-policy verdict across lines 33–34.
- Line 12 carries the kernel banner with `Fri Sep  4` (two spaces after `Sep`), identical in both files.
- No line carries trailing whitespace (verified: no line equals a version with trailing chars stripped).

## Non-ASCII inventory (both files; identical on lines 1, 4, 11, 13, 25)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 1 (×2), 4, 11, 13, 25 |

Both files carry exactly five lines with an em dash; line 1 has two em dashes. Under `cat -A` the em
dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94). No other non-ASCII code point appears in either file.

## Differences between the two files (only these 4 lines)

| Line | `USE_RUST0` | `USE_RUST1` |
|---:|---|---|
| 1 | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)` | `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)` |
| 2 | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | `#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` |
| 21 | `12 passed in 14.66s` | `12 passed in 9.34s` |

`diff` between the two files reports exactly these four hunks; all other 30 lines are identical.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 34 lines of **both** C4 codec-matrix evidence files are quoted verbatim above. `…USE_RUST0.txt`
(2,818 B / 34 L, sha256 `8787971e…`, blob `46270b04…`) and `…USE_RUST1.txt` (2,817 B / 34 L,
sha256 `8d94c63b…`, blob `0b56d602…`) are each tracked and clean. The two files are byte-identical on
30 of 34 lines and differ only on lines 1/8 (the `USE_RUST=0` vs `USE_RUST=1` flag and evidence-file
name on line 2) and line 21 (the run timing: `14.66s` vs `9.34s`). Each file is a criterion-4
record whose non-ASCII is limited to em dashes (U+2014) on lines 1 (twice), 4, 11, 13, and 25, and
whose line 12 kernel banner carries `Fri Sep  4` (two spaces after `Sep`).
