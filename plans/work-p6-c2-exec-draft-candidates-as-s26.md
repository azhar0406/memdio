# P6-C2-EXEC-DRAFT-CANDIDATES-AS-S26 — All live `plans/phase6-c2-*execution-plan-draft*.md` with byte size, line count, and SHA-256

**Task:** List every live `plans/phase6-c2-*execution-plan-draft*.md` file and record its byte size, line
count, and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used the shell glob, `wc`, `sha256sum`, and `git ls-files/--error-unmatch/status`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Six live files match the glob `plans/phase6-c2-*execution-plan-draft*.md`. Their byte size, line count, and
SHA-256 are recorded below. Only one of the six (`phase6-c2-q2-execution-plan-draft-s24.md`) is tracked in
Git; the other five are untracked (Git `??`).

## Candidate files

| # | File | Bytes | Lines | SHA-256 | Tracked |
|---:|---|---:|---:|---|:---:|
| 1 | `plans/phase6-c2-q1-execution-plan-draft-s25.md` | 2,996 | 45 | `032f2743…f4d4` | no (untracked) |
| 2 | `plans/phase6-c2-q2-execution-plan-draft-fix-s24.md` | 24,927 | 210 | `b768368c…ed9` | no (untracked) |
| 3 | `plans/phase6-c2-q2-execution-plan-draft-s24.md` | 3,875 | 63 | `7e78fc8e…a21e` | yes |
| 4 | `plans/phase6-c2-q5-execution-plan-draft-fix-s26.md` | 16,581 | 265 | `805ff0b7…f3b` | no (untracked) |
| 5 | `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` | 23,744 | 348 | `e40b60ab…de5` | no (untracked) |
| 6 | `plans/phase6-c2-q5-execution-plan-draft-s25.md` | 14,163 | 245 | `cfe8a05d…434` | no (untracked) |

Full SHA-256 values:

| File | SHA-256 |
|---|---|
| `phase6-c2-q1-execution-plan-draft-s25.md` | `032f27433ed461dd68e897270012b431d9260eae6430b116e135a5559921f4d4` |
| `phase6-c2-q2-execution-plan-draft-fix-s24.md` | `b768368c2ae00e91f815fcf3b27e348265eecce46eb0ddb394257b89353e5ed9` |
| `phase6-c2-q2-execution-plan-draft-s24.md` | `7e78fc8eb0b9f465c47531e0609efb666d11a9eb84fc4a08af1da5e6b381a21e` |
| `phase6-c2-q5-execution-plan-draft-fix-s26.md` | `805ff0b73ad126fd2e0851d2ff0ff4c529ec9cfb1d3ae65cf50dbddc010acf3b` |
| `phase6-c2-q5-execution-plan-draft-fix3-s26.md` | `e40b60ab492576dc7077f6ce4c2cad91d01156ca632ac782a8369e172f60fde5` |
| `phase6-c2-q5-execution-plan-draft-s25.md` | `cfe8a05deb5fff40c138fa9c4681d49774715ecc93a7bea0d5a3871745e45434` |

## Tracking note

- `plans/phase6-c2-q2-execution-plan-draft-s24.md` — **tracked** in Git, working tree **clean** (0 changes).
- The other five files are **untracked** (Git status `??`). In this listing a per-file `git status
  --porcelain` count of `1` corresponds to the `?? <file>` line, i.e. the file exists live but is not
  committed.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Six live files match `plans/phase6-c2-*execution-plan-draft*.md`, listed above with byte size, line count,
and SHA-256. Only `phase6-c2-q2-execution-plan-draft-s24.md` is tracked (clean); the remaining five
(`q1-…-s25`, `q2-…-fix-s24`, `q5-…-fix-s26`, `q5-…-fix3-s26`, `q5-…-s25`) are untracked. No file was modified
during this task.
