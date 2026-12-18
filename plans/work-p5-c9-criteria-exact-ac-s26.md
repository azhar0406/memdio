# P5-C9-CRITERIA-EXACT-AC-S26 — Criterion 9 exact text from `phase5-exit-criteria.md` (line number + byte length)

**Task:** Quote criterion 9's exact text from `phase5-exit-criteria.md`, with its line number and byte
length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 9 is on **line 13** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 9 is a single (long) line:
`9. **Parity acceptance has no numeric tolerance.**` It carries **one em dash** (U+2014, `—`) in its
scope-note clause. Byte length: **582 bytes** content (583 bytes including the trailing newline). There is
no trailing whitespace. The exact text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 9 line | **13** |

## Criterion 9 (verbatim, line 13)

```
9. **Parity acceptance has no numeric tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.** Scope note (supervisor decision, 2026-12-13, in `decisions.md`): the grep runs on exactly this file set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no allowlist filter is needed.
```

Byte length for line 13:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 580 |
| Bytes, UTF-8 (excluding newline) | **582** |
| Bytes (including trailing `\n`) | 583 |
| Em dashes (U+2014, `—`) | 1 |
| Non-ASCII characters | 1 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 9

- **Claim:** `Parity acceptance has no numeric tolerance`.
- **Proof:** `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`
  exits 0 — the negated grep finds no numeric-tolerance patterns (`pytest.approx`, `max_diff <`, or
  scientific-notation literals like `1e-NN`) in the listed parity test files; exit 0 under negation means
  the patterns are absent.
- **Scope note (supervisor decision, 2026-12-13, in `decisions.md`):** the grep runs on exactly this file
  set; `tests/test_rust_dsp_cross_language.py` is **out of scope** — its `abs(denom) > 1e-10` line is a
  divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate, so no
  allowlist filter is needed.
- **Scope note:** `Local-only.`

> This is the same criterion-9 grep command referenced in task
> P5-C11-COMMAND-EXIT-VERIFY-Y-S26 (the numeric-tolerance grep on the parity file set).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 9 of `phase5-exit-criteria.md` is the single line **13**, quoted verbatim above. Its **byte
length is 582 bytes** (583 bytes including the trailing newline; 580 characters) and it contains one em
dash (U+2014) in its scope-note clause. It asserts that parity acceptance has no numeric tolerance — the
negated grep for `pytest.approx`, `max_diff <`, and `1e-[0-9]` patterns across the parity test files exits
0 (patterns absent) — with a scope note that `tests/test_rust_dsp_cross_language.py` is excluded (its
`abs(denom) > 1e-10` line is a divide-by-zero guard, not an acceptance predicate), and it is marked
`Local-only.`
