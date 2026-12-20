# P5-LOW-CRITERIA-7-PL-S26 — criterion 7 exact text, `phase5-exit-criteria.md`

**Task:** Print criterion 7's exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified 2026-12-18, branch `phase5-parity`, HEAD `e1b9066`)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l`: 29 newlines; `splitlines()`: 29 logical lines; ends LF-terminated)
- Lines: 29 content lines (line 1 title, line 2 blank, line 3 intro, line 4 blank, lines 5–20 = criteria 1–16, lines 21–29 = deferred-section boilerplate)
- SHA-256 (whole file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Tracked / clean: `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- Working tree baseline: only pre-existing shared-worktree edits ` M memdio-issues.md` and ` M status.md` (both untouched by this task)
- File mtime: 2026-12-16 12:49:57.732389290 +0000

## Criterion 7 — exact text, line 11

Criterion 7 is on **line 11** of `plans/phase5-exit-criteria.md` (line 1 is the `# Phase 5 Rust/Python parity exit criteria` title; line 2 is blank; line 3 is the intro paragraph; line 4 is blank; lines 5–10 are criteria 1–6; line 11 is criterion 7; lines 12–20 are criteria 8–16).

Exact line 11 content (197 bytes of content, +1 trailing newline = 198 bytes incl. newline; pure ASCII; no non-ASCII bytes; no trailing whitespace — the line ends with `**` followed by `\n`):

```
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

Byte-verification summary:

- Line number: **11** (line 1 = title; lines 5–10 = criteria 1–6; line 11 = criterion 7; lines 12–20 = criteria 8–16)
- Length: 197 bytes of content (198 incl. newline)
- Non-ASCII bytes: none (pure ASCII, 197 bytes)
- Trailing whitespace: none (line ends with `**` followed by `\n`)
- SHA-256 of the content bytes: `dca7a0f62bce364b6accd78e17bf3986694b7c1c2767681da0fedf1611e6d79d`
- Quoted text above is byte-identical to the live line 11 (`quoted == live line 11: True`) — verified by direct byte comparison of the line with the embedded fenced block
- Full line is not truncated: it ends `... **Local-only.**` and is terminated by `\n`

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause — an environment-gated parity run — was **not** executed. That would be running a verification step, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
