# WORK — C7 opt-out-leg evidence identity, live (s26-F, revised)

**Task:** record the size, line count and SHA-256 of `phase5-results/c7-optout-leg-s24.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git hash-object/ls-files/status/log` and in-memory Python. No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T15:08:15Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

**Revised:** this report is the revised form of `plans/work-p5-c7-evidence-lines-f-s26.md`
(54 lines / 2,718 B, SHA-256 `e6ebb88a7539085354de6f94ed3ed94925a4405a794d69d82fb74415f5e02024`),
applying the two required changes from the review `plans/review-work-p5-c7-evidence-lines-f-s26.md`
(Verdict **CHANGES_REQUESTED**). All verified measurements are unchanged; only the two citation
claims are corrected. See "What changed" at the end.

## Live measurements — all three requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **1,256 bytes** | `stat` = 1,256; `wc -c` = 1,256 |
| **Line count** | **16 lines** | `wc -l` = 16; `splitlines()` = 16; file ends with `\n` |
| **SHA-256** | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** | Python `hashlib` = `sha256sum` (identical) |

Supporting identity facts: git blob `55287bf8dd8214417537a61932ecf391abeb00d3`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`,
mtime 2026-12-17T06:51:55Z, last commit `dfdef82`.

## Consistency with existing reports

All three values agree with the figures recorded across the C7 reports:

- Size 1,256 B / 16 lines / SHA-256 `7cf06505…63ca58` — `review-work-p5-c7-files-s26.md:9`,
  `review-work-p5-c7-optout-exit-s26.md:13`, `review-work-p5-c7-status-fix-s25.md:13`,
  `work-p5-c7-approval-status-s26.md:28,61`.
- `work-p5-c4567-recheck-fix-s26.md:25` corroborates the size (1,256 B) and the SHA-256, plus the
  separate test result (`16 passed`, exit 0); it does **not** record the 16-line count (the file
  contains no `16 lines` statement anywhere), so it is cited here for size/hash and the 16-pass
  result only.
- `work-p5-evidence-hash-inventory-s26.md:57` (the C7 row: `| c7-optout-leg-s24.txt | 1256 |
  7cf06505…63ca58 |`) corroborates size + SHA-256; `review-work-p5-index-refresh-s25.md:14`
  (`c7 1,256 B/16`) corroborates size + line count (not the hash).
- `work-p5-c7-approval-status-s26.md:139` records that an older `work-p5-c7-evidence-lines-s26.md`
  stated **1,312 B** (wrong; 56 B high); the live 1,256 B measured here confirms that earlier
  figure was the defect and not the current state.

No discrepancy with the current reports.

## Verdict

All three requested properties reproduce live for `phase5-results/c7-optout-leg-s24.txt`:
**1,256 bytes, 16 lines, SHA-256 `7cf06505…63ca58`**, tracked-clean at `dfdef82` with blob
`55287bf8…`, consistent with every current cited report. This was a read-only identity check — no
test rerun, regeneration, criterion acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-evidence-lines-f-fix-s26.md` | created (this revised report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.

## What changed (fix annotations, quoting the review's original wrong phrasing)

This revised report applies the **two required changes** from the review
(`plans/review-work-p5-c7-evidence-lines-f-s26.md`, Verdict **CHANGES_REQUESTED**) to the
original `plans/work-p5-c7-evidence-lines-f-s26.md` (54 lines / 2,718 B, SHA-256
`e6ebb88a…5e02024`). All verified facts (the live measurements of 1,256 B / 16 lines / SHA-256
`7cf06505…63ca58`, the git identity facts, and the 1,312 B defect description) are **unchanged**;
only the two citation claims are fixed as the review required.

**Change 1 — narrow the all-three-values citation (original report `:29–31`):**
- Original (over-broad): the bullet cited `work-p5-c4567-recheck-fix-s26.md:25` together with the
  four other sources as recording **all three values** (size / 16 lines / SHA-256).
- Fixed: `work-p5-c4567-recheck-fix-s26.md:25` was **removed from the all-three-values bullet**
  and moved to its own bullet that states precisely what it records: `1,256 B, SHA-256
  7cf06505…63ca58; 16 passed, exit 0` — i.e. it corroborates **size + SHA-256 and the separate
  16-pass test result**, but **not** the 16-line count (verified live: no `16 lines` statement
  anywhere in that file). The four remaining all-three-values citations
  (`review-work-p5-c7-files-s26.md:9`, `review-work-p5-c7-optout-exit-s26.md:13`,
  `review-work-p5-c7-status-fix-s25.md:13`, `work-p5-c7-approval-status-s26.md:28,61`) are
  unchanged and each was re-verified live (all record 1,256 B / 16 lines / the SHA-256).

**Change 2 — correct and separate the citations (original report `:32–33`):**
- Original (wrong + conflated): "Same size/hash corroborated in
  `work-p5-evidence-hash-inventory-s26.md:11` and `review-work-p5-index-refresh-s25.md:14`
  (1,256 B / 16 lines)."
- Fixed: verified live, `work-p5-evidence-hash-inventory-s26.md:11` is **blank**; the actual C7
  size/hash row is at **`:57`** — and that row records **size + SHA-256 only** (no line count).
  Meanwhile `review-work-p5-index-refresh-s25.md:14` records **size + line count**
  (`c7 1,256 B/16`), **not the hash**. The combined "same size/hash" wording is therefore
  replaced by two precise mappings: inventory **`:57`** for size + SHA-256, index-refresh **`:14`**
  for size + line count.

**Mechanical note:** the "Files" table now names this revised report
(`plans/work-p5-c7-evidence-lines-f-fix-s26.md`) in place of the original file name, since this
is the file created by the revision. The original report
(`plans/work-p5-c7-evidence-lines-f-s26.md`) is left untouched on disk.

*Read-only. No source, test, evidence, plan, decision or review file was edited beyond the
creation of this revised report; no Git mutation; no benchmark; no test command was
re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files`, `sed -n`) were used.*