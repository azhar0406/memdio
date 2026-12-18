# P5-C4-EVIDENCE-LINES-F-S26 — size, lines and sha256 of both C4 evidence files (live)

**Task:** Record the size, line count and sha256 of both C4 evidence files live.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `wc`, `sha256sum`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both C4 codec-matrix evidence files were recorded live. Both are **tracked and clean** (git blob
resolves for each; `git status --porcelain` empty per file). Exactly two C4 evidence files exist at
top level under `phase5-results/`.

## Evidence files

### 1. `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`

| Property | Value |
|---|---|
| Size (bytes) | 2,818 |
| Lines | 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` |
| Tracked / clean | yes / 0 changes |

### 2. `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`

| Property | Value |
|---|---|
| Size (bytes) | 2,817 |
| Lines | 34 |
| SHA-256 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / 0 changes |

## Cross-check

The two files match the pair named in `phase5-results/INDEX.md:12` (`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`
and `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt (2)`) and were cited in the C2 review as the
two C4 artifacts. Both blobs resolve via `git ls-files --error-unmatch` and the files are clean.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No source or evidence file was modified; no Git-mutating
command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

Both C4 evidence files were recorded live: the `USE_RUST0` file is 2,818 B / 34 L (sha256
`8787971e…748b`) and the `USE_RUST1` file is 2,817 B / 34 L (sha256 `8d94c63b…f246`), both tracked
and clean.
