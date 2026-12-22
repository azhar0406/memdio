# WORK — P5 C12 evidence file identity, live (s26)

**Task:** verify the size, line count and SHA-256 of
`phase5-results/c12-rust-verification-loop.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git hash-object/ls-files/log` and in-memory Python. No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no benchmark or test run.

**Capture:** 2026-12-17T14:40:29Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Live measurements — all three requested values

| Property | Measured live | Cross-check |
|---|---|---|
| **Size** | **6,875 bytes** | `stat` = 6,875; `wc -c` = 6,875 |
| **Line count** | **107 lines** | `wc -l` = 107; `splitlines()` = 107; file ends with `\n` |
| **SHA-256** | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** | Python `hashlib` = `sha256sum` (identical) |

Supporting identity facts: git blob `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`, file git-tracked
and clean (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty), mode `0o644`,
mtime 2026-12-17T07:46:33Z, last commit `dfdef82`.

## Consistency with existing reports

All three values exactly match the figures recorded in existing C8/C12 reports:
`plans/review-work-p5-c12-files-s26.md:9` ("6,875 B, 107 lines, SHA-256 `743c2444…fe79`, tracked …
clean. Exact.") and `plans/review-work-p5-c12-versions-facts-s26.md:7` ("107 lines / 6,875 bytes;
its SHA-256 begins `743c2444`"). No discrepancy found.

## Verdict

All three requested properties reproduce live: **6,875 bytes, 107 lines, SHA-256 `743c2444…fe79`**,
tracked-clean at `dfdef82`. This was a read-only identity check — no test rerun, regeneration,
criterion acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-ev-c12-identity-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
