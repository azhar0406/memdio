# P5-C5-L1-9-BN-S26 — Lines 1–9 (verbatim) of `c5-codec-determinism-s24.txt`

**Task:** Quote lines 1–9 of `phase5-results/c5-codec-determinism-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **19 lines / 858 bytes**, SHA-256 `9e2b1353…7a41`, tracked and clean (HEAD blob
`45398588…`). Lines 1–9 (9 lines) are the file's **header metadata block**: the `command` (the
`MEMDIO_PARITY_REQUIRE=1` pytest run over `tests/test_codec_determinism.py`), `cwd`, `utc_start`,
`utc_end`, `HEAD`, `snapshot_manifest`, `snapshot_manifest_sha256`, `host`, and `uname`. The window is
**pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and `cat -A`). Note that line 9 contains a
double space in `Fri  4` (two spaces between "Fri" and "4", as in a normal `uname` string).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Size (bytes) | 858 |
| Lines (`wc -l`) | 19 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c5-codec-determinism-s24.txt` | 19 |
| Bytes | `wc -c c5-codec-determinism-s24.txt` | 858 |
| SHA-256 | `sha256sum c5-codec-determinism-s24.txt` | `9e2b1353…7a41` |

## Lines 1–9 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| 2 | `cwd=/home/node/work/memdio` |
| 3 | `utc_start=2026-12-17T06:50:49Z` |
| 4 | `utc_end=2026-12-17T06:50:52Z` |
| 5 | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 6 | `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` |
| 7 | `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 8 | `host=a7yr9xquq7` |
| 9 | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |

Raw verbatim (no prefix):

```
command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
cwd=/home/node/work/memdio
utc_start=2026-12-17T06:50:49Z
utc_end=2026-12-17T06:50:52Z
HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
host=a7yr9xquq7
uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri  4 09:10:14 UTC 2026 x86_64 GNU/Linux
```

## Notes on the window

- **Line 1** — `command`: the `MEMDIO_PARITY_REQUIRE=1` (native-required gate) pytest run over
  `tests/test_codec_determinism.py`.
- **Line 2** — `cwd`: `/home/node/work/memdio`.
- **Lines 3–4** — the UTC window: `utc_start=2026-12-17T06:50:49Z`, `utc_end=2026-12-17T06:50:52Z`
  (a 3-second run).
- **Line 5** — `HEAD`: the source tree at `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
- **Line 6** — `snapshot_manifest`: `phase5-results/source-snapshot-s24/manifest.json`.
- **Line 7** — `snapshot_manifest_sha256`: `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- **Line 8** — `host`: `a7yr9xquq7`.
- **Line 9** — `uname`: full kernel string (`Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP
  PREEMPT_DYNAMIC Fri  4 09:10:14 UTC 2026 x86_64 GNU/Linux`), retaining the double space between
  `Fri` and `4`.

## Non-ASCII check

`sed -n '1,9p' c5-codec-determinism-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is
pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 1–9 of `c5-codec-determinism-s24.txt` (858 B / 19 L, tracked and clean, blob `45398588…`) are
quoted verbatim above. This 9-line window is the file's header metadata block: the `command` (the
`MEMDIO_PARITY_REQUIRE=1` pytest run over `test_codec_determinism.py`), `cwd`, the UTC run window
(06:50:49Z→06:50:52Z), `HEAD`, the snapshot manifest path and its SHA-256, the `host`, and the full
`uname` kernel string. The window is pure ASCII.
