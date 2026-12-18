# WORK — C7 opt-out-leg evidence identity, live (s26-F)

**Task:** record the size, line count and SHA-256 of `phase5-results/c7-optout-leg-s24.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git hash-object/ls-files/status/log` and in-memory Python. No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T15:08:15Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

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
  `work-p5-c7-approval-status-s26.md:28,61`, `work-p5-c4567-recheck-fix-s26.md:25`.
- Same size/hash corroborated in `work-p5-evidence-hash-inventory-s26.md:11` and
  `review-work-p5-index-refresh-s25.md:14` (1,256 B / 16 lines).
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
| `plans/work-p5-c7-evidence-lines-f-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
