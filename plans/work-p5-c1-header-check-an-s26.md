# P5-C1-HEADER-CHECK-AN-S26 — First 5 lines (verbatim), size, and SHA-256 of `phase5-results/c1-goldens-check.txt`

**Task:** Record the first 5 lines of `phase5-results/c1-goldens-check.txt` verbatim, plus the file's size
and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `head`, `cat` (with `cat -A` for whitespace), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…`, tracked and clean (HEAD blob `4dea9ae1…`). The
first 5 lines are quoted verbatim below. Two of them contain non-ASCII dashes: line 2 has an em dash (—,
U+2014) and line 5 has an en dash (–, U+2013).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size (bytes) | 3,003 |
| Lines (`wc -l`) | 51 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` |
| Tracked / clean | yes / 0 changes |

## First 5 lines (verbatim)

```
================================================================================
CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
Evidence file : phase5-results/c1-goldens-check.txt
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
```

Notes:

- Line 1 is an 80-character `=` divider.
- Line 2 contains an em dash (—, U+2014) between `CRITERION 1` and `GOLDEN VECTORS STABLE`.
- Line 5 contains an en dash (–, U+2013) between the start and end UTC timestamps.

## Size and hash

| Measure | Value |
|---|---|
| Bytes (`wc -c`) | 3,003 |
| Lines (`wc -l`) | 51 |
| SHA-256 (`sha256sum`) | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…`, tracked and clean
(blob `4dea9ae1…`). Its first 5 lines are quoted verbatim above: an `=` divider, a criterion-1 header with
an em dash ("CRITERION 1 — GOLDEN VECTORS STABLE (no drift)"), the evidence-file path, the host-OS line,
and a UTC-timestamp line with an en dash spanning start (03:23:47Z) and end (03:23:59Z).
