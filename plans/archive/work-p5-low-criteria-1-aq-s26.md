# P5-LOW-CRITERIA-1-AQ-S26 — criterion 1 exact text, phase5-exit-criteria.md

Task: Print criterion 1 exact text from `plans/phase5-exit-criteria.md` with line number; write this report. Read-only task — no source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified at 2026-12-17, branch phase5-parity, HEAD e1b9066)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (wc -l: 29)
- Lines: 29 content lines
- sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- mtime: 2026-12-16 12:49:57.732389290 +0000
- git: tracked, clean (`git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty); last commit `c1ec536 docs(phase5): exit criteria, plans, reviews, reports and session status`
- File position (lines 1–4: title/blank/intro/blank): criteria 1–11 lines 5–15, criterion 1 on line 5; line 4 = blank, line 6 = criterion 2.

## Criterion 1 — exact text, line number 5

Criterion 1 is on **line 5** of `plans/phase5-exit-criteria.md`.

Exact line 5 content (120 bytes of content, +1 trailing newline = 121 bytes incl. newline; pure ASCII; no trailing whitespace):

```
1. **Golden vectors are stable.** Proof: `python memdio-rs/tests/gen_parity_goldens.py --check` exits 0. **Local-only.**
```

Byte-verification summary (`od -c` of `sed -n '5p'` + python check):

- Length: 120 bytes of content (121 incl. newline)
- Non-ASCII bytes: 0 (pure ASCII)
- Trailing whitespace: none
- Line 6 = criterion 2 (`2. **Rust byte parity passes...**`); line 4 = blank.

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause is an executable command, but the task is read-only (no source edits, no git mutations, no benchmarks, no execution) and this report is for exact-text verification only. No command was executed.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
