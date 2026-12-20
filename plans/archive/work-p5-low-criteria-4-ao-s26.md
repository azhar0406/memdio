# P5-LOW-CRITERIA-4-AO-S26 — criterion 4 exact text, phase5-exit-criteria.md

Task: Print criterion 4 exact text from `plans/phase5-exit-criteria.md` with line number; write this report. Read-only task — no source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified at 2026-12-17, branch phase5-parity, HEAD e1b9066)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (wc -l: 29)
- Lines: 29 content lines
- sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- mtime: 2026-12-16 12:49:57.732389290 +0000
- git: tracked, clean (`git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty); last commit `c1ec536 docs(phase5): exit criteria, plans, reviews, reports and session status`
- File position (lines 1–4: title/blank/intro/blank): criteria 1–11 lines 5–15, criterion 4 on line 8; line 7 = criterion 3, line 9 = criterion 5.

## Criterion 4 — exact text, line number 8

Criterion 4 is on **line 8** of `plans/phase5-exit-criteria.md`.

Exact line 8 content (185 bytes of content, +1 trailing newline = 186 bytes incl. newline; pure ASCII; no trailing whitespace):

```
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

Byte-verification summary (`od -c` of `sed -n '8p'` + python check):

- Length: 185 bytes of content (186 incl. newline)
- Non-ASCII bytes: 0 (pure ASCII)
- Trailing whitespace: none
- Line 7 = criterion 3 (`3. **Python/native byte parity...**`), line 9 = criterion 5 (`5. **Determinism passes...**`).

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause is an executable pytest command, but the task is read-only (no source edits, no git mutations, no benchmarks, no execution) and this report is for exact-text verification only. No command was executed.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
