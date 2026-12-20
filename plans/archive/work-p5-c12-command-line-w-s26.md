# P5-C12-COMMAND-LINE-W-S26 — Exact five cargo step command lines from `c12-rust-verification-loop.txt`

**Task:** Quote the exact five cargo step command lines, with line numbers, from
`phase5-results/c12-rust-verification-loop.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `grep`, `nl`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file lists exactly **five** `cargo` step commands, sequentially, under the
`# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` header at line 53.
They occupy **lines 54–58**. The two following `#   then:` lines (maturin, pytest, lines 59–60) are not
cargo commands and are excluded, as are the results block (exit codes, lines 63–69). All five reproduce
verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## The five cargo step command lines (lines 53–58)

```
53:# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):
54:#   1) cargo fmt --check
55:#   2) cargo clippy --all-targets -- -D warnings
56:#   3) cargo test --locked
57:#   4) cargo machete
58:#   5) cargo deny check
```

| Line | Cargo step | Command |
|---:|---|---|
| 53 | header | `# COMMANDS (sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain):` |
| 54 | 1 | `cargo fmt --check` |
| 55 | 2 | `cargo clippy --all-targets -- -D warnings` |
| 56 | 3 | `cargo test --locked` |
| 57 | 4 | `cargo machete` |
| 58 | 5 | `cargo deny check` |

## Corroborating exit codes (from the file's own results block, lines 63–67)

The file records that each of the five cargo steps exited 0 in the UTC window 2026-12-17T07:46:04Z–
07:46:09Z:

```
63:#   fmt      2026-12-17T07:46:04Z .. 2026-12-17T07:46:05Z  exit 0
64:#   clippy   2026-12-17T07:46:05Z .. 2026-12-17T07:46:07Z  exit 0
65:#   test     2026-12-17T07:46:07Z .. 2026-12-17T07:46:08Z  exit 0
66:#   machete  2026-12-17T07:46:08Z .. 2026-12-17T07:46:08Z  exit 0
67:#   deny     2026-12-17T07:46:08Z .. 2026-12-17T07:46:09Z  exit 0
```

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

The exact five cargo step command lines in
`phase5-results/c12-rust-verification-loop.txt` (lines 54–58, under the line-53 `COMMANDS` header) are
`cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`,
`cargo machete`, and `cargo deny check`. All are quoted verbatim above with line numbers, and the file's
own results block confirms each step exited 0.
