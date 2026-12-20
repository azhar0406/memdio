# P5-C5-L1-9-BB-S26 — Lines 1–9 (verbatim) of `c5-codec-determinism-s24.txt` with SHA-256 / size / lines

**Task:** Quote lines 1–9 of `phase5-results/c5-codec-determinism-s24.txt` verbatim, with SHA-256, size, and
line count.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A`/`nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **19 lines / 858 bytes**, SHA-256 `9e2b1353…7a41`, tracked and clean (HEAD blob `45398588…`).
Lines 1–9 are the run-metadata block: command, working directory, UTC start/end, HEAD, snapshot manifest path
and its sha256, host, and `uname`. This window is pure ASCII (no non-ASCII characters).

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
| 9 | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |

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
uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
```

Notes:

- **Line 1** — the command, prefixed with `MEMDIO_PARITY_REQUIRE=1` (native-required gate), invoking
  `test_codec_determinism.py`.
- **Lines 3–4** — UTC start (06:50:49Z) and end (06:50:52Z): a 3-second run.
- **Line 6** — the snapshot manifest path (`snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json`).
- **Line 7** — the recorded snapshot manifest sha256 (`snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`).
- **Line 9** — `uname` string; note the kernel build string contains "Ubuntu SMP" while the host distro is
  Debian (as reported by the manifest), consistent with the C4/C6 evidence.

## Read-only confirmation

`git status --porcelain --untracked-files=no` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). Plain `git status --porcelain` additionally lists thousands of untracked files
(concurrent-session plans/reports, etc.); it is not a clean porcelain listing. No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 1–9 of `c5-codec-determinism-s24.txt` (858 B / 19 L, sha256 `9e2b1353…7a41`, tracked and clean, blob
`45398588…`) are quoted verbatim above. This window is the run-metadata block: command, working directory,
UTC timestamps, HEAD, snapshot manifest path + sha256, host (`a7yr9xquq7`), and `uname`. It is pure ASCII.
