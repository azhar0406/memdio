# P5-LOW-CRITERIA-9-PI-S26 — criterion 9 exact text, `phase5-exit-criteria.md`

**Task:** Print criterion 9's exact text from `plans/phase5-exit-criteria.md` with its line number.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file was written.

## Live identity (byte-verified 2026-12-18, branch `phase5-parity`, HEAD `e1b9066`)

- File: `plans/phase5-exit-criteria.md`
- Bytes: 6,116 (`wc -l`: 29 newlines; `splitlines()`: 29 logical lines; ends LF-terminated)
- Lines: 29 content lines (line 1 title, line 2 blank, line 3 intro, line 4 blank, lines 5–20 = criteria 1–16, lines 21–29 = deferred-section boilerplate)
- SHA-256 (whole file): `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df`
- Tracked / clean: `git status --porcelain --untracked-files=no -- plans/phase5-exit-criteria.md` → empty
- HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- Working tree baseline: only pre-existing shared-worktree edits ` M memdio-issues.md` and ` M status.md` (both untouched by this task)

## Criterion 9 — exact text, line 13

Criterion 9 is on **line 13** of `plans/phase5-exit-criteria.md` (line 1 is the `# Phase 5 Rust/Python parity exit criteria` title; line 2 is blank; line 3 is the intro paragraph; line 4 is blank; lines 5–12 are criteria 1–8; line 13 is criterion 9; lines 14–20 are criteria 10–16).

Exact line 13 content (582 bytes of content, +1 trailing newline = 583 bytes incl. newline; 1 non-ASCII byte sequence — a single em dash U+2014, bytes `E2 80 94` at content offsets 420–422; no trailing whitespace — the line ends with `.` followed by `\n`):

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

Byte-verification summary:

- Line number: **13** (line 1 = title; lines 5–12 = criteria 1–8; line 13 = criterion 9; lines 14–20 = criteria 10–16)
- Length: 582 bytes of content (583 incl. newline)
- Non-ASCII bytes: 3 bytes — one em dash U+2014 (`E2 80 94`, UTF-8 sequence E2 80 94), at content offsets 420–422 (one non-ASCII character, 3 UTF-8 bytes)
- Trailing whitespace: none (line ends with `.` followed by `\n`)
- Quoted text above is byte-identical to the live line 13 (`quoted == live line 13: True`) — verified by direct byte comparison of the line with the embedded fenced block
- Full line is not truncated: it ends `... no allowlist filter is needed.` and is terminated by `\n`

## Command: not run

The task is a read-only text-print task. The criterion's Proof clause — a grep over the parity file set asserting no numeric tolerance appears — was **not** executed. That would be running a verification step, which this read-only task does not authorize.

## Status

- Existence/metadata checks are NOT criterion certification.
- Report written; only this file was written.
