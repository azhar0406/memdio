# WORK — C1 final-goldens evidence identity, live (s26-F)

**Task:** record the size, line count and SHA-256 of
`phase5-results/c1-goldens-check-final-s24.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git hash-object/ls-files/status/log` and in-memory Python. No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T15:06:57Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live measurements — all three requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **5,093 bytes** | `stat` = 5,093; `wc -c` = 5,093 |
| **Line count** | **80 lines** | `wc -l` = 80; `splitlines()` = 80; file ends with `\n` |
| **SHA-256** | **`0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`** | Python `hashlib` = `sha256sum` (identical) |

Supporting identity facts: git blob `2232c07a9d5e5b89cf4febc1d2c3a9183175b038`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`,
mtime 2026-12-17T07:52:11Z, last commit `dfdef82`.

## Consistency with existing reports

All three values agree with the figures recorded across the C1 reports:

- Size 5,093 B / 80 lines / SHA-256 `0b8f76d4…a6aea` — `work-p5-c1-approval-status-s26.md:30,64`,
  `work-p5-c1-approval-status-check-s26.md:13`, `work-p5-c1-latest-facts-check-s26.md:11`,
  `review-work-p5-c123-recheck-s26.md:12`.
- Git blob `2232c07` — `work-p5-c1-approval-status-s26.md:30,64`,
  `work-p5-c1-approval-status-check-s26.md:13`.
- mtime 07:52:11Z / frozen-snapshot header — `review-work-p5-c1-golden-check-s25.md:29`,
  `work-p5-c1-golden-check-fix-s25.md:59`, `work-p5-c1-check-snapshot-check-s26.md:27`.

No discrepancy found.

## Verdict

All three requested properties reproduce live for `phase5-results/c1-goldens-check-final-s24.txt`:
**5,093 bytes, 80 lines, SHA-256 `0b8f76d4…a6aea`**, tracked-clean at `dfdef82` with blob
`2232c07a…`, consistent with every cited report. This was a read-only identity check — no test
rerun, regeneration, criterion acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-evidence-lines-f-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
