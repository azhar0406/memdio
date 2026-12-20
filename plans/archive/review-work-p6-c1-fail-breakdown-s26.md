# Review — P6 C1 strict-link failure breakdown (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-c1-fail-breakdown-s26.md` (SHA-256
`b9637756e32ac6db7115348a37c69fd26058b738f4c107b0dc1523c95235d1b3`) read-only using a fresh
in-memory `check_root` scan, a no-output-file CLI `--strict` run, all eight retained captures, Git
tracking checks, and byte/tuple comparisons at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- Fresh in-memory result: **890 targets, 531 OK, 0 WARN, 359 FAIL**, partitioned exactly into
  **101 live + 86 older + 86 final + 86 nested = 258 snapshot**, with zero outside those groups.
  The no-output-file CLI returned **exit 2** with the same 890/531/0/359 totals and 359 broken rows.
  Scanned-file counts have increased with concurrent Markdown writes, as the report's drift caveat
  anticipates; the failure set is unchanged.
- The eight live per-file counts are exactly 29/25/15/14/9/4/3/2. Live comprises 100 `.cao-tasks`
  findings plus the `phase3-linux-targets.md:320` typo; each snapshot tree has 85 + 1. All 29 failing
  file paths (eight live plus 21 snapshot copies) are Git-tracked.
- The seven shared files are byte-identical across live and all three snapshot trees, with exactly
  four copies each. The normalized 86-tuple sets are identical across the three trees and to live's
  non-master set; the live-only master file contributes the remaining 15.
- After normalizing whitespace in the retained text format, the fresh 359 `(path,line,target)` tuples
  and `/home/node/tmp/opencode/link-strict-s26.txt` have **0 only-fresh / 0 only-saved**. All eight
  retained files have the reported sizes, headers, and 359 rows. The 86 + 172 reconciliation and all
  arithmetic in §3.3/§5 are correct.

## Required change

1. **Qualify “22 distinct targets” as raw target strings** (`:107–108,127,131–132`). The fresh set
   confirms **22 distinct normalized raw `Finding.target` strings overall and within each layer**
   (21 `.cao-tasks` strings + one typo). However, it contains **88 distinct `Finding.resolved` missing
   paths overall**: 22 layer-specific resolved paths in each of live/older/final/nested. Thus the
   unqualified “22 distinct targets overall” and “snapshot trees introduce no new broken target” can
   contradict the cited earlier review's 88-resolved-target accounting. State that snapshots add no
   new **raw target string**, and optionally give the complementary **88 resolved missing paths**
   figure. This clarification does not alter the verified 101/258/359 occurrence counts.

No source, evidence, plan input, or Git state was modified; no output report was written by the
checker; no test, build, or benchmark was run. This review file is the only file written.
