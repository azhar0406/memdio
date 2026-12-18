# P5-EV-C15-IDENTITY-S26 — `c15-parity-doc-set-equality.txt` identity (live)

**Task:** Verify, live and read-only, the size, line count and sha256 of
`phase5-results/c15-parity-doc-set-equality.txt` (C15 parity-doc-set-equality evidence).
**Mode:** READ-ONLY. No source, plan, decision, evidence or snapshot file was edited; no
Git-mutating command; no benchmark, test or build. Reads used `ls`, `wc`, `sha256sum`, `git
ls-files/--error-unmatch/status/rev-parse/log`, and in-memory shell.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

**All three identity fields reproduce live.** `phase5-results/c15-parity-doc-set-equality.txt` is
**2,342 bytes**, **41 lines**, and `sha256=5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`.
`ls` and `wc -c` agree on the byte count, and the file is tracked and clean at commit `dfdef82`
(blob `2adfcc8e…`).

## Identity (fresh, live)

| Property | Value | How |
|---|---|---|
| Size (bytes) | **2,342** | `ls -l` = 2342; `wc -c` = 2342 (agree) |
| Line count | **41** | `wc -l` = 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | `sha256sum` |
| Tracked | yes | `git ls-files --error-unmatch` exit 0 |
| Clean | yes | `git status --porcelain -- <path>` = 0 changes |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` | `git rev-parse HEAD:<path>` |
| Last commit | `dfdef82` — `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` | `git log -1` |

## Conclusion

The identity of `phase5-results/c15-parity-doc-set-equality.txt` is confirmed live: **2,342 bytes /
41 lines / sha256 `5d62a968…f3df`**, tracked and clean at `dfdef82`. This is a re-measurement at HEAD
`e1b9066`; the file is byte-identical to its committed blob. No source, plan, decision or evidence file
was modified; no Git-mutating command was run; no test/benchmark was executed.
