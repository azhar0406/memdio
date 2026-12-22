# P5-C10-EVIDENCE-LINES-F-S26 — size, lines and sha256 of C10 evidence file (live)

**Task:** Record the size, line count and sha256 of `phase5-results/c10-no-pymc-grep.txt` live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, `stat`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The C10 evidence file of record `phase5-results/c10-no-pymc-grep.txt` was recorded live. It is
**tracked and clean** (git blob resolves; `git status --porcelain` empty), and it is the **only**
`c10-*` evidence file at top level under `phase5-results/`.

## Evidence file

`phase5-results/c10-no-pymc-grep.txt`:

| Property | Value |
|---|---|
| Size (bytes) | 447 |
| Lines | 9 |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` |
| Tracked / clean | yes / 0 changes |
| mtime | 2026-12-16 18:45:20 UTC |

## Cross-check

This is the C10 (no `_PyMC` framing authority) evidence cited across the s26 C10 reports and the
INDEX.md status. Exactly one `c10-*` file exists under `phase5-results/`, and its git blob resolves
via `git ls-files --error-unmatch`.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source or evidence file was modified; no Git-mutating
command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

The C10 evidence file `phase5-results/c10-no-pymc-grep.txt` was recorded live: **447 B / 9 lines /
sha256 `311b2b00…07a4c`**, tracked and clean (blob `d86eb476…`), the sole C10 evidence artifact.
