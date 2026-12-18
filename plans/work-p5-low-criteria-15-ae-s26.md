# P5-LOW-CRITERIA-15-AE-S26 — criterion 15 exact text, phase5-exit-criteria.md

Task: Print criterion 15 exact text from `plans/phase5-exit-criteria.md` with line number; write this report. Read-only task — no source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified at 2026-12-17, branch phase5-parity, HEAD e1b9066)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (wc -l: 29)
- Lines: 29 content lines (1 trailing empty split-line)
- sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- mtime: 2026-12-16 12:49:57.732389290 +0000
- git: tracked, clean (`git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty); last commit `c1ec536 docs(phase5): exit criteria, plans, reviews, reports and session status`
- File position (lines 1–4: title, blank, intro paragraph, blank): criteria 1–14 on lines 5–18, criterion 15 on line 19, criterion 16 on line 20.

## Criterion 15 — exact text, line number 19

Criterion 15 is on **line 19** of `plans/phase5-exit-criteria.md`.

Exact line 19 content (241 bytes of content, +1 trailing newline = 242 bytes incl. newline; 6 non-ASCII bytes; no trailing whitespace):

```
15. **Shipped parity documentation matches the test suite.** Proof: a set-equality check confirms filenames listed in `PARITY.md` equal the existing `tests/test_*parity*.py` files; confirm no “approximate parity” wording. **Local-only.**
```

Byte-verification summary (od -c of `sed -n '19p'` + python check):

- Length: 241 bytes of content (242 incl. newline)
- Non-ASCII bytes: 6 = two UTF-8 curly-quote sequences (U+201C `\xe2\x80\x9c` before `approximate`, U+201D `\xe2\x80\x9d` after `parity`); the rest of the line is pure ASCII
- Trailing whitespace: none (file ends with `.**` + `**`)
- Criterion 14 is on line 18; criterion 16 is on line 20.

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause is descriptive (a set-equality check confirming filenames) with no executable shell command to run. No command was executed.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
