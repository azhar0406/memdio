# P5-LOW-CRITERIA-12-PB-S26 — criterion 12 exact text, `phase5-exit-criteria.md`

**Task:** Print criterion 12's exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified 2026-12-18, branch `phase5-parity`, HEAD `e1b9066`)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l`: 29 newlines; 29 content lines, LF-terminated)
- SHA-256 (whole file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Tracked / clean: `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- Working tree baseline: only pre-existing shared-worktree edits ` M memdio-issues.md` and ` M status.md` (both untouched by this task)

## Criterion 12 — exact text, line 16

Criterion 12 is on **line 16** of `plans/phase5-exit-criteria.md` (line 1 is the `# Phase 5 Rust/Python parity exit criteria` title; line 2 is blank; line 3 is the intro paragraph; line 4 is blank; lines 5–20 are criteria 1–16; line 16 is criterion 12).

Exact line 16 content (213 bytes of content, +1 trailing newline = 214 bytes incl. newline; 0 non-ASCII; no trailing whitespace — the line ends with `.**` followed by `\n`):

```
12. **Rust verification loop passes.** Proof: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**
```

Byte-verification summary:

- Length: 213 bytes of content (214 incl. newline)
- Non-ASCII bytes: 0 (pure ASCII; 213 characters)
- Trailing whitespace: none (line ends with `.**` followed by `\n`)
- Quoted text above is byte-identical to the live line 16 (`quoted == live line 16: True`)
- Line 16 SHA-256 (content bytes): `ae1f22228fc68e719fcc26a081b8a88afcf07c21b32a8bb8b235dfdbc0867432`

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause — a Rust verification loop via `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` — was **not** executed. That would be running a verification step, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
