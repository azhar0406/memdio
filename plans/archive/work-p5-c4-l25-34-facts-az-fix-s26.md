# WORK — L25–34 verbatim + hashes of both C4 codec-matrix files (s26-AZ) — FIX

**Task:** Correct `plans/work-p5-c4-l25-34-facts-az-s26.md` per `plans/review-work-p5-c4-l25-34-facts-az-s26.md` (CHANGES_REQUESTED, 2 changes). The two corrected statements are in the Mode/Capture paragraphs and the Files section; every measured fact was re-verified live and is unchanged.

**Task:** quote lines 25–34 verbatim of both C4 evidence files, with hashes.

**Mode:** READ-ONLY. This report file itself was created by this task; no *other* workspace file
was created or changed by it. Checks used `stat`, `wc`, `sha256sum`, `md5sum`,
`git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`, UTF-8 byte
counts/code points). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:25:57Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time there were exactly two
**tracked** changes, ` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent
agent / pre-existing; this read-only task touched only the report file). The **full**
`git status --porcelain` listing is not limited to those two entries: it also contains thousands of
untracked paths from concurrent agents (3,811 at review time; 3,924 re-measured at fix time,
2026-12-18T03:40Z, i.e. 3,926 entries total = 2 tracked + 3,924 untracked). The untracked count is
volatile and none of those paths belong to this task.

## Source identity + hashes (live)

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Full path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Exists / tracked / clean | yes / yes / yes | yes / yes / yes |
| Size / lines | **2,818 B** / **34 lines** | **2,817 B** / **34 lines** |
| **SHA-256** | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Commit / mtime / mode | `dfdef82` / 2026-12-17T04:35:42Z / `0644` | `dfdef82` / 2026-12-17T04:35:51Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs | LF-only (0 CR), 0 tabs |

Both `wc -l` = 34 = `splitlines()` (newline-terminated); `git ls-files --error-unmatch` exit 0 and
`git status --porcelain -- <path>` empty for both. Each file has 18 non-ASCII bytes — the U+2014
em dash (`—`) in L25, appearing with different multiplicity in the two files' longer text. All other
bytes are ASCII. The 1 B size difference (2,818 vs 2,817) comes from an earlier timing line
(USE_RUST0 `12 passed in 14.66s` vs USE_RUST1 `12 passed in 9.34s`); **L25–34 are byte-identical
across both files.**

## File 1 — `…USE_RUST0.txt` L25–34 verbatim (line number + `|` prefix added for display)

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

## File 2 — `…USE_RUST1.txt` L25–34 verbatim (line number + `|` prefix added for display)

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

Byte counts (UTF-8, excluding LF), identical for both files: L25 92 (includes the 3-byte U+2014 em
dash), L26 66, L27 82, L28 80, L29 72, L30 80, L31 76, L32 40, L33 83, L34 68 — **sum 739 B** for
L25–34. The section is a result/footer block: L25–26 the PASS + zero-skip assertion, L27–32 the
12-test required set (collected via `--collect-only -q`), L33–34 the skip-policy verdict.

## Byte-exact verification

A programmatic diff of the 10 quoted lines per file against each source `splitlines()` confirms
**L25–34 are byte-exact for both files**, including the U+2014 em dash in L25, the two-space indent
on L28–L31, and the line break at L33→L34 splitting the quoted `"fail the evidence if any required
test is skipped"` rule. The two files' L25–34 blocks are byte-identical to each other. Line count
confirmed two ways per file: `wc -l` = 34 and `splitlines()` = 34.

## Consistency with existing reports

- Identity (USE_RUST0 2,818 B / `8787971e…` / 04:35:42Z / blob `46270b04`; USE_RUST1 2,817 B /
  `8d94c63b…` / 04:35:51Z / blob `0b56d602`; both 34 lines, `dfdef82`, tracked-clean) matches
  `review-work-p5-c4-approval-status-s26.md:7`, `review-work-p5-c4-files-s26.md:9`,
  `review-work-p5-c4-header-missing-s26.md:7`, `work-p5-c4-approval-status-check-s26.md:12-13`,
  `work-p5-c4-approval-status-s26.md:45`, `work-p5-c4-audit-check-s26.md:14-16`,
  `work-p5-c4-evidence-facts-ar-s26.md:22`, `work-p5-c4-evidence-facts-s26.md:16-17`, and the
  `source-snapshot-final-s24/manifest.json` entries cited in `work-p5-c4-audit-check-s26.md:16`.
- The quoted footer content matches `review-work-p5-c4-files-s26.md:11` ("both line 25
  `12 passed / 0 failed / 0 skipped / 0 errored`, exit code 0, and the skip-policy verdict") and the
  12-test set enumerated in `work-p5-c11-test-evidence-s24.md:95` and the C2 test-count reports.
  No conflicting quote found.

No discrepancy found.

## Verdict

L25–34 of both C4 codec-matrix evidence files are quoted verbatim above and verified byte-exact.
USE_RUST0: 2,818 B / 34 lines / SHA-256 `8787971e…d42b748b` / MD5 `295ff40d…b1e1`; USE_RUST1: 2,817 B /
34 lines / SHA-256 `8d94c63b…85f246` / MD5 `1384ea28…45bc`; both tracked-clean at `dfdef82`,
04:35:42Z / 04:35:51Z. Criterion 4 is local-only (`phase5-exit-criteria.md:8`); this is a read-only
quote and hash check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l25-34-facts-az-s26.md` | created (this report) |

This report is the only file this task created; no other workspace file was created or changed by
this task. At verify time there were exactly two tracked changes, ` M memdio-issues.md` (concurrent
agent) and ` M status.md` (pre-existing), neither made here; the full porcelain listing additionally
holds thousands of untracked paths from other agents (3,811 at review time; 3,924 re-measured at fix
time), none belonging to this task.
