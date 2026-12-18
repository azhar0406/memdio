# P5-C1-L1-10-CD-S26 — Lines 1–10 (verbatim) of `c1-goldens-check.txt`

**Task:** Quote lines 1–10 of `phase5-results/c1-goldens-check.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…b739`, tracked and clean (HEAD blob
`4dea9ae1…`). Lines 1–10 (10 lines) are the **header block** of the golden-vectors evidence record:
the title rule (line 1), the criterion title (line 2), the evidence-file path (line 3), the host OS
(line 4), the UTC start–end window (line 5), the repository + branch line (line 6), the full HEAD SHA
(line 7), the "Dirty state" note that opens with the tree being dirty at run time (line 8) and continues
across the indented lines 9–10 (63 entries before the run, 72 while composing). The window
**contains non-ASCII** characters: an em dash (—, U+2014) and an en dash (–, U+2013) and a middle dot
(·, U+00B7) — specifically em dashes on lines 2 and 8, an en dash on line 5, and a middle dot on line 6.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size (bytes) | 3,003 |
| Lines (`wc -l`) | 51 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c1-goldens-check.txt` | 51 |
| Bytes | `wc -c c1-goldens-check.txt` | 3,003 |
| SHA-256 | `sha256sum c1-goldens-check.txt` | `68f5344e…b739` |

## Lines 1–10 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `================================================================================` |
| 2 | `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)` |
| 3 | `Evidence file : phase5-results/c1-goldens-check.txt` |
| 4 | `Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)` |
| 6 | `Repository    : /home/node/work/memdio · branch phase5-parity` |
| 7 | `                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)` |
| 8 | `Dirty state   : WORKTREE DIRTY at run time — \`git status --porcelain\` showed` |
| 9 | `                63 entries just before the run and 72 while composing this file` |
| 10 | `                (the difference is evidence files created this session). Of` |

Raw verbatim (no prefix):

```
================================================================================
CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
Evidence file : phase5-results/c1-goldens-check.txt
Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
Repository    : /home/node/work/memdio · branch phase5-parity
                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
                63 entries just before the run and 72 while composing this file
                (the difference is evidence files created this session). Of
```

## Notes on the window

- **Line 1** — an 80-character `=` rule.
- **Line 2** — the criterion title; the dash between `CRITERION 1` and `GOLDEN VECTORS STABLE` is an
  em dash (U+2014).
- **Line 3** — the evidence-file path.
- **Line 4** — the host OS line; the colon is aligned with the other label colons.
- **Line 5** — the UTC window; the dash between `start` and `end` timestamps is an en dash (U+2013).
- **Line 6** — the repository and branch; the two separators around `branch phase5-parity` are middle
  dots (U+00B7).
- **Line 7** — the full HEAD SHA, indented 16 spaces; the trailing parenthetical `(full SHA)`.
- **Line 8** — the "Dirty state" note opens: the tree was dirty at run time, and
  `git status --porcelain` is quoted in backticks; the dash after `run time` is an em dash (U+2014).
- **Lines 9–10** — the note continues (indented 16 spaces to align under the line-8 content): 63
  entries before the run, 72 while composing, and the opening of the sentence about the difference.
- The label colons on lines 3–8 all align at the same column; lines 7, 9, and 10 are indented 16
  spaces.

## Non-ASCII inventory (window L1–10)

| Code point | Name | Lines |
|---|---|---|
| U+2014 | EM DASH `—` | 2, 8 |
| U+2013 | EN DASH `–` | 5 |
| U+00B7 | MIDDLE DOT `·` | 6 |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–10 of `c1-goldens-check.txt` (3,003 B / 51 L, tracked and clean, blob `4dea9ae1…`) are quoted
verbatim above. This 10-line window is the file's header block: the title rule, the criterion title,
the evidence-file path, the host OS, the UTC window, the repository/branch line, the full HEAD SHA, and
the opening of the "Dirty state" note (tree dirty at run time, 63 vs 72 entries). Non-ASCII characters
in the window: em dash (U+2014, lines 2 and 8), en dash (U+2013, line 5), and middle dot (U+00B7, line
6).
