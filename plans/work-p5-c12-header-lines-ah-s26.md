# P5-C12-HEADER-LINES-AH-S26 — First 5 lines (verbatim) and line count of `phase5-results/c12-rust-verification-loop.txt`

**Task:** Record the first 5 lines of `phase5-results/c12-rust-verification-loop.txt` verbatim and the file's
line count.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sed`, `cat` (with `cat -A` for whitespace), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **107 lines / 6,875 bytes**, tracked and clean (HEAD blob `4bc8a784…`). The first 5 lines are
quoted verbatim below (line 1 contains an em dash, `—`, U+2014; line 5 is a bare comment marker `#`).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## First 5 lines (verbatim)

```
1:# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
2:# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
3:#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
4:# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
5:#
```

- Line 1 contains an em dash (—, U+2014) before `REFRESHED`.
- Line 3 is indented 8 spaces; line 4 is indented 4 spaces.
- Line 5 is a bare comment marker (`#`) with no trailing text.

## Line count

| Measure | Value |
|---|---|
| Lines (`wc -l`) | 107 |
| Bytes (`wc -c`) | 6,875 |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 bytes**, tracked and clean (blob
`4bc8a784…`). Its first 5 lines are quoted verbatim above: a criterion-12 header line (line 1, with an em
dash) recording the refresh/session/toolchain-fix context, a repo/HEAD line (line 2), a dirty-worktree
annotation (line 3), the cargo working-directory line (line 4), and a bare comment separator (line 5).
