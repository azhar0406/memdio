# WORK — P5 C8 green-run evidence file identity, live (s26)

**Task:** verify the size, line count and SHA-256 of
`phase5-results/c8-native-green-run.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git hash-object/ls-files/log` and in-memory Python. No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T14:40:11Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live measurements — all three requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **1,212 bytes** | `stat` = 1,212; `wc -c` = 1,212 |
| **Line count** | **11 lines** | `wc -l` = 11; `splitlines()` = 11; file ends with `\n` |
| **SHA-256** | **`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`** | Python `hashlib` = `sha256sum` (identical) |

Supporting identity facts: git blob `441bd6c8e1c0a8465263fd37996988de96f41b47`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`,
mtime 2026-12-17T03:35:21Z, last commit `dfdef82`.

## Consistency with existing reports

All three values exactly match the figures recorded across existing C8 reports:
`work-p5-c8-approval-status-s26.md:30`, `review-work-p5-c8-files-s26.md:9`
(1,212 B / `49e12730…`, "Match"), `work-p5-evidence-map-s26.md:49`, `work-p5-exit-path-s26.md:84`,
and `plans/work-p5-ev-c8-identity-s26.md` (the paired two-file identity check). No discrepancy found.

## Verdict

All three requested properties reproduce live: **1,212 bytes, 11 lines, SHA-256 `49e12730…57fd057f`**,
tracked-clean at `dfdef82`. This was a read-only identity check — no test rerun, regeneration,
criterion acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-ev-c8-green-identity-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
