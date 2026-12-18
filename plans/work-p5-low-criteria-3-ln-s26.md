# P5-LOW-CRITERIA-3-LN-S26 — criterion 3 exact text, `phase5-exit-criteria.md`

**Task:** Print criterion 3's exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified 2026-12-18, branch `phase5-parity`, HEAD `e1b9066`)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l`: 29 newlines; split-line count 30, with a trailing newline at end of file)
- Lines: 29 content lines
- SHA-256 (whole file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Tracked / clean: `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- Working tree baseline: only pre-existing shared-worktree edits ` M memdio-issues.md` and ` M status.md` (both untouched by this task)

## Criterion 3 — exact text, line 7

Criterion 3 is on **line 7** of `plans/phase5-exit-criteria.md` (line 1 is the `# Phase 5 Rust/Python parity exit criteria` title; lines 2, 4 are blank; line 3 is the intro paragraph; lines 5–6 are criteria 1–2; line 7 is criterion 3; line 8 is criterion 4; lines 15–17 are criteria 11–13).

Exact line 7 content (171 bytes of content, +1 trailing newline = 172 bytes incl. newline; 0 non-ASCII; no trailing whitespace — the line ends with `.**` followed by `\n`):

```
3. **Python/native byte parity and authority/ECC guards pass.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. **Local-only.**
```

Byte-verification summary:

- Length: 171 bytes of content (172 incl. newline)
- Non-ASCII bytes: 0 (pure ASCII; 171 characters)
- Trailing whitespace: none (line ends with `.**` followed by `\n`)
- Criterion 1 is on line 5 (120 bytes excl. LF).
- Criterion 2 is on line 6 (122 bytes excl. LF).
- Criterion 4 is on line 8 (criterion 4: `4. **Codec matrix, including exact signal normalization and MC3M framing, passes.** ...`).

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause (`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`) was **not** executed — that would be running a verification command, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
