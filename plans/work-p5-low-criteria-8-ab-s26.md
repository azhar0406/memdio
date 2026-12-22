# P5-LOW-CRITERIA-8-AB-S26 — criterion 8 exact text, phase5-exit-criteria.md

Task: Print criterion 8 exact text from `plans/phase5-exit-criteria.md` with line number; write this report. Read-only task — no source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified at 2026-12-17, branch phase5-parity, HEAD e1b9066)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (wc: 29 lines)
- Lines: 29 (content lines; 1 trailing empty split-line)
- sha256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- mtime: 2026-12-16 12:49:57.732389290 +0000
- git: tracked, clean (`git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty); last commit `c1ec536 docs(phase5): exit criteria, plans, reviews, reports and session status`
- Total file newlines: 29; split line count: 30 (last split-line is empty)

## Criterion 8 — exact text, line number 12

Criterion 8 is on **line 12** of `plans/phase5-exit-criteria.md` (the `8. **...**` line; lines 1–3 are the `# Phase 5...` title and intro, criteria 1–2 are lines 5–6).

Exact line 12 content (292 bytes, 0 non-ASCII characters, no trailing whitespace, no trailing newline in the split-line; line is terminated by `\n` in the file; 293 bytes incl. newline):

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

Byte-verification summary (od -c of lines 12, `sed -n '12p'`):

- Length: 292 bytes (content, excluding the `\n`)
- Non-ASCII bytes: 0 (pure ASCII)
- Trailing whitespace: none (ends with `.**` + `**`, i.e. `**Local-only.**` followed by `\n`)
- The line is the 12th line of the file; criteria 1–2 are on lines 5–6 and line 1 is `# Phase 5 Rust/Python parity exit criteria`.
- Anchor in file: line 12, not line 8. Criterion 7 is line 11; criterion 9 is line 13.

## Cross-check vs. prior memdio record (informational, not a substitute for the live check)

A prior P5-C8-CRITERIA-EXACT-AB-S26 memdio record (id `ed27bf18-1ad8-416c-a759-8a5ad98b21e9`) also quotes criterion 8 from line 12 with the same byte length and pure-ASCII status. The live check above was independently re-performed and re-verified; the two agree. This is an identity/existence fact, not criterion certification.

## Command: not run

The task is a read-only text-print task. The command in the criterion's Proof clause (`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv) was **not** executed — that would be benchmarking/testing, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
