# P5-C12-CRITERIA-EXACT-AE-S26 — Criterion 12 exact text from `phase5-exit-criteria.md:16` (line number + byte length)

**Task:** Quote criterion 12's exact text from `phase5-exit-criteria.md` (line 16), with its line number
and byte length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 12 is on **line 16** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). The criterion's claim title is `12. **Rust verification loop passes.**`. The full L16 line — claim,
proof command, expected result, and `Local-only` scope — is a **pure-ASCII** single line (no non-ASCII
characters) of **213 bytes** content (214 bytes including the trailing newline). There is no trailing whitespace. The exact
text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 12 line | **16** |

## Criterion 12 (verbatim, line 16)

```
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
```

Byte length for line 16:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 213 |
| Bytes, UTF-8 (excluding newline) | **213** |
| Bytes (including trailing `\n`) | 214 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 12

- **Claim:** `Rust verification loop passes`.
- **Proof:** `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo
  test --locked && cargo machete && cargo deny check)` exits 0 — the full Rust verification loop (fmt,
  clippy with `-D warnings`, locked test suite, dependency machete, and deny check) runs green.
- **Scope note:** `Local-only.`

This matches the Rust verification-loop evidence recorded in
`phase5-results/c12-rust-verification-loop.txt` (task P5-C12-SNAPSHOT-COPIES-T-S26), which documents the
same cargo steps with exit codes.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 12 of `phase5-exit-criteria.md` is the single line **16**, quoted verbatim above. Its **byte
length is 213 bytes** (214 bytes including the trailing newline); it is pure ASCII (213 characters, no
non-ASCII characters, no trailing whitespace). It asserts that the Rust verification loop passes — the
combined `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`,
`cargo machete`, and `cargo deny check` commands (run from `memdio-rs`) exit 0 — and is marked
`Local-only.`
