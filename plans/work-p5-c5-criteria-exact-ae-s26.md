# P5-C5-CRITERIA-EXACT-AE-S26 — Criterion 5 exact text from `phase5-exit-criteria.md:9` (line number + byte length)

**Task:** Quote criterion 5's exact text from `phase5-exit-criteria.md` (line 9), with its line number and
byte length.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 5 is on **line 9** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 5 is a single line:
`5. **Determinism passes.**` It is a **pure-ASCII** line (no non-ASCII characters). Byte length:
**181 bytes** content (182 bytes including the trailing newline). There is no trailing whitespace. The exact
text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 5 line | **9** |

## Criterion 5 (verbatim, line 9)

```
5. **Determinism passes.** Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes and seed/order goldens. **Local-only.**
```

Byte length for line 9:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 181 |
| Bytes, UTF-8 (excluding newline) | **181** |
| Bytes (including trailing `\n`) | 182 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 5

- **Claim:** `Determinism passes`.
- **Proof:** `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including
  fresh-process hashes and seed/order goldens — the determinism suite runs green under the parity-enforcing
  environment variable, covering both fresh-process hashes and seed-order golden values.
- **Scope note:** `Local-only.`

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 5 of `phase5-exit-criteria.md` is the single line **9**, quoted verbatim above. Its **byte length
is 181 bytes** (182 bytes including the trailing newline); it is pure ASCII (181 characters, no non-ASCII
characters, no trailing whitespace). It asserts that determinism passes — running
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` exits 0, including fresh-process hashes
and seed/order goldens — and is marked `Local-only.`
