# P5-LOW-CRITERIA-9-CG-S26 — criterion 9 exact text, phase5-exit-criteria.md

Task: Print criterion 9 exact text from `plans/phase5-exit-criteria.md` with line number; write this report. Read-only task — no source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified at 2026-12-17T19:33:14Z, branch phase5-parity, HEAD e1b9066)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l` = 29)
- Lines: 29 (`splitlines()` = 29; newline-terminated)
- SHA-256: `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- MD5: `50bd72dd2587f9d44bd993b86aa124d0`
- mtime: 2026-12-16T12:49:57Z; git: tracked, clean (`git status --porcelain` empty); last commit `c1ec536`; blob `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c`; mode `0644`
- Byte format: LF-only (0 CR), 0 tabs; 25 non-ASCII bytes in the whole file, one of which is on the criterion line

## Criterion 9 — exact text, line number 13

Criterion 9 is on **line 13** of `plans/phase5-exit-criteria.md` (lines 1–4: title, blank, intro paragraph, blank; criteria 1–16 on lines 5–20, so criterion N is at line N+4 — criterion 8 at 12, criterion 9 at 13, criterion 10 at 14). It is a single long line.

Exact line 13 content (582 bytes of content, +1 trailing newline = 583 bytes incl. newline; 1 non-ASCII byte — an em dash U+2014 in the scope note; no leading or trailing whitespace):

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

Byte verification of the extracted line:

- Length: 582 bytes of content (583 incl. the terminating newline)
- Non-ASCII bytes: 1 (the em dash U+2014 in `is **out of scope** — its`); the rest is ASCII, including the backslash escapes in `pytest\.approx` and the regex `1e-[0-9]`
- Leading whitespace: none (line begins with `9.`); trailing whitespace: none (ends with `filter is needed.`)
- Structure: `9. **` opener, `**` around the criterion title, a backtick-quoted `! grep -rnE '…'` Proof command, `**Local-only.**`, and a trailing `Scope note (…)` sentence

## Command: not run

This is a read-only text-print task. The criterion's Proof command (the `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` zero-tolerance check) was **not** executed — running it (or any test) is not authorized here. The scope note is quoted as text only.

## Consistency with existing reports

- The line number (13), criterion title (Parity acceptance has no numeric tolerance), Proof command and `Local-only.` marker, plus the scope note, match the earlier criterion-9 reports `work-p5-low-criteria-9-ad/bc/bd/be/cd-s26.md` (e.g. `-ad:16,19`, `-bc/bd/be:18,23`, `-cd:13,41-46`).
- The live file identity (6,116 B / 29 lines / SHA `3f72eb3b…08df` / blob `b7e79fdb` / commit `c1ec536`) matches the other criteria reports in this series (e.g. `work-p5-low-criteria-1-ac-s26.md:8-12`, `work-p5-low-criteria-7-ce-s26.md`).
- No criterion-status claim is made; the line is quoted only.

Only `plans/work-p5-low-criteria-9-cg-s26.md` was written. No source, plan, review, decision or evidence file was edited; no Git-mutating command was run. At verify time the tracked changes were ` M memdio-issues.md` and ` M status.md`, neither made by this task.
