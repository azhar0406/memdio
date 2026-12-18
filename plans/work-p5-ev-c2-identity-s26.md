# P5-EV-C2-IDENTITY-S26 — `c2-byte-parity-final-s24.txt` identity (live)

**Task:** Verify, live and read-only, the size, line count and sha256 of
`phase5-results/c2-byte-parity-final-s24.txt` (C2 Rust byte-parity evidence).
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no
Git-mutating command; no benchmark, test or build. Reads used `ls`, `wc`, `sha256sum`, `git
ls-files/--error-unmatch/status/rev-parse/log`, and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All three identity fields reproduce live.** `phase5-results/c2-byte-parity-final-s24.txt` is
**7,551 bytes**, **148 lines**, and `sha256=b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`.
`ls` and `wc -c` agree on the byte count, and the file is tracked and clean at commit `dfdef82`
(blob `bf78e7d4…`).

## Identity (fresh, live)

| Property | Value | How |
|---|---|---|
| Size (bytes) | **7,551** | `ls -l` = 7551; `wc -c` = 7551 (agree) |
| Line count | **148** | `wc -l` = 148 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | `sha256sum` |
| Tracked | yes | `git ls-files --error-unmatch` exit 0 |
| Clean | yes | `git status --porcelain -- <path>` = 0 changes |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` | `git rev-parse HEAD:<path>` |
| Last commit | `dfdef82` — `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | `git log -1` |

## Conclusion

The identity of `phase5-results/c2-byte-parity-final-s24.txt` is confirmed live: **7,551 bytes / 148
lines / sha256 `b3edf050…757`**, tracked and clean at `dfdef82`. This is a re-measurement at HEAD
`e1b9066`; the recorded values (also cited in
`plans/work-p5-c2-evidence-size-s26.md`) match exactly. No source, plan, decision or evidence file was
modified; no Git-mutating command was run; no test/benchmark was executed.
