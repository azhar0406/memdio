# WORK — P5 C5 evidence file identity, live (s26)

**Task:** verify the size, line count and SHA-256 of `phase5-results/c5-codec-determinism-s24.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. All checks read the file
(`stat`, `wc`, `sha256sum`, `git hash-object`; in-memory Python). No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T14:38:00Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live measurements — all three requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **858 bytes** | `stat` = 858; `wc -c` = 858 |
| **Line count** | **19 lines** | `wc -l` = 19; `splitlines()` = 19; file ends with `\n` |
| **SHA-256** | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** | Python `hashlib` and `sha256sum` agree exactly |

Supporting identity facts: git blob `45398588c2b640dcca17b6580545776a5cc0b0b8`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`,
mtime 2026-12-17T06:50:58Z, last commit `dfdef82` (2026-12-17 08:28:07Z).

## Consistency with existing reports

The three measured values exactly match the figures recorded across the existing C5 reports:
`work-p5-c5-evidence-facts-s26.md:17–20` (858 B / 19 L / `9e2b1353…` / blob `45398588…`),
`work-p5-c5-determinism-facts-s26.md:18–20`, `work-p5-c5-evidence-ls-s26.md:26–28`,
`work-p5-c5-evidence-facts-check-s26.md:13–15` (all YES), `work-p5-c5-approval-status-s26.md:21`,
and `work-p5-c4567-recheck-fix-s26.md:23`. No discrepancy found.

## Verdict

All three requested properties reproduce live: **858 bytes, 19 lines, SHA-256 `9e2b1353…17a41`**,
consistent with every cited report. This was a read-only identity check — no test rerun, regeneration,
criterion acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-ev-c5-identity-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
