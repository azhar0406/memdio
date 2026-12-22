# P5-LOW-CRITERIA-7-CE-S26 — criterion 7 exact text, phase5-exit-criteria.md

Task: Print criterion 7 exact text from `plans/phase5-exit-criteria.md` with line number; write this report. Read-only task — no source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified at 2026-12-17T19:23:28Z, branch phase5-parity, HEAD e1b9066)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l` = 29)
- Lines: 29 (`splitlines()` = 29; newline-terminated, no trailing blank line beyond the final LF)
- SHA-256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- MD5: `50bd72dd2587f9d44bd993b86aa124d0`
- mtime: 2026-12-16T12:49:57Z; git: tracked, clean (`git status --porcelain` empty); last commit `c1ec536`; blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`; mode `0644`
- Byte format: LF-only (0 CR), 0 tabs; 25 non-ASCII bytes in the whole file (U+2014 em dashes / typographic quotes in the deferred-items section), none on the criterion line

## Criterion 7 — exact text, line number 11

Criterion 7 is on **line 11** of `plans/phase5-exit-criteria.md` (lines 1–4: title, blank, intro paragraph, blank; lines 5–20: criteria 1–16 in order, so criterion N is at line N+4).

Exact line 11 content (197 bytes of content, +1 trailing newline = 198 bytes incl. newline; 0 non-ASCII; no leading or trailing whitespace):

```
7. **Opt-out/fallback leg preserves parity.** Proof: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` exits 0. **Local-only.**
```

Byte verification of the extracted line:

- Length: 197 bytes of content (198 incl. the terminating newline)
- Non-ASCII bytes: 0 (pure ASCII)
- Leading whitespace: none (line begins with `7.`); trailing whitespace: none (ends with `.**`)
- Marker structure: `7. **` opener, `**` around the criterion title and around `Local-only.`, and a backtick-quoted Proof command

## Command: not run

This is a read-only text-print task. The criterion's Proof command (`MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`) was **not** executed — running it would be a test/benchmark, which this task does not authorize.

## Consistency with existing reports

- The line number (11), criterion title (Opt-out/fallback leg preserves parity), Proof command and `Local-only.` marker match the earlier criterion-7 reports `work-p5-low-criteria-7-ab/ac/ae/av/bd/bg-s26.md` (notably `-bg:10,52`).
- The live file identity (6,116 B / 29 lines / SHA `3f72eb3b…08df` / blob `b7e79fdb` / commit `c1ec536`) matches the other criteria reports in this series (e.g. `work-p5-low-criteria-1-ac-s26.md:8-12`).
- No criterion-status claim is made; the line is quoted only.

Only `plans/work-p5-low-criteria-7-ce-s26.md` was written. No source, plan, review, decision or evidence file was edited; no Git-mutating command was run. At verify time the tracked changes were ` M memdio-issues.md` and ` M status.md`, neither made by this task.
