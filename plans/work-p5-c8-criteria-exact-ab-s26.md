# P5-C8-CRITERIA-EXACT-AB-S26 — Criterion 8 exact text from `phase5-exit-criteria.md` (with line number)

**Task:** Quote criterion 8's exact text from `phase5-exit-criteria.md`, with its line number.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `grep`, `sed`, `awk`, `cat`, `wc`, `python3` (UTF-8 byte/char/codepoint
analysis), and `git rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Criterion 8 is on **line 12** of `phase5-exit-criteria.md`. The file is **29 lines / 6,116 bytes**,
tracked and clean (HEAD blob `b7e79fdb…`, SHA-256 `3f72eb3b…08df`). Criterion 8 is a single line:
`8. **Native-required gate fails when native extension is absent.**` It is a **pure-ASCII** line
(no non-ASCII characters whatsoever): **292 characters / 292 bytes** content (293 bytes including the
trailing newline), with **no trailing whitespace**. The exact text is quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-exit-criteria.md` (`plans/phase5-exit-criteria.md`) |
| Size (bytes) | 6,116 |
| Lines | 29 |
| SHA-256 | `3f72eb3b780c0008e510277b31c7c40fa44888453e114c910450dee5786608df` |
| Git blob | `b7e79fdb6f98586554a9edadd7aead5adb6c0b0c` |
| Tracked / clean | yes / 0 changes |
| Criterion 8 line | **12** |

## Criterion 8 (verbatim, line 12)

```
8. **Native-required gate fails when native extension is absent.** Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**
```

Byte/character counts for line 12:

| Measure | Value |
|---|---|
| Characters (excluding newline) | 292 |
| Bytes, UTF-8 (excluding newline) | 292 |
| Bytes (including trailing `\n`) | 293 |
| Non-ASCII characters | 0 |
| Em dashes (U+2014, `—`) | 0 |
| Trailing whitespace | none (line ends directly with `.` then newline) |

## Structure of criterion 8

- **Claim:** `Native-required gate fails when native extension is absent`.
- **Proof:** run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch
  venv without the built wheel; require nonzero exit and retain the result alongside the successful native
  run — i.e., the native-dependency test must fail (nonzero exit) when the built extension/wheel is
  missing, proving the gate is enforced.
- **Scope note:** `Local-only.`

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Criterion 8 of `phase5-exit-criteria.md` is the single line **12**, quoted verbatim above (292 chars / 292
bytes, pure ASCII with no non-ASCII characters and no trailing whitespace). It asserts that the
native-required gate fails when the native extension is absent — running
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the
built wheel must produce a nonzero exit, with that result retained alongside the successful native run —
and is marked `Local-only.`
