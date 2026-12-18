# P5-EV-C6-IDENTITY-S26 — `c6-loader-pipeline-parity-s24.txt` identity (live)

**Task:** Verify, live and read-only, the size, line count and sha256 of
`phase5-results/c6-loader-pipeline-parity-s24.txt` (C6 loader-contract evidence).
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no
Git-mutating command; no benchmark, test or build. Reads used `ls`, `wc`, `sha256sum`, `git
ls-files/--error-unmatch/status/rev-parse/log`, and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All three identity fields reproduce live.** `phase5-results/c6-loader-pipeline-parity-s24.txt` is
**1,895 bytes**, **24 lines**, and `sha256=f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`.
`ls` and `wc -c` agree on the byte count, and the file is tracked and clean at commit `dfdef82`
(blob `cbcc1814…`).

## Identity (fresh, live)

| Property | Value | How |
|---|---|---|
| Size (bytes) | **1,895** | `ls -l` = 1895; `wc -c` = 1895 (agree) |
| Line count | **24** | `wc -l` = 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | `sha256sum` |
| Tracked | yes | `git ls-files --error-unmatch` exit 0 |
| Clean | yes | `git status --porcelain -- <path>` = 0 changes |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` | `git rev-parse HEAD:<path>` |
| Last commit | `dfdef82` — `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | `git log -1` |

## Conclusion

The identity of `phase5-results/c6-loader-pipeline-parity-s24.txt` is confirmed live: **1,895 bytes /
24 lines / sha256 `f157e654…c08c0`**, tracked and clean at `dfdef82`. This is a re-measurement at HEAD
`e1b9066`; the recorded values (also cited in
`plans/work-p5-c6-evidence-exist-check-s26.md` and the s24 evidence) match exactly. No source, plan,
decision or evidence file was modified; no Git-mutating command was run; no test/benchmark was
executed.
