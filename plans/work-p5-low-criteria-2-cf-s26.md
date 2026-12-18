# P5-LOW-CRITERIA-2-CF-S26 — Criterion 2 exact text from `phase5-exit-criteria.md` (line 6)

**Task:** Print the exact text of **criterion 2** from `plans/phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), `python3` (byte/code-point + trailing-whitespace check), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 2 is on **line 6** of `plans/phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
SHA-256 `3f72eb3b…6608df`, tracked and clean (HEAD blob `b7e79fdb…`). Criterion 2 is the item labelled
`2.` in the numbered list of exit criteria, and its exact text is reproduced below. The line is
**pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and a Python code-point scan) and has
**no trailing whitespace** (confirmed with `cat -A`).

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size (bytes) | 6,116 |
| Lines (`wc -l`) | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l phase5-exit-criteria.md` | 29 |
| Bytes | `wc -c phase5-exit-criteria.md` | 6,116 |
| SHA-256 | `sha256sum phase5-exit-criteria.md` | `3f72eb3b…6608df` |

## Criterion 2 — line number and exact text

**Line number:** 6 (label `2.`)

Exact text of line 6:

```
2. **Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**
```

## Notes on the text

- **Label** — `2.` (numbered criterion 2 in the list).
- **Statement** — "**Rust byte parity passes.**"
- **Proof** — `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0, i.e. building and
  running the `byte_parity` test in `memdio-rs` under `--locked` succeeds.
- **Leg** — "**Local-only.**"
- **Non-ASCII** — none; the line is pure ASCII.
- **Trailing whitespace** — none (confirmed with `cat -A`, which shows a single `$` line-terminator
  after `**Local-only.**` and no `M-` or trailing-space markers).

## Non-ASCII inventory (line 6)

None — the line is pure ASCII.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Criterion 2 of `plans/phase5-exit-criteria.md` is on **line 6** and its exact text is printed above.
It states that Rust byte parity passes, proving it with `cd memdio-rs && cargo test --locked
--test byte_parity` exiting 0, and is Local-only. The line is pure ASCII with no trailing whitespace.
