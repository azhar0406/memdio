# P5-C4-L18-34-CO-S26 — verbatim L18–L34 of both C4 evidence files

**Task:** Quote lines 18–34 verbatim (byte-exact) of both
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` and
`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review,
plan, index, or decision file was edited; no Git mutation; no network; no benchmark.
The C4 command was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| SHA-256 (16-prefix) | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| Final byte | `0x0a` (NL-terminated) | `0x0a` (NL-terminated) |
| Non-ASCII in L18–L34 | **one** — em-dash (U+2014 `—`) on **L25** (col 62) | **one** — em-dash (U+2014 `—`) on **L25** (col 62) |
| Trailing-space lines in L18–L34 | **none** | **none** |

The **1-byte total difference** (2,818 − 2,817 = 1) is **entirely** accounted for by
**L21**: `12 passed in 14.66s` (RUST0, 19 chars) vs `12 passed in 9.34s` (RUST1,
18 chars) — the wall-clock duration of the 12-test run differs by **1 character**
(the native Rust codec arm finished faster than the pure-Python codec arm). **L18–L34
differ at exactly one line (L21);** all other 15 lines in the window are
**byte-identical** between the two files.

## 2. Lines 18–34 verbatim — RUST0 (byte-exact)

**`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` L18–L34 (the
trailing 17 lines = the entire output/result block):**

| Line | Content (byte-exact) |
|---:|---|
| **L18** | *(empty line)* |
| **L19** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L20** | `............                                                             [100%]` |
| **L21** | `12 passed in 14.66s` |
| **L22** | `--- END FULL OUTPUT ---` |
| **L23** | `Exit code: 0` |
| **L24** | *(empty line)* |
| **L25** | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` |
| **L26** | `# the string "skipped" does not appear anywhere in the run output.` |
| **L27** | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| **L28** | `#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,` |
| **L29** | `#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,` |
| **L30** | `#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,` |
| **L31** | `#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,` |
| **L32** | `#   test_no_numeric_tolerance_predicates` |
| **L33** | `# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is` |
| **L34** | `# skipped" rule does not trigger; this evidence file stands as PASS.` |

## 3. Lines 18–34 verbatim — RUST1 (byte-exact)

**`phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` L18–L34:**

| Line | Content (byte-exact) |
|---:|---|
| **L18** | *(empty line)* |
| **L19** | `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` |
| **L20** | `............                                                             [100%]` |
| **L21** | `12 passed in 9.34s` |
| **L22** | `--- END FULL OUTPUT ---` |
| **L23** | `Exit code: 0` |
| **L24** | *(empty line)* |
| **L25** | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` |
| **L26** | `# the string "skipped" does not appear anywhere in the run output.` |
| **L27** | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| **L28** | `#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,` |
| **L29** | `#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,` |
| **L30** | `#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,` |
| **L31** | `#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,` |
| **L32** | `#   test_no_numeric_tolerance_predicates` |
| **L33** | `# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is` |
| **L34** | `# skipped" rule does not trigger; this evidence file stands as PASS.` |

## 4. Line-by-line RUST0 vs RUST1 diff (L18–L34)

| Line | RUST0 | RUST1 | Verdict |
|---:|---|---|---|
| L18 | (blank) | (blank) | SAME |
| L19 | identical | identical | SAME |
| L20 | identical | identical | SAME |
| L21 | `12 passed in 14.66s` (19 chars) | `12 passed in 9.34s` (18 chars) | **DIFF** (wall-clock) |
| L22 | identical | identical | SAME |
| L23 | identical | identical | SAME |
| L24 | (blank) | (blank) | SAME |
| L25 | identical | identical | SAME |
| L26 | identical | identical | SAME |
| L27 | identical | identical | SAME |
| L28 | identical | identical | SAME |
| L29 | identical | identical | SAME |
| L30 | identical | identical | SAME |
| L31 | identical | identical | SAME |
| L32 | identical | identical | SAME |
| L33 | identical | identical | SAME |
| L34 | identical | identical | SAME |

**Exactly one line differs** within L18–L34 (L21, the pytest summary line:
`14.66s` vs `9.34s`). Combined with the three L1–L10 differences documented in the
earlier s26 capture (L1 title env-tag, L2 evidence-file name, L8 `MEMDIO_USE_RUST=0`
vs `1` — each a single `0` ↔ `1` character), this accounts for the **1-byte total**
difference and the two differing SHA-256s of the two files.

## 5. Line-level reading

- **L18** — a **blank line** (separator between the deprecation-warning block and the
  progress bar).
- **L19** — the **final line of the `pytest_asyncio` deprecation-warning block**:
  `  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` —
  the **informational** (non-fatal) warning that `asyncio_default_fixture_loop_scope`
  is unset. **2-space indent** (the last line of the warning's source-location
  stack). The **same** warning appears in the C6 evidence (same `.venv`, same
  pytest 9.2.0) — it is **environmental**, not a test failure.
- **L20** — the **progress bar**: `............` (12 dots) + 61 spaces + `[100%]`
  (79 chars). The **12 dots** = **12 tests, all passed** (no `F`, `E`, or `s`
  characters). **`[100%]`** = the whole run complete.
- **L21** — the **pytest summary**: `12 passed in 14.66s` (RUST0) / `12 passed in
  9.34s` (RUST1). The **`12 passed`** matches the 12 dots on L20; the **wall-clock
  duration** differs by arm (pure-Python codec: **14.66s**; native Rust codec:
  **9.34s** — the Rust arm is **~37% faster**). This is the **only** line that
  differs between the two files in this window (and the source of the 1-byte total).
- **L22** — the **output-frame closer**: `--- END FULL OUTPUT ---` (23 chars, 3 ×
  `-` + space + `END FULL OUTPUT` + space + 3 × `-`). This **closes** the `=== FULL
  TEST OUTPUT ===` frame opened at L14 (outside this window) — the **hybrid** C4
  convention (`#`-comment header L1–L10, then `key : value` labels L11–L17, then the
  `=== FULL TEST OUTPUT ===` frame L14–L22… the frame opens at L14 and closes here
  at L22).
- **L23** — the **exit code**: `Exit code: 0` — the **machine-check result** (the
  criterion-4 proof: the command **exits 0**).
- **L24** — a **blank line** (separator between the exit code and the result
  comment block).
- **L25** — **result comment 1**: `# Result: PASS. 12 passed / 0 failed / 0 skipped /
  0 errored — see the summary line above;` — the **criterion-4 verdict**
  (`PASS`), with the **em-dash** (U+2014, the window's only non-ASCII char, col 62)
  before "see the summary line above". The **12/0/0/0** tally matches L20/L21.
- **L26** — **result comment 2**: `# the string "skipped" does not appear anywhere in
  the run output.` — the **skip-check**: the literal string `"skipped"` is **absent**
  from the entire run output (corroborating the `0 skipped` in L25).
- **L27** — **required-test-set intro**: `# Required-test set (12 collected via
  --collect-only -q, all executed and passed):` — introduces the **12 required
  tests** (collected via `--collect-only -q` to **enumerate** the test set; all 12
  **executed and passed**).
- **L28–L32** — the **12 test names** (5 + 5 + 2 per line, `#   ` indent):
  1. `test_p_c01_c0_empty`
  2. `test_p_c02_c1_single_byte`
  3. `test_p_c03_c2_block_aligned`
  4. `test_p_c04_c3_random`
  5. `test_p_c05_c4_clean`
  6. `test_p_c06_c4_corruption`
  7. `test_p_c06_c4_malformed_rejected`
  8. `test_p_c07_c5_unicode`
  9. `test_p_c08_c6_1mib`
  10. `test_mc3m_framing_byte_identical`
  11. `test_mem3_signal_normalization_pinned`
  12. `test_no_numeric_tolerance_predicates`

  The naming convention: `test_p_cXX_cYY_<name>` for the **codec-matrix** tests
  (`p` = parity, `cXX` = codec test case number, `cYY` = reference), plus the three
  **criterion-specific** tests: `test_mc3m_framing_byte_identical` (the **MC3M
  framing** check — criterion 4's "MC3M framing"),
  `test_mem3_signal_normalization_pinned` (the **exact signal normalization** check —
  criterion 4's "exact signal normalization"), and
  `test_no_numeric_tolerance_predicates` (the **no-tolerance** guard — corroborating
  criterion 9).
- **L33** — **skip-policy verdict, line 1**: `# Skip-policy verdict: with 0 skips,
  the "fail the evidence if any required test is` — the **skip policy**: the
  evidence **fails** if any **required** test is skipped.
- **L34** — **skip-policy verdict, line 2**: `# skipped" rule does not trigger; this
  evidence file stands as PASS.` — with **0 skips**, the fail-if-skipped rule
  **does not trigger**; the evidence file **stands as PASS**. This is the **final
  line** of the file (NL-terminated).

## 6. Cross-check

- **File identity** (34 L / 2,818 B RUST0; 34 L / 2,817 B RUST1; shas
  `8787971e…` / `8d94c63b…`): both tracked, clean, NL-terminated. **0 drift** vs the
  earlier s26 captures of these files (L1–L10 at CF).
- **The 12 dots on L20** and **`12 passed`** on L21 **match** the **12 required
  tests** enumerated on L28–L32 — the **complete** test set ran and passed (no
  skips, no failures, no errors).
- **The `14.66s` (RUST0) vs `9.34s` (RUST1)** on L21 is the **expected** performance
  difference: the **native Rust codec** (`MEMDIO_USE_RUST=1`) is faster than the
  **pure-Python codec** (`MEMDIO_USE_RUST=0`) for the same 12 tests. This is the
  **only** content difference in the window (and the source of the 1-byte total).
- **The `Exit code: 0`** (L23) **matches** the criterion-4 proof
  (`plans/phase5-exit-criteria.md:8`: "Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q
  tests/test_codec_parity_matrix.py` exits 0") — the command **exits 0** under
  `MEMDIO_USE_RUST=0` **and** `MEMDIO_USE_RUST=1` (both arms green).
- **The MC3M framing** test (`test_mc3m_framing_byte_identical`, L31) and the
  **exact signal normalization** test (`test_mem3_signal_normalization_pinned`,
  L31) are the **two criterion-4-specific** tests — criterion 4's assertion
  ("Codec matrix, including **exact signal normalization** and **MC3M framing**,
  passes") is directly covered by these two tests.
- **The `test_no_numeric_tolerance_predicates`** test (L32) **corroborates**
  criterion 9 (no numeric tolerance) — the codec-matrix suite includes a guard
  against tolerance predicates.
- **The `pytest_asyncio` deprecation warning** (L19) is the **same** informational
  warning as in the C6 evidence (same `.venv`, same pytest 9.2.0,
  `asyncio_default_fixture_loop_scope` unset) — **environmental**, not a failure.
- **The `#`-comment result block** (L25–L34) uses the **C4 hybrid convention**'s
  comment section (the `#`-comment convention is shared with C3/C8; the C4 file
  combines it with the `=== FULL TEST OUTPUT ===` frame).
- **The em-dash on L25** (U+2014) is the **only** non-ASCII character in the
  window; the rest is pure ASCII. This matches the C4 file's overall
  non-ASCII-light profile (the earlier L1–L10 capture found 2 em-dashes on L1 and
  L4 of each file).

## 7. Conclusion

Both C4 evidence files are **34 lines / 2,818 B (RUST0) and 2,817 B (RUST1)**,
SHA-256 **`8787971e98844e41…`** and **`8d94c63ba0a6a146…`**, tracked, clean,
newline-terminated. **Lines 18–34** (the **trailing 17 lines** = the **entire
output/result block**) of each are quoted byte-exact above. The two files differ at
**exactly one line** within L18–L34: **L21** (`12 passed in 14.66s` RUST0 vs
`12 passed in 9.34s` RUST1 — the wall-clock difference between the pure-Python and
native Rust codec arms, the source of the **1-byte total**). All other 15 lines are
**byte-identical**. The window contains: the **blank line** (L18), the
**deprecation-warning tail** (L19), the **12-dot progress bar** (L20: all 12 tests
passed), the **summary** (L21), the **output-frame closer** (L22: `--- END FULL
OUTPUT ---`), the **exit code** (L23: `Exit code: 0` = criterion-4 PASS), and the
**result comment block** (L25–L34: `Result: PASS. 12 passed / 0 failed / 0 skipped /
0 errored`; the `"skipped"` string is absent; the **12 required test names**
enumerated, including the two criterion-4-specific tests
`test_mc3m_framing_byte_identical` and `test_mem3_signal_normalization_pinned`; and
the **skip-policy verdict** `PASS`). **0 drift** vs the live measure and the
earlier s26 captures; no file was modified; the C4 command was not re-executed.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation;
no network; no benchmark. The C4 command (`MEMDIO_USE_RUST=0|1
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_codec_parity_matrix.py`) was not re-executed. Only static reads
(`sha256sum`, `git ls-files --error-unmatch`, and a Python byte-level
non-ASCII/trailing-space/character-position scan over the L18–L34 window of both
files) were used.*