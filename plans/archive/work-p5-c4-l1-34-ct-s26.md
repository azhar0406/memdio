# P5-C4-L1-34-CT-S26 — all 34 lines of both C4 codec-matrix evidence files, verbatim

**Task:** quote all 34 lines verbatim of **both** `c4-codec-matrix` evidence files (the `USE_RUST=0` and
`USE_RUST=1` local Debian legs) and write `plans/work-p5-c4-l1-34-ct-s26.md`.
**Answer:** the two files are **34 lines each**, **2,818 B** (leg A, `USE_RUST=0`) and **2,817 B** (leg B,
`USE_RUST=1`), both fully quoted below. Each block is **2,817 B / 2,816 B** — the whole file **minus its single
final LF**. They are byte-identical except on **four lines**: L1 and L2 (`USE_RUST=0` vs `1` in title and
evidence path), L8 (the `MEMDIO_USE_RUST=` digit in the command) and L21 (the run time, `14.66s` vs `9.34s`).
Everything else — header, warning pair, progress line, exit code, test roster and skip policy — is the same
bytes in both legs.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command; **no pytest, no build, no benchmark**; no network call. The
recorded runs were not re-executed.
**Capture:** **2026-12-17T20:17Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The two legs resolve to exactly these live paths — the names differ only in the final digit of `USE_RUST`, and
neither name may be shortened:

| Leg | Path | Size | Lines |
|---|---|---:|---:|
| **A** | **`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`** | **2,818 B** | **34** |
| **B** | **`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`** | **2,817 B** | **34** |

`phase5-results/c4-*` returns exactly these two files (the matrix plan's expected `c4-codec-matrix-<os>` names
do not exist as separate Ubuntu/macOS evidence). The many `plans/work-p5-c4-*` files are quote reports about
these bytes, not copies of them. Snapshot binding is one-sided and expected:

- both files were **born after** the stable capture (`source-snapshot-s24`, `2026-12-17T04:34:00Z`, 691
  entries): leg A at `04:35:34.063Z`, leg B at `04:35:51.347Z`, so the stable manifest lists neither and its
  tree holds neither copy;
- the final capture (`source-snapshot-final-s24`, `07:51:12Z`, 1,542 entries) lists **both** — 2,818 B /
  `8787971e9884…` and 2,817 B / `8d94c63ba0a6…` — and stores one `cmp`-identical tree copy of each at
  `phase5-results/source-snapshot-final-s24/tree/phase5-results/…`.

No file was created, moved or renamed by this task.

## 1. File identity (re-measured live)

| Property | Leg A (`USE_RUST=0`) | Leg B (`USE_RUST=1`) |
|---|---|---|
| Size | **2,818 bytes** | **2,817 bytes** |
| Lines | **34** (34 LF, final LF present) | **34** (34 LF, final LF present) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git | tracked, clean; HEAD blob `46270b042a10f257a6221623ad6e6a1615c42d98`; only commit `dfdef82` | tracked, clean; HEAD blob `0b56d602425c1a3d287835d11d46760c93f09717`; only commit `dfdef82` |
| birth / mtime | `2026-12-17 04:35:34.063967138Z` / `2026-12-17 04:35:42.434967537Z` | `2026-12-17 04:35:51.347967962Z` / `2026-12-17 04:35:51.347967962Z` |
| Mode | `644` | `644` |
| Charset | pure ASCII except **6 em dashes** (`—`, U+2014): two on L1 and one each on L4, L11, L13, L25 | the same 6 em dashes on the same lines |
| Blanks / tabs / CR / trailing spaces | blanks **L18 and L24**; 0 tabs, 0 CR, 0 trailing-whitespace lines | identical |
| Longest line | **429 B**, L17 (pytest-asyncio advice) | identical |
| Diff vs the other leg | L1, L2, L8, L21 only (4 lines) | the same 4 lines |

Because of the six em dashes, each file has **exactly 12 more content bytes than characters** (each em dash is 3 B for 1 char).

## 2. Both files, verbatim (byte-exact blocks)

### 2.1 Leg A — `…-USE_RUST0.txt`, all 34 lines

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

### 2.2 Leg B — `…-USE_RUST1.txt`, all 34 lines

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

Both blocks are the file's own bytes with no line-number prefixes and no re-wrapping. Neither block ends with a
newline: the file's single final LF (byte 2,817 in A, 2,816 in B) is outside the quote.

## 3. Line map (identical structure in both legs)

- **L1** the title, 84 chars / 88 B, ending `LOCAL evidence (USE_RUST=0)` (A) or `…(USE_RUST=1)` (B).
- **L2** `# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST<N>.txt`.
- **L3–L4** the criterion-4 quotation (wrapped at 86/79 chars) plus `Session s24.`; criterion wording matches
  `plans/phase5-exit-criteria.md:8`.
- **L5** `Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)`.
- **L6** absolute working directory; **L7** the command label; **L8** the exact command with the
  `MEMDIO_USE_RUST=<N> MEMDIO_PARITY_REQUIRE=1` prefix and `-q tests/test_codec_parity_matrix.py`.
- **L9–L10** interpreter (`Python 3.11.2` with its absolute path) and pytest (`9.2.0`).
- **L11** true distro (`Debian GNU/Linux 12 (bookworm)` + the `/etc/os-release` line); **L12** the full
  `uname -a`, whose kernel string contains `#38-Ubuntu SMP`; **L13** the note that “Ubuntu SMP” is only the
  kernel build string and the distro is Debian; **L14** the mandatory-native gate.
- **L15** `--- BEGIN FULL OUTPUT ---`.
- **L16–L17** the pytest-asyncio deprecation warning (185 B message, 429 B advice) — the same bytes as the C3
  record's L63–L64.
- **L18** blank; **L19** the 2-space-indented source echo; **L20** the progress line — **12 dots + 61 spaces +
  `[100%]` = 79 chars**; **L21** the summary — `12 passed in 14.66s` (A) or `12 passed in 9.34s` (B).
- **L22** `--- END FULL OUTPUT ---`; **L23** `Exit code: 0`; **L24** blank.
- **L25–L26** `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored …` and the claim that the string
  `skipped` does not appear in the run output.
- **L27** the required-test-set header; **L28–L32** the twelve collected test names in four wrapped lines plus
  a final one-name line; **L33–L34** the skip-policy verdict.

Counts per file: **34 lines** = 2 blank (L18, L24) + 32 non-blank; the run output proper is L15–L22 (8 lines),
and every other line is the harness's header or verdict.

## 4. Per-line measurements

### 4.1 Leg A (`USE_RUST=0`)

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

### 4.2 Leg B (`USE_RUST=1`)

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

**Leg A:** the block is **bytes 0–2,816 = 2,817 bytes**; content is **2,784 bytes = 2,772 characters**
(the 12-byte difference is the six em dashes: two on L1, one each on L4, L11, L13, L25) plus 33 newlines =
2,817 B, and the file's last LF sits at byte 2,817, making 2,818 B. **Leg B:** block **bytes 0–2,815 = 2,816 bytes**; content **2,783 bytes =
2,771 characters** plus 33 newlines = 2,816 B, with the final LF at 2,816 and 2,817 B total. In both legs
indentation is 0 on 33 lines and exactly **2 spaces** on L19; no tabs, no CR, no trailing whitespace.

## 5. What the files record, and what reproduces read-only

| Claim in the files | Live read-only check |
|---|---|
| `12 passed` (L21) and the twelve-name roster (L28–L32) | ✅ `tests/test_codec_parity_matrix.py` (22,337 B) defines exactly **12** `def test_` functions, and all twelve names listed in the file exist verbatim; no defined test is missing from the roster |
| Progress line (L20) | ✅ in both legs it is 12 dots + 61 spaces + `[100%]` = 79 chars, agreeing with 12 collected tests |
| The command (L8) | ✅ it names `tests/test_codec_parity_matrix.py` with `-q` and both environment gates; the only difference between the legs is the `MEMDIO_USE_RUST=0/1` digit |
| Interpreter and pytest (L9–L10) | ✅ the repository interpreter reports `Python 3.11.2` and the installed pytest reports `9.2.0` |
| Host OS (L11) and uname (L12–L13) | ✅ `/etc/os-release` has `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`, and `uname -a` reproduces the recorded kernel line, including `#38-Ubuntu SMP` — the file's own L13 note explains that this is only the kernel build string |
| Recorded hostname `a7yr9xquq7` (L12) | 📄 quoted evidence only: the string appears inside the recorded uname line; **no command was sent to that host** and the instance was not touched |
| Warning lines (L16–L17) and source echo (L19) | ✅ L16/L17 are character-identical to `c3-native-python-byte-parity-final-s24.txt` L63/L64, and L19 stripped of its indent equals the installed `pytest_asyncio/plugin.py:306` statement |
| `skipped` absent from the run output (L26) | ✅ the string does not occur in L15–L22 of either file; it appears only in the surrounding header comments (L26, L33, L34) |
| `Exit code: 0` (L23) and `Result: PASS` (L25) | 🔒 record-only: both runs happened at `04:35:06Z`; **no pytest was re-run** for this task |
| Run times `14.66s` / `9.34s` (L21) | 🔒 record-only telemetry, and the only length difference between the files |
| Criterion 4 fit (`plans/phase5-exit-criteria.md:8`) | 📄 record-level: criterion 4 requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` to exit 0, Local-only; both legs carry that command (with the `MEMDIO_USE_RUST` discriminator), exit 0, and 12 passed |
| Snapshot binding | ✅ both files are absent from the stable manifest (born ~94 s and ~111 s after its 04:34:00Z capture) and present once each in the final manifest and its tree, `cmp`-identical |

## 6. Byte-exactness traps

- **The two names differ by one digit.** `…-USE_RUST0.txt` and `…-USE_RUST1.txt` are different files with
  different sizes (2,818 vs 2,817 B) and different hashes; quoting one and labelling it the other swaps 4 lines
  and one byte.
- **Only four lines differ, and one of them changes a length.** L1, L2, L8 and L21; L21 is `12 passed in
  14.66s` (19 B) in A versus `12 passed in 9.34s` (18 B) in B, which is the whole reason the sizes differ by
  one byte. A “diff-only” quote would be 4 lines, not 34.
- **Each block is one byte shorter than its file.** Both files end with a single LF (A at 2,817, B at 2,816);
  the quoted blocks stop at L34 and therefore omit it. Adding a newline to a block makes that leg's quote
  2,818 / 2,817 B and no longer a block.
- **Six em dashes per file** (two on L1, one each on L4, L11, L13, L25) add two extra bytes each, so the whole
  file is 12 B longer than its character count and each affected line is 2 B longer than its char count; any
  report that shows equal char and byte totals for the whole file is wrong.
- **`Ubuntu` appears in the kernel string but the distro is Debian.** L12's `#38-Ubuntu SMP` is part of
  `uname -a`; L13's note is the file's own guard against relabelling the host as Ubuntu. Do not “fix” either.
- **The hostname `a7yr9xquq7` is inside the quoted bytes.** It is a protected instance elsewhere in the fleet;
  in this report it is only a string read from the evidence file, and nothing was run against it.
- **L20 is 79 characters, not 80:** 12 dots + 61 spaces + `[100%]`. Padding or trimming breaks the count, and
  the 12 dots are also the cross-check for 12 tests.
- **Two blank lines (L18 and L24) are structural**: L18 separates the warning pair from the source echo, L24
  separates `Exit code: 0` from the `# Result:` block. Dropping either loses a byte and joins two sections.
- **L19's two-space indent is the pytest source echo**, not layout; dedenting changes bytes.
- **L14 states a hard gate**, `MEMDIO_PARITY_REQUIRE=1 … hard fail, no skip path`, so the “0 skipped” claim is
  about policy plus the empty skip field, not a soft skip path.
- **Both files start at byte 0**; unlike most windows in this session there is no preceding line and no leading
  blank, so the block's first character is `#`.

## 7. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `work-p5-c4-l1-34-cp-s26.md` (86 L), `work-p5-c4-l1-34-cs-s26.md` (275 L) | full 34-line blocks for both legs | ✅ both reports contain two blocks that are byte-identical to live A (2,817 B) and live B (2,816 B); this report is a third independent confirmation of the same bytes |
| `work-p5-c4-l1-17-co-s26.md` (52 L) | L1–17 blocks | ✅ both blocks byte-identical to live L1–L17 (1,852 B per leg) |
| `work-p5-c4-l1-17-cn-s26.md` (145 L) | L1–17 blocks | ⚠️ display-prefixed (`NN|`): 1,894 B as shown; stripping the prefixes reproduces live L1–L17 (1,852 B) exactly |
| `work-p5-c4-l18-34-cn-s26.md` (286 L) | L18–34 blocks | ✅ 964 B (A) / 963 B (B), byte-identical to live L18–L34 |
| `work-p5-c4-l25-34-bp-s26.md` (40 L), `-bw-s26.md` (55 L), `-bz-s26.md` (120 L), `-ce-s26.md` (55 L), `-ci-s26.md` (119 L) | L25–34 blocks | ✅ each block is 748 B and identical to **both** legs (that range is common bytes) |
| `work-p5-c4-l25-34-cd-s26.md` (122 L), `-facts-az-s26.md` (110 L) | L25–34 blocks | ⚠️ display-prefixed: 778 B as shown; stripping the prefixes reproduces live L25–L34 (748 B) |
| `work-p5-c4-l15-24-bv-s26.md`, `-by-s26.md`, `-cc-s26.md`, `-ce-s26.md`, `-ci-s26.md` | L15–24 blocks | ✅ 857 B (A) / 856 B (B), byte-identical to live L15–L24 |
| `work-p5-c4-l15-24-bm-s26.md`, `-bo-s26.md`, `-bs-s26.md` | L15–24 blocks | ⚠️ 9 lines instead of 10 and 856 B / 855 B: their blocks stop at `Exit code: 0` and **drop the blank L24**, so they are one byte short |
| `work-p5-c4-l1-10-bl-s26.md`, `-by-s26.md`, `-cb-s26.md`, `-cd-s26.md` | L1–10 blocks | ✅ 742 B per leg, byte-identical to live L1–L10 |
| `work-p5-c4-l1-10-bh-s26.md`, `-br-s26.md`, `-ci-s26.md` | L1–10 blocks | ⚠️ display-prefixed: 763 B as shown; stripping the prefixes reproduces live L1–L10 (742 B) |
| `phase5-results/INDEX.md:14` (row 4) | both `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`, **PRESENT (local Debian py3.11)** | ✅ the row names exactly these two files and calls the criterion Local-only, consistent with the files' own headers |
| `plans/phase5-exit-criteria.md:8` | criterion 4 text (codec matrix incl. normalization and MC3M, exit 0, Local-only) | ✅ the files quote that criterion at L3–L4 and record `12 passed` / `Exit code: 0` |
| Snapshot and manifest | absent from the stable capture, present once each in the final capture and tree | ✅ expected from the 04:35 births; the two tree copies are `cmp`-identical |

No record gives a different size, digest or line count for either leg. The defects found are all in other
reports' presentation (twelve display-prefixed blocks and three one-byte-short L15–24 blocks), never in the
bytes this report quotes.

## 8. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `cmp`, `diff`, `sed -n`,
  `grep -c`, `uname -n`, `uname -a`, `grep PRETTY_NAME /etc/os-release`, `.venv/bin/python -V`,
  `.venv/bin/python -m pytest --version`, `git status --porcelain`, `git rev-parse HEAD:<path>`, `git log`,
  plus a `.venv/bin/python` pass that split both files (`split(b"\n")` → 35 parts, last empty), computed
  per-line chars/bytes/offsets, the dot/space census of L20, blank/tab/CR/non-ASCII censuses, the block
  arithmetic, the twelve-name roster cross-check against the test module, and extracted/re-compared the fenced
  blocks of every prior `work-p5-c4-l*` report.
- Both quoted blocks were extracted from the files' own bytes and compared for exact equality with live L1–L34
  (2,817 B and 2,816 B); they were not retyped.
- No pytest, build, maturin invocation, benchmark or gate was run; the version/uname/os-release probes only
  print the local environment, and nothing was executed on the hostname quoted inside the evidence.

Only `plans/work-p5-c4-l1-34-ct-s26.md` was written. No source, plan, review, decision, evidence, index or
fixture file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-34-ct-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T20:17Z; sizes, hashes, offsets and Git states are capture-time.*