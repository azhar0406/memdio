# P5-C6-CRITERIA-EXACT-AA-S26 — Criterion 6 exact text from `phase5-exit-criteria.md` (with line number)

**Task:** Quote criterion 6's exact text from `phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 6 is on **line 10** of `plans/phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 6 is a single line:
`6. **Loader contract passes.**` It is a plain-ASCII line (**no** em dashes), **135 characters** long
(136 bytes including the trailing newline), with **no trailing whitespace**. The exact text is quoted
verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `plans/phase5-exit-criteria.md` |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 6 line | **10** |

## Criterion 6 (verbatim, line 10)

```
6. **Loader contract passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0. **Local-only.**
```

Byte/character counts for line 10:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 135 |
| Bytes (including trailing `\n`) | 136 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 6

- **Claim:** `Loader contract passes`.
- **Proof:** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0 — i.e., the
  loader-pipeline parity test suite runs green under the parity-enforcing environment variable.
- **Scope note:** `Local-only.`

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 6 of `phase5-exit-criteria.md` is the single line **10**, quoted verbatim above (135 chars / 136
bytes, plain ASCII, no trailing whitespace). It asserts that the loader contract passes — running
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0 — and is marked
`Local-only.`
