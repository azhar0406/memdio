# P5-C1-L34-51-CD-S26 — Lines 34–51 (verbatim) of `c1-goldens-check.txt`

**Task:** Quote lines 34–51 of `phase5-results/c1-goldens-check.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…b739`, tracked and clean (HEAD blob
`4dea9ae1…`). Lines 34–51 (18 lines) are the **tail** of the golden-vectors evidence record, past the
header and the (earlier) git-dirty note. They comprise three sections separated by `=` / `-` rule
lines: the **COMMAND OUTPUT** section (lines 34–39, ending in `--check OK: no drift` and `EXIT=0`),
the **GOLDEN FILES COMPARED BY --check** section (lines 40–45, listing three golden-file paths with
parenthetical notes — the first path's note wraps across lines 42–43 with continuation indentation
aligned under the parenthetical), and the **NOTES** section (lines 46–51, two bullet notes and a
closing `=` rule). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and
`cat -A`).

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

## Lines 34–51 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 34 | `================================================================================` |
| 35 | `COMMAND OUTPUT` |
| 36 | `--------------------------------------------------------------------------------` |
| 37 | `--check OK: no drift` |
| 38 | `EXIT=0` |
| 39 | `--------------------------------------------------------------------------------` |
| 40 | `GOLDEN FILES COMPARED BY --check` |
| 41 | `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` |
| 42 | `                                             fields are excluded from the stable` |
| 43 | `                                             comparison, see stable_document())` |
| 44 | `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` |
| 45 | `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` |
| 46 | `--------------------------------------------------------------------------------` |
| 47 | `NOTES` |
| 48 | `  - Re-run in this session against the current source state; previous file` |
| 49 | `    (2026-12-16T18:47Z) is superseded by this one.` |
| 50 | `  - No repository source was edited to produce this evidence.` |
| 51 | `================================================================================` |

Raw verbatim (no prefix):

```
================================================================================
COMMAND OUTPUT
--------------------------------------------------------------------------------
--check OK: no drift
EXIT=0
--------------------------------------------------------------------------------
GOLDEN FILES COMPARED BY --check
  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata
                                             fields are excluded from the stable
                                             comparison, see stable_document())
  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)
  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)
--------------------------------------------------------------------------------
NOTES
  - Re-run in this session against the current source state; previous file
    (2026-12-16T18:47Z) is superseded by this one.
  - No repository source was edited to produce this evidence.
================================================================================
```

## Notes on the window

- **Lines 34–36** — COMMAND OUTPUT section header: an `=` rule, the `COMMAND OUTPUT` title, and a `-`
  rule.
- **Lines 37–38** — the command results: `--check OK: no drift` and `EXIT=0`.
- **Line 39** — a `-` rule closing the COMMAND OUTPUT section.
- **Line 40** — the `GOLDEN FILES COMPARED BY --check` section header.
- **Lines 41–45** — three golden-file entries, each indented two spaces with a parenthetical note:
  `tests/parity_vectors/codec_vectors.json` (goldens + metadata, host-metadata excluded),
  `tests/parity_vectors/signals.bin` (raw LE f64 sidecar, sha256-pinned), and
  `memdio-rs/tests/parity_goldens.rs` (const golden bytes + sha256 pins).
- **Lines 42–43** — the continuation of the first entry's note (`fields are excluded from the stable
  comparison, see stable_document()`), indented to align under the parenthetical on line 41.
- **Line 46** — a `-` rule.
- **Line 47** — the `NOTES` section header.
- **Lines 48–49** — first note: re-run against current source; the previous file (2026-12-16T18:47Z)
  is superseded.
- **Line 50** — second note: no repository source was edited to produce this evidence.
- **Line 51** — the closing `=` rule.

## Non-ASCII check

`sed -n '34,51p' c1-goldens-check.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is pure
ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-` escape
sequences). Note line 49 contains the timestamp `2026-12-16T18:47Z` and line 41 a parenthetical with a
`;` — all ASCII.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 34–51 of `c1-goldens-check.txt` (3,003 B / 51 L, tracked and clean, blob `4dea9ae1…`) are quoted
verbatim above. This 18-line window is the file's tail: the COMMAND OUTPUT section (`--check OK: no
drift`, `EXIT=0`), the GOLDEN FILES COMPARED BY --check section (three golden-file entries, the first
with a two-line wrapped note), and the NOTES section (supersession of the prior 2026-12-16T18:47Z
file; no repository source edited). The window is pure ASCII.
