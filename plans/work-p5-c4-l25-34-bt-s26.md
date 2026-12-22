# P5-C4-L25-34-BT-S26 — verbatim L25–L34 of both C4 evidence files

**Task:** Quote lines 25–34 of **both** C4 evidence files verbatim (byte-exact).
**Files:**
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (RUST0 leg)
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (RUST1 leg)

**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The C4 commands were **not**
re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | RUST0 | RUST1 |
|---|---|---|
| Path | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `…/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| **Lines (`wc -l`)** | **34** | **34** |
| **Bytes (`wc -c`)** | **2,818 B** | **2,817 B** |
| **SHA-256 (16-prefix)** | `8787971e98844e41` | `8d94c63ba0a6a146` |
| Git | tracked, clean | tracked, clean |
| mtime | 2026-12-17 04:35:42Z | 2026-12-17 04:35:51Z |
| Final byte | `\n` (newline-terminated; 34 lines) | `\n` (newline-terminated; 34 lines) |

Both files are 34 lines; **L25–L34** is the **10-line trailing window** (the last 10 lines, ending at
L34, the file's final line). The window is **pure ASCII except L25, which carries 1 em-dash**
(U+2014 `—`). The window is **byte-identical** between the two files (the only cross-file differences
are L1/L2/L8/L21, all **before** L25).

## 2. Lines 25–34 — RUST0 (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L25** | `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` (1 em-dash `—`) |
| **L26** | `# the string "skipped" does not appear anywhere in the run output.` |
| **L27** | `# Required-test set (12 collected via --collect-only -q, all executed and passed):` |
| **L28** | `#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,` |
| **L29** | `#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,` |
| **L30** | `#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,` |
| **L31** | `#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,` |
| **L32** | `#   test_no_numeric_tolerance_predicates` |
| **L33** | `# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is` |
| **L34** | `# skipped" rule does not trigger; this evidence file stands as PASS.` |

## 3. Lines 25–34 — RUST1 (byte-exact)

The RUST1 file is **byte-identical** to RUST0 for L25–L34 (a live `diff <(sed -n '25,34p' RUST0)
<(sed -n '25,34p' RUST1)` returns **empty**, exit 0). Every line is exactly as in the RUST0 table
above:

| Line | Content (byte-exact) |
|---:|---|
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

## 4. Line-by-line diff (RUST0 vs RUST1, L25–L34)

A live `diff <(sed -n '25,34p' RUST0) <(sed -n '25,34p' RUST1)` shows **zero differing lines** —
the two files are **byte-identical** over L25–L34. The only cross-file differences in the whole file
are L1 (the `USE_RUST=0` vs `=1` value), L2 (the self-referential path), L8 (the `MEMDIO_USE_RUST`
env value), and L21 (the `14.66s` vs `9.34s` wall-time) — all **before** this window.

## 5. Line-level reading

- **L25** — the **result line**: `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see
  the summary line above;` — the criterion-4 verdict for this leg (12/12 pass, no failure/skip/error).
  (1 em-dash U+2014.)
- **L26** — the **no-skip assertion**: `# the string "skipped" does not appear anywhere in the run
  output.` — confirms the parity gate produced **no skips** (the run was fully executed).
- **L27** — the **required-test-set label**: `# Required-test set (12 collected via --collect-only
  -q, all executed and passed):` — the 12 test names that constitute the criterion-4 required set.
- **L28–L32** — the **12 required test names** (wrapped, 3 per line on L28–L30, 2 on L31, 1 on L32):
  - `test_p_c01_c0_empty`, `test_p_c02_c1_single_byte`, `test_p_c03_c2_block_aligned` (L28)
  - `test_p_c04_c3_random`, `test_p_c05_c4_clean`, `test_p_c06_c4_corruption` (L29)
  - `test_p_c06_c4_malformed_rejected`, `test_p_c07_c5_unicode`, `test_p_c08_c6_1mib` (L30)
  - `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned` (L31)
  - `test_no_numeric_tolerance_predicates` (L32)
- **L33–L34** — the **skip-policy verdict** (2 wrapped lines): `# Skip-policy verdict: with 0 skips,
  the "fail the evidence if any required test is skipped" rule does not trigger; this evidence file
  stands as PASS.` — the rule (fail if any required test is skipped) is satisfied because there were
  0 skips, so the evidence stands as **PASS**.

## 6. Cross-check

- Identity (34 L / 2,818 B / `8787971e…` for RUST0; 34 L / 2,817 B / `8d94c63b…` for RUST1) and the
  L25–L34 content match the earlier C4 tasks this session (`work-p5-c4-l1-14-bc-s26.md`,
  `work-p5-c4-l15-24-bi-s26.md`, and the C4 header-lines task) — **live re-measure confirms 0
  drift**. This window (L25–L34) completes the 34-line file alongside the earlier L1–L14 and
  L15–L24 windows.
- The **12 required test names** (L28–L32) are consistent with the **`12 passed`** summary recorded
  at L21 (in the L15–L24 window) — 12 collected, all executed and passed.
- The **`test_no_numeric_tolerance_predicates`** (L32) test is the in-suite criterion-9 companion
  (no numeric tolerance), and **`test_mc3m_framing_byte_identical`** /
  **`test_mem3_signal_normalization_pinned`** (L31) are the criterion-4 MC3M-framing and
  signal-normalization pin tests — all part of the criterion-4 "codec matrix (norm pin + MC3M)"
  required set.
- The two legs (RUST0/RUST1) both record **12 passed / 0 skipped** and **stand as PASS** (L25/L34) —
  the same criterion-4 verdict under both the `USE_RUST=0` (pure-Python) and `USE_RUST=1` (Rust)
  legs.

## 7. Conclusion

Both C4 evidence files are **34 lines** each (RUST0 = 2,818 B / sha `8787971e…`; RUST1 = 2,817 B / sha
`8d94c63b…`), **tracked, clean**, newline-terminated. **Lines 25–34** (the 10-line trailing window,
ending at the final line) are quoted byte-exact above and are **byte-identical** between the two
files: the **`# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored`** verdict (L25, 1 em-dash),
the **no-skip assertion** (L26), the **required-test-set label** (L27), the **12 required test names**
(L28–L32: the C0–C6 parity tests, MC3M framing, MEM3 signal-normalization pin, and the no-numeric-
tolerance test), and the **skip-policy verdict** (L33–L34: with 0 skips the "fail if any required test
is skipped" rule does not trigger; the evidence stands as **PASS**). A live `diff` confirms **zero
differences** in this window. **0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C4 commands were not re-executed.*