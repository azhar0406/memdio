# P5-C11-CRITERIA-EXACT-AC-S26 — Criterion 11 exact text from `phase5-exit-criteria.md` (line number + byte length)

**Task:** Quote criterion 11's exact text from `phase5-exit-criteria.md`, with its line number and byte
length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 11 is on **line 15** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 11 is a single line:
`11. **No conditional ECC wire-format path remains.**` It is a **pure-ASCII** line (no non-ASCII
characters). Byte length: **165 bytes** content (166 bytes including the trailing newline). There is no
trailing whitespace. The exact text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 11 line | **15** |

## Criterion 11 (verbatim, line 15)

```
11. **No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**
```

Byte length for line 15:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 165 |
| Bytes, UTF-8 (excluding newline) | **165** |
| Bytes (including trailing `\n`) | 166 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends with **Local-only.**, i.e. `.` then `*`, then newline) |

## Structure of criterion 11

- **Claim:** `No conditional ECC wire-format path remains`.
- **Proof:** `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 — the negated grep finds no
  `except ImportError` in `memdio/core/encoder.py`, confirming there is no conditional import guard (the
  negative grep returns non-zero only when matches exist, so exit 0 under negation means the pattern is
  absent); parity tests above pass.
- **Scope note:** `Local-only.`

> The grep command here was independently verified read-only in task
> P5-C11-COMMAND-EXIT-VERIFY-Y-S26, where the same `grep -n 'except ImportError' memdio/core/encoder.py`
> returned no matches.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 11 of `phase5-exit-criteria.md` is the single line **15**, quoted verbatim above. Its **byte
length is 165 bytes** (166 bytes including the trailing newline); it is pure ASCII (165 characters, no
non-ASCII characters, no trailing whitespace). It asserts that no conditional ECC wire-format path remains
— the negated grep `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 (pattern absent), with
the parity tests above passing — and is marked `Local-only.`
