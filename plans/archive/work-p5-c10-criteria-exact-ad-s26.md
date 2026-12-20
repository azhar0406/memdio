# P5-C10-CRITERIA-EXACT-AD-S26 — Criterion 10 exact text from `phase5-exit-criteria.md:14` (line number + byte length)

**Task:** Quote criterion 10's exact text from `phase5-exit-criteria.md` (line 14), with its line number
and byte length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 10 is on **line 14** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 10 is a single line:
`10. **No `_PyMC` framing authority remains.**` It is a **pure-ASCII** line (no non-ASCII characters). Byte
length: **181 bytes** content (182 bytes including the trailing newline). There is no trailing whitespace.
The exact text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 10 line | **14** |

## Criterion 10 (verbatim, line 14)

```
10. **No `_PyMC` framing authority remains.** Proof: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0. **Local-only.**
```

Byte length for line 14:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 181 |
| Bytes, UTF-8 (excluding newline) | **181** |
| Bytes (including trailing `\n`) | 182 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 10

- **Claim:** `No `_PyMC` framing authority remains`.
- **Proof:** `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md
  | grep -v 'DSP'` exits 0 — the negated grep (piped through `grep -v 'DSP'` to exclude the out-of-scope
  DSP module) finds no `_PyMC` references in the parity test files or `PARITY.md`; exit 0 under negation
  means the pattern is absent.
- **Scope note:** `Local-only.`

> This ties to criterion 9 (line 13): the same `tests/test_rust_dsp_cross_language.py` module is the
> `DSP` excluded here, whose `abs(denom) > 1e-10` line is a divide-by-zero guard inside `_PyMC` parabolic
> interpolation, not an acceptance predicate.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 10 of `phase5-exit-criteria.md` is the single line **14**, quoted verbatim above. Its **byte
length is 181 bytes** (182 bytes including the trailing newline); it is pure ASCII (181 characters, no
non-ASCII characters, no trailing whitespace). It asserts that no `_PyMC` framing authority remains — the
negated grep for `_PyMC` (excluding the DSP module) across the parity test files and `PARITY.md` exits 0
(pattern absent) — and is marked `Local-only.`
