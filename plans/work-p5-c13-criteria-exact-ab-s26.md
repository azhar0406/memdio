# P5-C13-CRITERIA-EXACT-AB-S26 — Criterion 13 exact text from `phase5-exit-criteria.md` (with line number)

**Task:** Quote criterion 13's exact text from `plans/phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 13 is on **line 17** of `plans/phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 13 is a single line:
`13. **CI parity matrix is green for every claimed target.**` Its non-ASCII characters are **not** em
dashes (U+2014) — this line instead uses **two multiplication signs** (×, U+00D7) and **one en dash** (–,
U+2013) to express the "Ubuntu and macOS × Python 3.11–3.14 × USE_RUST=0,1" matrix. Excluding the trailing
newline the line is **336 characters / 340 UTF-8 bytes**; with the trailing newline it is **341 bytes**.
There is no trailing whitespace. The exact text is quoted verbatim below.

> Note on the non-ASCII set: criterion 13 uses × (U+00D7, 2 bytes each) and – (U+2013, 3 bytes), which
> differs from criterion 14 (line 18) where the separators were em dashes — (U+2014, 3 bytes). Here the
> 4-byte excess over the character count (340 − 336) is exactly two × (−2 bytes... +1 each) and one –
> (+2 bytes): 2×(+1) + 1×(+2) = +4.

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 13 line | **17** |

## Criterion 13 (verbatim, line 17)

```
13. **CI parity matrix is green for every claimed target.** Proof: `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with all matrix jobs successful; no target silently dropped. **CI runners; no benchmark host.**
```

The `×` characters are multiplication signs (U+00D7) and the dash between `3.11` and `3.14` is an en dash
(U+2013).

Byte/character counts for line 17:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 336 |
| Bytes, UTF-8 (excluding newline) | 340 |
| Bytes (including trailing `\n`) | 341 |
| Multiplication signs (U+00D7, ×) | 2 |
| En dashes (U+2013, –) | 1 |
| Em dashes (U+2014, —) | 0 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 13

- **Claim:** `CI parity matrix is green for every claimed target`.
- **Proof:** `.github/workflows/parity.yml` has Ubuntu and macOS × Python 3.11–3.14 ×
  `MEMDIO_USE_RUST=0,1`, and `gh run list --workflow=parity.yml --limit 1` identifies a successful run with
  all matrix jobs successful; no target silently dropped.
- **Scope note:** `CI runners; no benchmark host.`

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 13 of `phase5-exit-criteria.md` is the single line **17**, quoted verbatim above (336 chars / 340
UTF-8 bytes content, 341 bytes with newline; two × U+00D7 and one – U+2013, no em dash, no trailing
whitespace). It asserts that the CI parity matrix is green for every claimed target — `parity.yml` covers
Ubuntu and macOS × Python 3.11–3.14 × `MEMDIO_USE_RUST=0,1`, and a recent run shows all matrix jobs
successful with no target dropped — marked `CI runners; no benchmark host.`
