# P5-C6-L1-9-BY-S26 — Lines 1–9 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote lines 1–9 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…0c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). Lines 1–9 (9 lines) are the **header block** of the criterion-6 loader-pipeline-parity
evidence record: the title banner (line 1), the criterion statement (line 2), a closing banner rule
(line 3), and six labelled metadata rows — `Command`, `Working directory`, `UTC start`, `UTC end`,
`HEAD`, and `Snapshot manifest sha256` (lines 4–9). All rows use an aligned two-space gap before the
`:` label separator. The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size (bytes) | 1,895 |
| Lines (`wc -l`) | 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c6-loader-pipeline-parity-s24.txt` | 24 |
| Bytes | `wc -c c6-loader-pipeline-parity-s24.txt` | 1,895 |
| SHA-256 | `sha256sum c6-loader-pipeline-parity-s24.txt` | `f157e654…0c08c0` |

## Lines 1–9 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `================================================================================` |
| 2 | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| 3 | `================================================================================` |
| 4 | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| 5 | `Working directory        : /home/node/work/memdio` |
| 6 | `UTC start                : 2026-12-17T07:14:38Z` |
| 7 | `UTC end                  : 2026-12-17T07:14:50Z` |
| 8 | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 9 | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |

Raw verbatim (no prefix):

```
================================================================================
Criterion 6 evidence: loader pipeline parity passes in required native parity mode
================================================================================
Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
Working directory        : /home/node/work/memdio
UTC start                : 2026-12-17T07:14:38Z
UTC end                  : 2026-12-17T07:14:50Z
HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
```

## Notes on the window

- **Lines 1–3** — the document banner: an 80-char `=` rule, the criterion-6 statement ("loader
  pipeline parity passes in required native parity mode"), and a closing `=` rule.
- **Line 4** — the `Command` row: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
  tests/test_loader_pipeline_parity.py`.
- **Line 5** — the `Working directory` row: `/home/node/work/memdio`.
- **Line 6** — the `UTC start` row: 2026-12-17T07:14:38Z.
- **Line 7** — the `UTC end` row: 2026-12-17T07:14:50Z.
- **Line 8** — the `HEAD` row: full SHA `64fae9be…1062e`.
- **Line 9** — the `Snapshot manifest sha256` row: `dbaf5a1d…a5cd91`.
- All labelled rows (4–9) share the same two-space gap before the `:` separator.

## Non-ASCII check

`sed -n '1,9p' c6-loader-pipeline-parity-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window
is pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences or trailing whitespace).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 1–9 of `c6-loader-pipeline-parity-s24.txt` (1,895 B / 24 L, tracked and clean, blob
`cbcc1814…`) are quoted verbatim above. This 9-line header block is the criterion-6 loader-pipeline
evidence record's title banner and six labelled metadata rows (`Command`, `Working directory`,
`UTC start`, `UTC end`, `HEAD`, `Snapshot manifest sha256`). The window is pure ASCII.
