# P5-EV-C10-IDENTITY-S26 — `c10-no-pymc-grep.txt` identity (live)

**Task:** Verify, live and read-only, the size, line count and sha256 of
`phase5-results/c10-no-pymc-grep.txt` (C10 no-`_PyMC`-framing evidence).
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no
Git-mutating command; no benchmark, test or build. Reads used `ls`, `wc`, `sha256sum`, `git
ls-files/--error-unmatch/status/rev-parse/log`, and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All three identity fields reproduce live.** `phase5-results/c10-no-pymc-grep.txt` is **447 bytes**,
**9 lines**, and `sha256=311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`.
`ls` and `wc -c` agree on the byte count, and the file is tracked and clean at commit `dfdef82`
(blob `d86eb476…`).

## Identity (fresh, live)

| Property | Value | How |
|---|---|---|
| Size (bytes) | **447** | `ls -l` = 447; `wc -c` = 447 (agree) |
| Line count | **9** | `wc -l` = 9 |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | `sha256sum` |
| Tracked | yes | `git ls-files --error-unmatch` exit 0 |
| Clean | yes | `git status --porcelain -- <path>` = 0 changes |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` | `git rev-parse HEAD:<path>` |
| Last commit | `dfdef82` — `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | `git log -1` |

## Conclusion

The identity of `phase5-results/c10-no-pymc-grep.txt` is confirmed live: **447 bytes / 9 lines /
sha256 `311b2b00…07a4c`**, tracked and clean at `dfdef82`. This is a re-measurement at HEAD `e1b9066`;
the recorded values (also cited in
`plans/work-p5-c10-header-verify-s26.md` and `plans/work-p5-c10-claims-s26.md`) match exactly. No
source, plan, decision or evidence file was modified; no Git-mutating command was run; no
test/benchmark was executed.
