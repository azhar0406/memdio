# P5-C12-CRITERIA-BYTE-LEN-AR-S26 — Byte/char length and quoted text of criterion 12 in `phase5-exit-criteria.md:16`

**Task:** Quote criterion 12 from `phase5-exit-criteria.md:16` and record its byte and character length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `sed`/`cat -A` (whitespace), `python3` (UTF-8 line extract + byte/char/non-ASCII/em-dash
counts), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 12 occupies a single line — **line 16** of `phase5-exit-criteria.md` — and is **213 bytes / 213
characters**, with **no non-ASCII** content (0 em dashes, 0 en dashes, 0 curly quotes), **pure ASCII**, and
**no trailing whitespace**. This is consistent with the earlier exact-criterion reading
(P5-C12-CRITERIA-EXACT-AE-S26).

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Line number of criterion 12 | 16 (single-line criterion) |
| Tracked / clean | yes / 0 changes |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |

## Quoted text (criterion 12, line 16, verbatim)

```
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
```

## Byte / character length

| Measure | Value |
|---|---|
| Bytes (`len(utf-8 encoded)`) | 213 |
| Characters (`len(str)`) | 213 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014) | 0 |
| En dashes (U+2013) | 0 |
| Curly quotes (U+201C / U+201D) | 0 |
| Trailing whitespace | none |

Because the line is pure ASCII, the byte length and character count are identical (213).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 12 in `phase5-exit-criteria.md:16` reads:

> `12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**`

It is a single-line criterion of **213 bytes / 213 characters**, pure ASCII (0 non-ASCII, 0 em/en dashes, 0
curly quotes) with no trailing whitespace. This matches the Rust verification-loop evidence in
`c12-rust-verification-loop.txt`.
