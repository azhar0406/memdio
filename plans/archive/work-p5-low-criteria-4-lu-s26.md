# P5-LOW-CRITERIA-4-LU-S26 — criterion 4 exact text, `phase5-exit-criteria.md`

**Task:** Print criterion 4's exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified 2026-12-18, branch `phase5-parity`, HEAD `e1b9066`)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l`: 29 newlines; split-line count 30, with a trailing newline at end of file)
- Lines: 29 content lines
- SHA-256 (whole file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Tracked / clean: `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- Working tree baseline: only pre-existing shared-worktree edits ` M memdio-issues.md` and ` M status.md` (both untouched by this task)

## Criterion 4 — exact text, line 8

Criterion 4 is on **line 8** of `plans/phase5-exit-criteria.md` (line 1 is the `# Phase 5 Rust/Python parity exit criteria` title; line 2 is blank; line 3 is the intro paragraph; line 4 is blank; lines 5–9 are criteria 1–5; line 8 is criterion 4; line 9 is criterion 5).

Exact line 8 content (185 bytes of content, +1 trailing newline = 186 bytes incl. newline; 0 non-ASCII; no trailing whitespace — the line ends with `.**` followed by `\n`):

```
4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**
```

Byte-verification summary:

- Length: 185 bytes of content (186 incl. newline)
- Non-ASCII bytes: 0 (pure ASCII; 185 characters)
- Trailing whitespace: none (line ends with `.**` followed by `\n`)
- Quoted text above is byte-identical to the live line 8 (`quoted == live line 8: True`)
- Line 7 (criterion 3) is 171 bytes incl. LF; line 9 (criterion 5) is in progress-only scope (no need to report)

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause — a codec-matrix parity check via `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` — was **not** executed. That would be running a verification step, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
