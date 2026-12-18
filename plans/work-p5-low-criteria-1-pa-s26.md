# P5-LOW-CRITERIA-1-PA-S26 — criterion 1 exact text, `phase5-exit-criteria.md`

**Task:** Print criterion 1's exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified 2026-12-18, branch `phase5-parity`, HEAD `e1b9066`)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l`: 29 newlines; 29 content lines, LF-terminated)
- SHA-256 (whole file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Tracked / clean: `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- Working tree baseline: only pre-existing shared-worktree edits ` M memdio-issues.md` and ` M status.md` (both untouched by this task)

## Criterion 1 — exact text, line 5

Criterion 1 is on **line 5** of `plans/phase5-exit-criteria.md` (line 1 is the `# Phase 5 Rust/Python parity exit criteria` title; line 2 is blank; line 3 is the intro paragraph; line 4 is blank; lines 5–20 are criteria 1–16; line 5 is criterion 1).

Exact line 5 content (120 bytes of content, +1 trailing newline = 121 bytes incl. newline; 0 non-ASCII; no trailing whitespace — the line ends with `.**` followed by `\n`):

```
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

Byte-verification summary:

- Length: 120 bytes of content (121 incl. newline)
- Non-ASCII bytes: 0 (pure ASCII; 120 characters)
- Trailing whitespace: none (line ends with `.**` followed by `\n`)
- Quoted text above is byte-identical to the live line 5 (`quoted == live line 5: True`)
- Line 5 SHA-256 (content bytes): `2f2550e17eef78270284a39df4205ec61a857976ca1f3d1c69019dd31fd357c4`

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause — a golden-vector stability check via `python memdio-rs/tests/gen_parity_goldens.py --check` — was **not** executed. That would be running a verification step, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
