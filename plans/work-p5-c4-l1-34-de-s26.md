# P5-C4-L1-34-DE-S26 — all 34 lines of both c4 codec-matrix evidence files, verbatim

**Task:** quote all 34 lines verbatim of both c4-codec-matrix evidence files.
**Answer:** there are exactly **two** such files and both are quoted whole below:
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (**2,818 B / 34 lines**) and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (**2,817 B / 34 lines**). Each is a
34-line comment-style record of the same local Debian/py3.11 codec-matrix run under one
`MEMDIO_USE_RUST` value: header, criterion citation, recorded UTC, working directory, the exact
`pytest` command, interpreter and pytest versions, the Debian host and `uname -a` line, the gate
explanation, the captured `pytest` output (warning, blank, progress, summary), `Exit code: 0`, a
PASS result block, the numbered 12-test required set and the skip-policy verdict. The two files
differ on exactly **four** lines (L1, L2, L8: `USE_RUST=0` vs `USE_RUST=1`, and L21: the timing), so
the R1 file is one byte shorter.
**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, review, decision,
evidence, index or fixture file was edited; no Git-mutating command; **no test, no build, no
benchmark**; no network call. The recorded `pytest` runs were **not** re-executed.
**Capture:** **2026-12-17T20:59Z** (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The pair resolves to exactly two live paths:

| Path | Size | Lines | SHA-256 | Role |
|---|---:|---:|---|---|
| **`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`** | **2,818 B** | **34** | **`8787971e9884…748b`** | the **Rust-disabled** (`USE_RUST=0`) matrix record |
| **`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`** | **2,817 B** | **34** | **`8d94c63ba0a6…f246`** | the **Rust-enabled** (`USE_RUST=1`) matrix record |

`ls phase5-results/*c4*` returns only these two files, so no third variant can be mistaken for either.
The `-RUST0`/`-RUST1` suffix and the `USE_RUST=0`/`USE_RUST=1` token inside each file are the only
discriminators; the names must be quoted with the exact `local-debian-py3.11-` segment (no
`-ubuntu`, no `-final`). The kernel string contains `Ubuntu SMP`, which is a **kernel build tag**, not
the host distribution — L13 of both files says so explicitly and the distro is Debian 12.

Snapshot binding: both files were born `2026-12-17T04:35:34Z` / `04:35:51Z`, i.e. **after** the
`source-snapshot-s24` capture (`04:34:00Z`, 691 entries) and **before** the
`source-snapshot-final-s24` capture (`07:51:12Z`, 1,542 entries). They are therefore **absent** from
the s24 manifest and **present** in the final manifest as **2,818 B / `8787971e9884…`** and **2,817 B
/ `8d94c63ba0a6…`**; both `tree/` copies are byte-identical to the live files. No file was created,
moved or renamed by this task.

## 1. File identities (re-measured live)

| Property | USE_RUST=0 file | USE_RUST=1 file |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Size | **2,818 bytes** | **2,817 bytes** |
| Lines | **34** (34 LF; L34 terminated) | **34** (34 LF; L34 terminated) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git | tracked, clean; HEAD blob `46270b042a10f257a6221623ad6e6a1615c42d98`; only commit `dfdef82` | tracked, clean; HEAD blob `0b56d602425c1a3d287835d11d46760c93f09717`; only commit `dfdef82` |
| birth / mtime / mode | `2026-12-17 04:35:34.063967138Z` / `2026-12-17 04:35:42.434967537Z` / `644` | `2026-12-17 04:35:51.347967962Z` / `2026-12-17 04:35:51.347967962Z` / `644` |
| Charset | 6 U+2014 em dashes (L1 twice, L4, L11, L13, L25) = **18 non-ASCII bytes**; content 2,784 B = **2,772 chars** | same 6 em dashes; content 2,783 B = **2,771 chars** |
| Blanks / tabs / CR / trailing | blanks **L18, L24**; 0 tabs, 0 CR, 0 trailing-whitespace lines | blanks **L18, L24**; 0 tabs, 0 CR, 0 trailing-whitespace lines |
| Longest lines | **429 B (L17)**, 185 B (L16), 128 B (L13) | **429 B (L17)**, 185 B (L16), 128 B (L13) |
| Leading spaces | **exactly 2 on L19**, 0 elsewhere | **exactly 2 on L19**, 0 elsewhere |
| Structure | L1 title; L2 path; L3–L4 criterion; L5 recorded UTC; L6 cwd; L7–L8 command; L9–L10 versions; L11–L13 host; L14 gate; L15–L24 captured output and exit; L25–L34 result, required tests, skip verdict | identical structure |

Arithmetic that closes for the R0 file: **2,784 content bytes = 2,772 characters + 12** (six 3-byte
em dashes: each adds 2 bytes over its 1-character count), and **2,784 + 34 newlines = 2,818 B**. Its
quoted block is the same 34 lines joined by **33** newlines = **2,817 B**. For the R1 file:
**2,783 = 2,771 + 12**, **2,783 + 34 = 2,817 B**, block **2,816 B**.
## 2. USE_RUST=0 file, L1–34 verbatim (byte-exact block)

Line numbers are 1 through 34; the block is the file's own bytes with no prefixes and no re-wrapping,
and it does **not** include the final LF at byte 2,817.

```text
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

## 3. USE_RUST=1 file, L1–34 verbatim (byte-exact block)

Line numbers are 1 through 34; same rules, and the block does **not** include the final LF at byte
2,816.

```text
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

## 4. Line map and the four-line difference

Both files share one 34-line structure. The complete line map is:

- **L1** title: `# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=N)`
  (88 B; two em dashes).
- **L2** evidence-file path: `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUSTN.txt`
  (81 B).
- **L3–L4** the criterion-4 citation, split across two comment lines, ending with
  `… passes." — Local-only). Session s24.` (86 B + 81 B; the L4 em dash).
- **L5** `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)`
  (87 B).
- **L6** `# Working directory: /home/node/work/memdio` (43 B).
- **L7** command heading (66 B); **L8** the exact command with the env-assignment prefix (109 B).
- **L9** interpreter Python 3.11.2 with its absolute path (70 B); **L10** `pytest 9.2.0` (22 B).
- **L11** Debian 12 host line citing `/etc/os-release` PRETTY_NAME (120 B; em dash).
- **L12** the full `uname -a` line (122 B), including the two spaces before `Sep  4`.
- **L13** the “Ubuntu SMP is only a kernel build string” note (128 B; em dash).
- **L14** the gate explanation (94 B).
- **L15** `--- BEGIN FULL OUTPUT ---` (25 B).
- **L16–L21** captured output: warning first line (185 B), warning second line (429 B), blank L18,
  `  warnings.warn(…)` continuation (76 B, 2 leading spaces), progress line (79 B), summary (19 B in
  R0 / 18 B in R1).
- **L22** `--- END FULL OUTPUT ---` (23 B); **L23** `Exit code: 0` (12 B); **L24** blank.
- **L25–L26** PASS result and the “skipped does not appear” sentence (92 B + 66 B; L25 em dash).
- **L27–L32** the 12-test required set, one comment line per row group (82 + 80 + 72 + 80 + 76 + 40 B).
- **L33–L34** skip-policy verdict (83 B + 68 B).

The two files differ on **exactly four lines**, and nowhere else:

| Line | USE_RUST=0 | USE_RUST=1 | Byte effect |
|---|---|---|---|
| L1 | `… (USE_RUST=0)` | `… (USE_RUST=1)` | same length |
| L2 | `…-USE_RUST0.txt` | `…-USE_RUST1.txt` | same length |
| L8 | `MEMDIO_USE_RUST=0 …` | `MEMDIO_USE_RUST=1 …` | same length |
| L21 | `12 passed in 14.66s` (19 B) | `12 passed in 9.34s` (18 B) | **R1 is 1 B shorter** |

Everything else is byte-identical between the two files, which is why the R0 file is 2,818 B and the
R1 file 2,817 B.
## 5. Per-line measurements, USE_RUST=0 file (L1–L34)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 84 | 88 | 0–87 | 0 | 0 |
| L2 | 81 | 81 | 89–169 | 0 | 0 |
| L3 | 86 | 86 | 171–256 | 0 | 0 |
| L4 | 79 | 81 | 258–338 | 0 | 0 |
| L5 | 87 | 87 | 340–426 | 0 | 0 |
| L6 | 43 | 43 | 428–470 | 0 | 0 |
| L7 | 66 | 66 | 472–537 | 0 | 0 |
| L8 | 109 | 109 | 539–647 | 0 | 0 |
| L9 | 70 | 70 | 649–718 | 0 | 0 |
| L10 | 22 | 22 | 720–741 | 0 | 0 |
| L11 | 118 | 120 | 743–862 | 0 | 0 |
| L12 | 122 | 122 | 864–985 | 0 | 0 |
| L13 | 126 | 128 | 987–1,114 | 0 | 0 |
| L14 | 94 | 94 | 1,116–1,209 | 0 | 0 |
| L15 | 25 | 25 | 1,211–1,235 | 0 | 0 |
| L16 | 185 | 185 | 1,237–1,421 | 0 | 0 |
| L17 | 429 | 429 | 1,423–1,851 | 0 | 0 |
| L18 | 0 | 0 | 1,853–1,853 | 0 | 0 |
| L19 | 76 | 76 | 1,854–1,929 | 2 | 0 |
| L20 | 79 | 79 | 1,931–2,009 | 0 | 0 |
| L21 | 19 | 19 | 2,011–2,029 | 0 | 0 |
| L22 | 23 | 23 | 2,031–2,053 | 0 | 0 |
| L23 | 12 | 12 | 2,055–2,066 | 0 | 0 |
| L24 | 0 | 0 | 2,068–2,068 | 0 | 0 |
| L25 | 90 | 92 | 2,069–2,160 | 0 | 0 |
| L26 | 66 | 66 | 2,162–2,227 | 0 | 0 |
| L27 | 82 | 82 | 2,229–2,310 | 0 | 0 |
| L28 | 80 | 80 | 2,312–2,391 | 0 | 0 |
| L29 | 72 | 72 | 2,393–2,464 | 0 | 0 |
| L30 | 80 | 80 | 2,466–2,545 | 0 | 0 |
| L31 | 76 | 76 | 2,547–2,622 | 0 | 0 |
| L32 | 40 | 40 | 2,624–2,663 | 0 | 0 |
| L33 | 83 | 83 | 2,665–2,747 | 0 | 0 |
| L34 | 68 | 68 | 2,749–2,816 | 0 | 0 |

Span **bytes 0–2,816 = 2,817 bytes**; the fenced block is the same **2,817 bytes**, made
of **2,784 content bytes = 2,772 characters** plus **33** newlines. L34 ends at byte 2,816
and its LF sits at **2,817**, the file's last byte (hence 2,818 B). Six lines differ between bytes and
characters (L1 adds 4, L4/L11/L13/L25 add 2 each: 6 em dashes = 12 extra bytes); every other line has
equal counts. Only L19 begins with spaces (exactly 2); no line has trailing whitespace.

## 6. Per-line measurements, USE_RUST=1 file (L1–L34)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L1 | 84 | 88 | 0–87 | 0 | 0 |
| L2 | 81 | 81 | 89–169 | 0 | 0 |
| L3 | 86 | 86 | 171–256 | 0 | 0 |
| L4 | 79 | 81 | 258–338 | 0 | 0 |
| L5 | 87 | 87 | 340–426 | 0 | 0 |
| L6 | 43 | 43 | 428–470 | 0 | 0 |
| L7 | 66 | 66 | 472–537 | 0 | 0 |
| L8 | 109 | 109 | 539–647 | 0 | 0 |
| L9 | 70 | 70 | 649–718 | 0 | 0 |
| L10 | 22 | 22 | 720–741 | 0 | 0 |
| L11 | 118 | 120 | 743–862 | 0 | 0 |
| L12 | 122 | 122 | 864–985 | 0 | 0 |
| L13 | 126 | 128 | 987–1,114 | 0 | 0 |
| L14 | 94 | 94 | 1,116–1,209 | 0 | 0 |
| L15 | 25 | 25 | 1,211–1,235 | 0 | 0 |
| L16 | 185 | 185 | 1,237–1,421 | 0 | 0 |
| L17 | 429 | 429 | 1,423–1,851 | 0 | 0 |
| L18 | 0 | 0 | 1,853–1,853 | 0 | 0 |
| L19 | 76 | 76 | 1,854–1,929 | 2 | 0 |
| L20 | 79 | 79 | 1,931–2,009 | 0 | 0 |
| L21 | 18 | 18 | 2,011–2,028 | 0 | 0 |
| L22 | 23 | 23 | 2,030–2,052 | 0 | 0 |
| L23 | 12 | 12 | 2,054–2,065 | 0 | 0 |
| L24 | 0 | 0 | 2,067–2,067 | 0 | 0 |
| L25 | 90 | 92 | 2,068–2,159 | 0 | 0 |
| L26 | 66 | 66 | 2,161–2,226 | 0 | 0 |
| L27 | 82 | 82 | 2,228–2,309 | 0 | 0 |
| L28 | 80 | 80 | 2,311–2,390 | 0 | 0 |
| L29 | 72 | 72 | 2,392–2,463 | 0 | 0 |
| L30 | 80 | 80 | 2,465–2,544 | 0 | 0 |
| L31 | 76 | 76 | 2,546–2,621 | 0 | 0 |
| L32 | 40 | 40 | 2,623–2,662 | 0 | 0 |
| L33 | 83 | 83 | 2,664–2,746 | 0 | 0 |
| L34 | 68 | 68 | 2,748–2,815 | 0 | 0 |

Span **bytes 0–2,815 = 2,816 bytes**; the block is the same **2,816 bytes**, made of
**2,783 content bytes = 2,771 characters** plus **33** newlines. L34 ends at byte 2,815 and
its LF sits at **2,816**, the file's last byte (hence 2,817 B). The byte/character pattern matches the
R0 file (six em dashes, 12 extra bytes); the only arithmetic difference is the one-byte-shorter L21
(`9.34s` instead of `14.66s`).
## 7. What the windows record, and what reproduces read-only

| Claim in both windows | Live read-only check |
|---|---|
| L5 `Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier …)` | ✅ consistent with the births: `04:35:34.064Z` (R0, 28 s later) and `04:35:51.348Z` (R1, 45 s later) |
| L8 `MEMDIO_USE_RUST=N MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | ✅ the test file exists (526 lines) and the file's `N` matches its name (0 in R0, 1 in R1); criterion 4 names the same test file and `MEMDIO_PARITY_REQUIRE=1`, with the extra `USE_RUST` pin and the venv interpreter spelled out |
| L9 `Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` | ✅ live `.venv/bin/python --version` = `Python 3.11.2` and the path exists |
| L10 `pytest: pytest 9.2.0` | ✅ `.venv/bin/python -m pytest --version` = `pytest 9.2.0` |
| L11 Debian 12 with the quoted `PRETTY_NAME` | ✅ `/etc/os-release` gives exactly `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |
| L12 `uname -a: Linux a7yr9xquq7 … Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` | ✅ byte-identical to `'# uname -a: ' + live uname -a`, including the **two** spaces before `Sep  4` |
| L13 “Ubuntu SMP appears only in the kernel build string; the host distro is Debian” | ✅ the live host is Debian 12 with the `#38-Ubuntu SMP` kernel tag; no `/etc/os-release` ID says Ubuntu |
| L14 gate sentence (`MEMDIO_PARITY_REQUIRE=1` makes native mandatory, hard fail, no skip) | 📄 record-level policy statement, consistent with the criterion-4 text and the C7/C9 gate usage |
| L16 warning first line (`plugin.py:306 … is unset.`) | ✅ equals absolute path + `:306: PytestDeprecationWarning: ` + the installed constant's first logical line (185 B) |
| L17 the 429-B warning paragraph | ✅ equals the installed constant's second logical line, character for character |
| L19 `  warnings.warn(…)` | ✅ equals two spaces plus `plugin.py` line 306's statement after stripping its 8-space source indent |
| L20 `............` … `[100%]` | ✅ exactly **12 dots** and **61 spaces** before `[100%]`; 12 equals the 12 test functions in `tests/test_codec_parity_matrix.py` |
| L21 `12 passed in 14.66s` (R0) / `12 passed in 9.34s` (R1) | 🔒 record-level results with different wall times; both are consistent with the 12-test roster, neither was re-run |
| L23 `Exit code: 0` | 🔒 record-level exit status; criterion 4 requires exit 0 and both files record it |
| L25–L26 `Result: PASS … the string "skipped" does not appear anywhere in the run output` | ✅ the captured output block (L15–L22) contains no `skipped`; `0 skipped` exists only in the surrounding comment text |
| L27–L32 the 12 required tests | ✅ all **12** names occur as test functions in `tests/test_codec_parity_matrix.py`, which defines exactly **12** tests; the list matches the roster |
| L33–L34 skip-policy verdict | 📄 policy conclusion, consistent with the captured zero skips |
| Criterion 4 fit (`plans/phase5-exit-criteria.md:8`) | 📄 the criterion reads `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0, Local-only; both files record that file and env var, add `USE_RUST`, and record `Exit code: 0` |
| `phase5-results/INDEX.md:14` (row 4) | ✅ the row cites exactly these two files as **PRESENT (local Debian py3.11)** |
| Tracking and snapshots | ✅ both tracked and clean; absent from the s24 manifest, present in the final manifest with byte-identical `tree/` copies |
## 8. Byte-exactness traps

- **Two files, not one.** `USE_RUST0` and `USE_RUST1` are separate 34-line records; quoting only one
  answers half the task. Their content is otherwise identical, which makes a swapped or duplicated
  block easy to miss.
- **Sizes and block sizes differ by one byte.** Files: **2,818 B** (R0) and **2,817 B** (R1).
  Blocks: **2,817 B** and **2,816 B**. The cause is L21: `12 passed in 14.66s` (19 B) vs
  `12 passed in 9.34s` (18 B). Swapping the numbers or claiming one size for both is wrong.
- **Exactly four lines differ** (L1, L2, L8, L21). L1/L2/L8 swap a single `0` for `1` at the same
  width; L21 loses one byte. Any fifth difference would mean a different pair of files.
- **Six em dashes, twelve extra bytes.** They sit on L1 (two), L4, L11, L13 and L25. Content is
  2,784 B = 2,772 chars (R0) and 2,783 B = 2,771 chars (R1); a “bytes = chars” claim is wrong by 12.
- **Two blank lines, L18 and L24.** Dropping either changes the line count and the 2,784 arithmetic.
- **L19 has exactly 2 leading spaces** and is the only indented line; L12 keeps the kernel's **two**
  spaces before `Sep  4`. Both are payload.
- **“Ubuntu SMP” is a kernel build tag, not a distro.** Both files say the host is Debian; reading the
  kernel string as evidence of Ubuntu would contradict L11/L13 and the INDEX row.
- **The word `skipped` does appear in the file** (L25 `0 skipped`, L26 `the string "skipped"`), but
  **not** in the captured output block L15–L22. The claim is scoped to the run output; a careless
  byte search across the whole file would falsely refute it.
- **L8's env prefix is ordered `MEMDIO_USE_RUST=N MEMDIO_PARITY_REQUIRE=1`.** Reordering the two
  assignments, or dropping the `.venv/bin/python -m` spelling, changes the bytes.
- **Test names are ASCII tokens** (`test_p_c06_c4_malformed_rejected`, `test_mem3_signal_normalization_pinned`,
  …); they are names, not patterns to normalize.
- **L17 is one 429-B physical line.** It must not be re-wrapped at sentence boundaries.
- **The final LF is outside each block.** Appending it makes the block equal the file size (2,818 /
  2,817) and is wrong for a line quote.
- **The filenames carry `local-debian-py3.11-`.** A truncated `c4-codec-matrix-*.txt` glob may match
  nothing else, but a reader could wrongly substitute the Ubuntu-host c2 files; these two are the
  only c4 evidence files.

## 9. Consistency with other records

A scan of every fenced block in `plans/*c4*.md` against both whole files found **14 exact blocks in
7 reports** — each report contains **both** files, at 2,817 B (R0) and 2,816 B (R1). No checked record
states a conflicting size, digest or line count.

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c4-l1-34-cp-s26.md` (86 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical to the live file contents |
| `work-p5-c4-l1-34-cs-s26.md` (275 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical |
| `work-p5-c4-l1-34-ct-s26.md` (347 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical |
| `work-p5-c4-l1-34-cu-s26.md` (86 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical |
| `work-p5-c4-l1-34-cv-s26.md` (86 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical |
| `work-p5-c4-l1-34-cz-s26.md` (103 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical |
| `work-p5-c4-l1-34-db-s26.md` (275 L) | both L1–34 blocks | ✅ 2,817 B and 2,816 B, byte-identical |
| `phase5-results/INDEX.md:14` (row 4) | the two files, **PRESENT (local Debian py3.11)** | ✅ accurate for both |
| `plans/phase5-exit-criteria.md:8` | criterion 4 command and Local-only limit | ✅ same test file and env var, with `USE_RUST` added by the evidence |
| Snapshot manifests and trees | absent from s24; present in final as 2,818 B and 2,817 B; tree copies identical | ✅ reproduced |

The `INDEX` row and criterion 4 both agree with these bytes; the only “difference” between records is
the presentation choice (seven prior reports quote the blocks, this one quotes them with per-line
measurement tables).

## 10. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `cmp`, `grep -c`, `grep -n`,
  `sed -n`, `diff` (via a Python line comparison), `uname -a`, `date -u`,
  `.venv/bin/python --version`, `.venv/bin/python -m pytest --version` (version query only),
  `git status --porcelain`, `git rev-parse`, `git cat-file -t`, `git log`, plus a
  `.venv/bin/python` pass that split both files (`split(b"\n")` → 35 parts each, last empty),
  computed per-line chars/bytes/offsets/leading/trailing spaces, the blank/tab/CR/non-ASCII censuses,
  the block/span arithmetic, the four-line diff, the 12-dot/61-space composition of L20, the equality
  of L16/L17/L19 with the installed `pytest_asyncio` constant and line 306, the `uname -a` comparison,
  the 12-name roster check, and extraction/re-comparison of every fenced block in `plans/*c4*.md`.
- Both quoted blocks were extracted from the files' own bytes and compared for exact equality with
  live L1–L34 (2,817 and 2,816 bytes); neither was retyped.
- No `pytest` run, build, benchmark or gate was executed; nothing was executed on the host quoted
  inside L12.

Only `plans/work-p5-c4-l1-34-de-s26.md` was written. No source, plan, review, decision, evidence,
index or fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-34-de-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:59Z; sizes, hashes, offsets and Git states are capture-time.*