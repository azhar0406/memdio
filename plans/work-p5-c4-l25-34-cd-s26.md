# WORK — L25–34 verbatim of both C4 evidence files (s26-CD)

**Task:** quote lines 25–34 verbatim of **both** C4 evidence files —
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (A, opt-out leg) and
`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (B, opt-in leg).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts/code points, per-line comparison). No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no test, build, benchmark or network
run — neither codec-matrix pytest leg was re-executed (the commands quoted below are evidence text).

**Capture:** 2026-12-17T19:10:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Path resolution

"Both C4 evidence files" resolves to exactly the two `c4-codec-matrix-*` paths above — A =
`…USE_RUST0.txt`, B = `…USE_RUST1.txt`. Each has one byte-identical snapshot copy under
`phase5-results/source-snapshot-final-s24/tree/phase5-results/`. L25–34 is the **tail** (final 10 of
34 lines) of each file and is **byte-identical across the two files** (739 content bytes each, UTF-8
excluding LF): the files differ only at L1, L2, L8 and L21, all outside this slice.

## Source identity (live)

| Property | A — `…USE_RUST0.txt` | B — `…USE_RUST1.txt` |
|---|---|---|
| Size | **2,818 B** | **2,817 B** |
| Lines | **34** (`wc -l` = 34 = `splitlines()`, newline-terminated) | **34** (`wc -l` = 34 = `splitlines()`, newline-terminated) |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git blob / commit / mtime / mode | `46270b042a10f257a6221623ad6e6a1615c42d98` / `dfdef82` / 2026-12-17T04:35:42Z / `0644` | `0b56d602425c1a3d287835d11d46760c93f09717` / `dfdef82` / 2026-12-17T04:35:51Z / `0644` |
| Exists / tracked / clean | yes / yes / yes (`git status --porcelain` empty) | yes / yes / yes |
| Byte format | LF-only (0 CR), 0 tabs | LF-only (0 CR), 0 tabs |
| Non-ASCII (whole file) | 6 em dashes (U+2014) at L1 (×2), L4, L11, L13, L25 | same six, same lines |
| Non-ASCII in L25–34 | **one em dash on L25** only | **one em dash on L25** only |

## A — L25–34 verbatim (line number + `|` prefix added only for display)

```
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

## B — L25–34 verbatim (line number + `|` prefix added only for display)

```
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

Both blocks are byte-for-byte identical. Every line is a `#` comment at column 0 (no leading
whitespace). The only non-ASCII character in the slice is the em dash (U+2014) in L25's
`…0 errored — see the summary line above;`; preserved byte-exact. The `|` prefixes are display-only.

The slice is the closing result/skip-policy section of each file's hand-written header: L25 the
result `PASS. 12 passed / 0 failed / 0 skipped / 0 errored`; L26 the note that `"skipped"` does not
appear in the run output; L27 the required-test set (12 collected via `--collect-only -q`, all
executed and passed); L28–L32 the enumerated test names (`test_p_c01_c0_empty` …
`test_no_numeric_tolerance_predicates`); L33–L34 the skip-policy verdict (with 0 skips, the
"fail the evidence if any required test is skipped" rule does not trigger; the file stands as PASS).

## Byte-exact verification

A programmatic diff of each 10-line block against the source `splitlines()` confirms **L25–34 are
byte-exact in both A and B**, including the em dash on L25, the quoted `"skipped"` strings, the
exact test-name enumeration and the `# ` comment prefixes. The two extracted blocks compared equal
to each other. Line count confirmed two ways per file: `wc -l` = 34 and `splitlines()` = 34
(newline-terminated). Slice content = 739 B in each file.

## Consistency with existing reports

- Identity (A 2,818 B / `8787971e…748b`; B 2,817 B / `8d94c63b…f246`; both 34 lines, tracked-clean,
  HEAD `dfdef82`) matches `review-work-p5-c4-files-s26.md:9`,
  `review-work-p5-c4-evidence-facts-s26.md:8`, `review-work-p5-c4-header-compliance-s26.md:13–14`,
  `phase5-c16-truncation-companion-draft-fix-s24.md:391`, and the sibling quote reports
  `work-p5-c4-l15-24-cc-s26.md` (which records the four differing lines L1/L2/L8/L21) and
  `work-p5-c4-l25-34-bt-s26.md`. Each file's snapshot copy is byte-identical.
- Quoted content matches prior line-level quotes: the L25 result line and skip-policy verdict are
  cited in `review-work-p5-c4-files-s26.md:12` and quoted in `work-p5-c4-l15-24-cc-s26.md:218`.
  Adjacent ranges are quoted in the `l1-10`, `l1-14` and `l15-24` reports. No conflicting quote found.
- Context note: C4 is the local codec-parity matrix with two legs (`USE_RUST=0` opt-out and
  `USE_RUST=1` opt-in), both 12/12 passed / 0 skipped / exit 0. This report merely quotes lines; it
  makes no criterion-status claim.

No discrepancy found.

## Verdict

L25–34 of both C4 evidence files are quoted verbatim above and verified byte-exact (the two blocks
are identical). Source files: A = 34 lines / 2,818 B / SHA-256 `8787971e…748b` (MD5
`295ff40d…b1e1`) / blob `46270b04…2d98`; B = 34 lines / 2,817 B / SHA-256 `8d94c63b…f246` (MD5
`1384ea28…5bc`) / blob `0b56d602…9717`; both tracked-clean at `dfdef82`. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l25-34-cd-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
