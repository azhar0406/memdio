# WORK — all 34 lines verbatim of BOTH c4-codec-matrix evidence files (s26-DI)

**Task:** quote all 34 lines (whole file) verbatim of each of the two C4 codec-matrix evidence files:
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies and of the two
files line-by-line). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no pytest, build, benchmark or network run (the pytest command and output quoted
below are evidence text, not checks executed here).

**Capture:** 2026-12-17T21:12:51Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). These two whole files were quoted earlier as tasks
`-cp/-cs/-ct/-cu/-cv/-cw/-cz/-db/-de/-dh`; the live source files are unchanged.

## Source identity (live)

| Property | USE_RUST0 file | USE_RUST1 file |
|---|---|---|
| File | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) | yes / yes (same checks) |
| Size | **2,818 B** (= 2,784 B line content + 34 LF) | **2,817 B** (= 2,783 B line content + 34 LF) |
| Lines | **34 lines** (`wc -l` = 34 = `splitlines()` = newline count; newline-terminated) | **34 lines** (`wc -l` = 34 = `splitlines()`; newline-terminated) |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git blob / commit / mtime / mode | `46270b042a10f257a6221623ad6e6a1615c42d98` / `dfdef82` / 2026-12-17T04:35:42Z / `0644` | `0b56d602425c1a3d287835d11d46760c93f09717` / `dfdef82` / 2026-12-17T04:35:51Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 18 non-ASCII bytes = 6 em dashes (U+2014) on L1 (two), L4, L11, L13, L25 | LF-only (0 CR), 0 tabs; 18 non-ASCII bytes = 6 em dashes (U+2014) on L1 (two), L4, L11, L13, L25 |
| Copies | 2 byte-identical copies (live + `source-snapshot-final-s24` tree) | 2 byte-identical copies (live + `source-snapshot-final-s24` tree) |

## USE_RUST0 — all 34 lines verbatim (line number + `|` prefix added only for display)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
6|# Working directory: /home/node/work/memdio
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
9|# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
10|# pytest: pytest 9.2.0
11|# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
12|# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
13|#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)
14|# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)
15|--- BEGIN FULL OUTPUT ---
16|/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
17|The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
18|
19|  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
20|............                                                             [100%]
21|12 passed in 14.66s
22|--- END FULL OUTPUT ---
23|Exit code: 0
24|
25|# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
26|# the string "skipped" does not appear anywhere in the run output.
27|# Required-test set (12 collected via --collect-only -q, all executed and passed):
28|#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
29|#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
30|#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
31|#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
32|#   test_no_numeric_tolerance_predicates
33|# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
34|# skipped" rule does not trigger; this evidence file stands as PASS.
```

## USE_RUST1 — all 34 lines verbatim (line number + `|` prefix added only for display)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
6|# Working directory: /home/node/work/memdio
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
9|# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
10|# pytest: pytest 9.2.0
11|# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — /etc/os-release PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
12|# uname -a: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
13|#   (note: "Ubuntu SMP" appears only in the kernel build string; the host distro is Debian — never "ubuntu" for this evidence)
14|# Gate: MEMDIO_PARITY_REQUIRE=1 makes the native extension mandatory (hard fail, no skip path)
15|--- BEGIN FULL OUTPUT ---
16|/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
17|The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
18|
19|  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
20|............                                                             [100%]
21|12 passed in 9.34s
22|--- END FULL OUTPUT ---
23|Exit code: 0
24|
25|# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
26|# the string "skipped" does not appear anywhere in the run output.
27|# Required-test set (12 collected via --collect-only -q, all executed and passed):
28|#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
29|#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
30|#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
31|#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
32|#   test_no_numeric_tolerance_predicates
33|# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
34|# skipped" rule does not trigger; this evidence file stands as PASS.
```

In both files L18 and L24 are empty, L19 has 2 leading spaces, and every other line is at column 0.
The `|` prefixes are display-only additions. Content bytes (UTF-8, excluding LF) sum to 2,784 B for
USE_RUST0 and 2,783 B for USE_RUST1. The em dashes (U+2014) on L1 (twice), L4, L11, L13 and L25 are
preserved byte-exact. The hostname-like token `a7yr9xquq7` and `Fri Sep  4` (two spaces) appear in the
uname line L12, quoted verbatim as evidence text only; no connection, command or operation was
performed against any host.

Each file is the C4 local-only codec-matrix evidence (`MEMDIO_PARITY_REQUIRE=1` makes the native
extension mandatory): L1–L7 the criterion-4 title (with the `USE_RUST=0`/`=1` flag in the title),
evidence-file path, criterion reference, recorded UTC 04:35:06Z, working directory and the
`Exact command` label; L8 the exact env-prefixed pytest command (`MEMDIO_USE_RUST=0` vs `=1`);
L9–L14 interpreter (Python 3.11.2), pytest 9.2.0, host OS (Debian 12 bookworm), uname with the
"Ubuntu SMP only in kernel build string, host is Debian" note, and the mandatory-native gate note;
L15 `--- BEGIN FULL OUTPUT ---`; L16–L17 the pytest-asyncio `PytestDeprecationWarning` (L17 is the full
429-byte explanatory line); L18 empty; L19 the 2-space-indented `warnings.warn(...)`; L20 the 12-dot
`[100%]` progress line; L21 the result (`12 passed in 14.66s` for USE_RUST0, `12 passed in 9.34s` for
USE_RUST1); L22 `--- END FULL OUTPUT ---`; L23 `Exit code: 0`; L24 empty; L25–L26 the PASS result note
(12 passed / 0 failed / 0 skipped / 0 errored, no "skipped" string); L27–L32 the 12 required test
names; L33–L34 the skip-policy verdict (0 skips, evidence stands as PASS).

The two files are byte-identical except at exactly four lines: **L1** (`USE_RUST=0` vs `USE_RUST=1`
in the title), **L2** (the evidence-file name `...USE_RUST0.txt` vs `...USE_RUST1.txt`), **L8** (the
`MEMDIO_USE_RUST=0` vs `=1` env assignment in the command), and **L21** (the timing `14.66s` vs
`9.34s`). All other 30 lines are byte-for-byte the same in both files.

## Byte-exact verification

A programmatic diff of each set of 34 quoted lines against the respective source `splitlines()`
confirms **both files L1–L34 are byte-exact**, including the em dashes, the exact env-prefixed commands
on L8, the uname line (L12), the 429-byte warning line (L17), the 2-space indent on L19, the 12-dot
progress line (L20), the distinct timing lines (L21), and the 12 test names (L28–L32). Line count
confirmed three ways for each file: `wc -l` = 34, newline count = 34 and `splitlines()` = 34
(newline-terminated). Content = 2,784 B (USE_RUST0, file 2,818 B) and 2,783 B (USE_RUST1, file 2,817
B). Each file has 2 byte-identical copies (live and snapshot). A line-by-line comparison of the two
files confirms differences only at L1/L2/L8/L21.

## Consistency with existing reports

- Identity (sizes 2,818 / 2,817 B; 34 lines each; SHA `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` / `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`; MD5 `295ff40d0709928952272f3dbfa0b1e1` /
  `1384ea28bd24bb7308cd2c7552d245bc`; blobs `46270b042a10f257a6221623ad6e6a1615c42d98` / `0b56d602425c1a3d287835d11d46760c93f09717`; `dfdef82`; mtimes 04:35:42Z / 04:35:51Z) matches
  `review-work-p5-c4-files-s26.md:9`, `review-work-p5-c4-header-missing-s26.md:7`,
  `work-p5-c4-approval-status-check-s26.md:12-13`, `work-p5-c4-audit-check-s26.md:14`,
  `work-p5-c4-evidence-facts-co-s26.md:11/13`, `work-p5-c4-evidence-facts-dd-s26.md:12/14`,
  `work-p5-c4-evidence-facts-s26.md:16`, `phase5-c16-truncation-companion-draft-fix-s24.md:391`,
  and the earlier exact-range reports `work-p5-c4-l1-34-cp/cs/ct/cu/cv/cw/cz/db/de/dh-s26.md`.
- Quoted content matches prior line-level quotes of these two files in those companions (title/flags,
  both env-prefixed commands, Debian host note, pytest output and timing lines, 12-test required set
  and skip-policy verdict). No conflicting quote found.
- Context note: the USE_RUST0 and USE_RUST1 legs are the local-only codec-matrix runs (both 12 passed,
  exit 0, `PASS`); the only differences are the flag, filename, command env assignment and timing.
  This report merely quotes the files; it makes no criterion-status claim.

No discrepancy found.

## Verdict

All 34 lines of both codec-matrix files are quoted verbatim above and verified byte-exact (USE_RUST0:
2,784 B content / 2,818 B file; USE_RUST1: 2,783 B content / 2,817 B file; both 34 lines, pure ASCII
apart from the em dashes noted). Source identities: USE_RUST0 34 lines / 2,818 B / SHA-256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`
(MD5 `295ff40d0709928952272f3dbfa0b1e1`) / blob `46270b042a10f257a6221623ad6e6a1615c42d98`, mtime 04:35:42Z; USE_RUST1 34 lines / 2,817 B / SHA-256
`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` (MD5 `1384ea28bd24bb7308cd2c7552d245bc`) / blob `0b56d602425c1a3d287835d11d46760c93f09717`, mtime 04:35:51Z — both tracked-clean at `dfdef82`.
This was a read-only quote and identity check — no pytest, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-34-di-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
