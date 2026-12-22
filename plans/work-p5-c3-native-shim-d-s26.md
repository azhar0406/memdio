# WORK — C3 native-shim helper identity, live (s26-D)

**Task:** record the size, line count and SHA-256 of `tests/_parity_native.py` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git hash-object/ls-files/status/log` and in-memory Python. No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T15:03:06Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live measurements — all three requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **12,626 bytes** | `stat` = 12,626; `wc -c` = 12,626 |
| **Line count** | **313 lines** | `wc -l` = 313; `splitlines()` = 313; file ends with `\n` |
| **SHA-256** | **`01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa`** | Python `hashlib` = `sha256sum` (identical) |

Supporting identity facts: git blob `1915606819a1f60c6d08483b72f55a939eff37f7`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`,
mtime 2026-12-16T18:56:25Z, last commit `dfdef82`.

## Consistency with existing reports

All three values agree with the figures recorded across the C3/C8/C123 reports:

- SHA-256 `01aacb2c…5bc9baaa` — `review-work-p5-c123-recheck-s26.md:18`, `work-p5-c123-recheck-s26.md:187`,
  `work-p5-c8-ready-check-fix-s23.md:30,62`, `work-p5-c8-rerun-s23.md:21`,
  `work-p5-c5-determinism-s25.md:66`, `work-p5-commit-staging-plan-fix-s24.md:56,356`.
- Git blob `1915606…` — `work-p5-c4-evidence-audit-s23.md:90`, `work-p5-c8-ready-check-fix-s23.md:31,65`.
- Size 12,626 B — `review-work-p5-c15-files-s26.md:25`, `work-p5-c7-status-fix3-s25.md:47`,
  `work-p5-c123-recheck-s26.md:187`.

No discrepancy found. The recorded hash/blob also match the source-hash line (`L22`) and blob list
inside `phase5-results/c8-red-leg-scratch-venv.txt` and the C3 locator helper blob at
`c3-native-python-byte-parity.txt:47`.

## Verdict

All three requested properties reproduce live for `tests/_parity_native.py`: **12,626 bytes, 313
lines, SHA-256 `01aacb2c…5bc9baaa`**, tracked-clean at `dfdef82` with blob `1915606819…`. Consistent
with every cited report. This was a read-only identity check — no test rerun, regeneration, criterion
acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-native-shim-d-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
