# P5-C12-EVIDENCE-COMMAND-Y-S26 — First 12 lines of `c12-rust-verification-loop.txt`, verbatim

**Task:** Quote the first 12 lines of `phase5-results/c12-rust-verification-loop.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`, `sed`, and `cat` (with `cat -A` for whitespace).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The first 12 lines were quoted verbatim below. All 12 are comment lines (each begins with `#`). Line 1
carries an em dash (`—`, a multi-byte UTF-8 sequence, confirmed via `cat -A` as `M-bM-^@M-^T`). Line 5 is
a bare comment marker (`#`). Indentation within the "TOOLCHAIN CONTRACT" block is 2 or 4 spaces, exactly as
recorded.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## First 12 lines (verbatim)

```
1:# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
2:# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
3:#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
4:# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
5:#
6:# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)
7:#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),
8:#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].
9:#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).
10:#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".
11:#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".
12:#   No other workflow content touched (red-leg / junit / logging edits preserved).
```

## Notes

- Line 5 (`#`) is a blank-ish comment separator — a single hash with no trailing text.
- Line 3 is indented 8 spaces; lines 7–12 are indented 4 spaces; line 8 is indented 5 spaces (the `profile`
  line sits under the `channel` bullet).
- Line 1's `—` is an em dash (U+2014); line 10's `->` uses a plain ASCII hyphen-greater-than.

## Read-only confirmation

`git status --porcelain` shows only pre-existing baseline changes (` M memdio-issues.md` and ` M status.md`,
shared-worktree changes present before this task and untouched by it). No file under `phase5-results` was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only
new artifact is this report.

## Conclusion

The first 12 lines of `c12-rust-verification-loop.txt` (6,875 B / 107 L, sha256 `743c2444…`, tracked/clean,
blob `4bc8a784…`) are quoted verbatim above: a criterion-12 header (line 1, with an em dash), repo/HEAD/dirty
worktree annotation (lines 2–4), a comment separator (line 5), and the start of the "TOOLCHAIN CONTRACT"
block (lines 6–12) documenting the `1.85.0` exact toolchain pin, the `1.85` MSRV contract, the two workflow
toolchain bumps (`1.79.0` → `1.85.0`), and the preservation of unrelated red-leg/junit/logging edits.
