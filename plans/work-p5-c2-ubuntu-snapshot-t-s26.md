# P5-C2-UBUNTU-SNAPSHOT-T-S26 — Snapshot copies of `c2-byte_parity-ubuntu.txt` (sizes + sha256)

**Task:** Locate all snapshot copies of `c2-byte_parity-ubuntu.txt` and record sizes and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `find`, `wc`, `sha256sum`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

There are exactly **4 copies** of `c2-byte_parity-ubuntu.txt` in the repo. All are byte-identical
(4,538 B / 92 lines, SHA-256 `f9304987…143dd`) and all are tracked and clean with the same HEAD blob
(`4d2b7bb8…`). The copies are: the top-level file at `phase5-results/`, one copy inside each of the two
snapshot trees (`source-snapshot-final-s24` and `source-snapshot-s24`), and one more copy nested inside
`source-snapshot-final-s24`'s embedded `source-snapshot-s24`.

## Copies (all identical)

| # | Path | Size | Lines | SHA-256 | Git blob | Tracked / clean |
|---|---|---:|---:|---|---|:---:|
| 1 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | 92 | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | `4d2b7bb8…` | yes / 0 |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | 92 | `f9304987…143dd` | `4d2b7bb8…` | yes / 0 |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | 92 | `f9304987…143dd` | `4d2b7bb8…` | yes / 0 |
| 4 | `phase5-results/source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | 92 | `f9304987…143dd` | `4d2b7bb8…` | yes / 0 |

Notes on nesting:

- `source-snapshot-final-s24` embeds a full copy of `source-snapshot-s24` under
  `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/` (a snapshot-of-a-snapshot), so
  copy #3 is the c2-ubuntu file as preserved inside that embedded snapshot.
- Copy #1 is the top-level evidence file; copies #2, #3, #4 are the equivalent files preserved inside the
  two snapshots. All four share the same size, line count, and SHA-256, confirming they are identical.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file was created, moved, deleted, or modified; no
Git-mutating command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

`c2-byte_parity-ubuntu.txt` appears in exactly **4** locations — the top-level `phase5-results/` plus
copies inside `source-snapshot-final-s24`, inside `source-snapshot-final-s24`'s embedded
`source-snapshot-s24`, and inside `source-snapshot-s24`. All four are byte-identical: **4,538 B / 92
lines**, SHA-256 `f9304987…143dd`, tracked and clean with HEAD blob `4d2b7bb8…`.
