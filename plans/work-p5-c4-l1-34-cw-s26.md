# WORK — all 34 lines verbatim of both C4 evidence files (s26-CW)

**Task:** quote all 34 lines (whole file) verbatim of **both** C4 evidence files —
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (A, opt-out leg) and
`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (B, opt-in leg).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, per-line comparison, code-point inspection). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run — neither codec-matrix pytest leg was re-executed (the pytest-asyncio warning and
commands quoted below are evidence text).

**Capture:** 2026-12-17T20:25:43Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). Both whole files were quoted earlier as tasks
`-cp/-cs/-ct/-cu/-cv`; the source files are unchanged.

## Source identity (live)

| Property | A — `…USE_RUST0.txt` | B — `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 B** (= 2,784 B content + 34 LF) | **2,817 B** (= 2,783 B content + 34 LF) |
| Lines | **34** (`wc -l` = 34 = `splitlines()`, newline-terminated) | **34** (`wc -l` = 34 = `splitlines()`, newline-terminated) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git blob / commit / mtime / mode | `46270b042a10f257a6221623ad6e6a1615c42d98` / `dfdef82` / 2026-12-17T04:35:42Z / `0644` | `0b56d602425c1a3d287835d11d46760c93f09717` / `dfdef82` / 2026-12-17T04:35:51Z / `0644` |
| Exists / tracked / clean | yes / yes / yes (`git status --porcelain` empty) | yes / yes / yes |
| Byte format | LF-only (0 CR), 0 tabs | LF-only (0 CR), 0 tabs |
| Non-ASCII (whole file) | 6 em dashes (U+2014), 18 bytes, at L1 (×2), L4, L11, L13, L25 | same six, same lines |
| Copies | 2 byte-identical (live + final-s24 snapshot) | 2 byte-identical (live + final-s24 snapshot) |

## A — all 34 lines verbatim (line number + `|` prefix added only for display)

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

## B — all 34 lines verbatim (line number + `|` prefix added only for display)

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

A's content is 2,784 B and B's is 2,783 B (excluding LF), the 1-byte difference being the timing on
L21 (`14.66s` vs `9.34s`). Header lines (L1–L14) are `# ` comments at column 0; L15/L22 are
`--- BEGIN/END FULL OUTPUT ---` banners; L16–L17/L19 are raw pytest-asyncio warning lines (L19 has 2
leading spaces); L18/L24 are empty; L20–L23 are the progress/result/exit lines; L25–L34 are `# `
comments. Em dashes (U+2014) on L1 (×2), L4, L11, L13 and L25 are preserved byte-exact. L12 contains a
hostname string and the literal `Fri Sep  4` with **two spaces** between `Sep` and `4` — quoted
verbatim as evidence text only; no connection, command or operation was performed against any host.
The `|` prefixes are display-only additions.

A and B differ at exactly four lines within the whole file: L1 (leg identifier `USE_RUST=0/1`), L2
(the evidence filename), L8 (the `MEMDIO_USE_RUST=0/1` env assignment) and L21 (the elapsed time,
`12 passed in 14.66s` vs `12 passed in 9.34s`). All other 30 lines are identical.

## Byte-exact verification

A programmatic diff of each 34-line block against the source `splitlines()` confirms **all lines are
byte-exact in both A and B**, including the em dashes, the `Fri Sep  4` double space and hostname on
L12, the exact commands on L8 (the content difference between the legs), the full 429-byte L17 warning
line, the empty lines (L18/L24), the 2-space indent on L19, and the per-leg timing on L21. Line count
confirmed two ways per file: `wc -l` = 34 and `splitlines()` = 34 (newline-terminated). Each file's
snapshot copy is byte-identical.

## Consistency with existing reports

- Identity (A 2,818 B / `8787971e…748b`; B 2,817 B / `8d94c63b…f246`; both 34 lines, tracked-clean,
  HEAD `dfdef82`) matches `review-work-p5-c4-files-s26.md:9`,
  `review-work-p5-c4-header-missing-s26.md:7`, `work-p5-c4-approval-status-check-s26.md:12–13`,
  `phase5-c16-truncation-companion-draft-fix-s24.md:391`, and the earlier whole-file quote reports
  `work-p5-c4-l1-34-cp/cs/ct/cu/cv-s26.md` plus the `l1-17-cn` and `l15-24` partial quotes.
- Quoted content matches prior line-level quotes of the header, warning block, result and required-test
  list (the title, criterion quote, exact command, host note, pytest-asyncio warning, `12 passed`,
  `Exit code: 0` and the 12-test names appear in those companions). No conflicting quote found.
- Context note: C4 is the local codec-parity matrix with two legs (`USE_RUST=0` opt-out and
  `USE_RUST=1` opt-in), both 12/12 passed / 0 skipped / exit 0. This report merely quotes lines; it
  makes no criterion-status claim.

No discrepancy found.

## Verdict

All 34 lines of both C4 evidence files are quoted verbatim above and verified byte-exact. Source
files: A = 34 lines / 2,818 B / SHA-256 `8787971e…748b` (MD5 `295ff40d…b1e1`) / blob `46270b04…2d98`;
B = 34 lines / 2,817 B / SHA-256 `8d94c63b…f246` (MD5 `1384ea28…5bc`) / blob `0b56d602…9717`; both
tracked-clean at `dfdef82`. This was a read-only quote and identity check — no test, build, benchmark,
network call or host operation, and no file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-34-cw-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
