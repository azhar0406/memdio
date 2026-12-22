# P5 C5 — determinism evidence facts (ra, s26)

**Task:** verify live that the C5 determinism record is 858 B / 19 lines with SHA-256 prefix
`9e2b1353`; write `plans/work-p5-c5-evidence-facts-ra-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo — plus three one-token
line-number corrections inside my own earlier untracked reports of this session (see §4). No source,
plan, evidence, decision or fixture file was edited; no Git mutation; no build, test, benchmark, and
the recorded pytest command was **not** re-run.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**The record is exactly as stated: 858 bytes, 19 lines, SHA-256 `9e2b1353…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes | **858** (`stat -c %s`, `wc -c`, `git cat-file -s`, snapshot copy — all agree) |
| Lines | **19** (`wc -l`, `awk END{NR}`, `grep -c ""` — all 19; last byte `\n`) |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`) |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 06:50:58 |
| Snapshot copy | `phase5-results/source-snapshot-final-s24/tree/phase5-results/` — 858 B, identical SHA-256 |
| Earlier snapshot | absent from `source-snapshot-s24/tree` (captured 04:34Z, before this 06:50Z run) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 858 B | **VERIFIED** | Four independent readings return 858 |
| K2 19 lines | **VERIFIED** | `wc -l` 19, `awk END{NR}` 19, `grep -c ""` 19; LF-terminated |
| K3 SHA-256 starts `9e2b1353` | **VERIFIED** | Full digest `9e2b13531429…2c17a41`; snapshot copy has the same digest |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `45398588…` from `dfdef82`; no worktree modification |
| K5 `command=` is criterion 5's proof command (`c5 :1`) | **VERIFIED** | `plans/phase5-exit-criteria.md:9` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` to exit 0; the record's `.venv/bin/python -m pytest -q tests/test_codec_determinism.py` is that command with the project interpreter |
| K6 `cwd=/home/node/work/memdio` (`c5 :2`) | **VERIFIED** | Repository root; the criterion is run from there, and the recorded output path is consistent |
| K7 Run window `06:50:49Z`–`06:50:52Z` vs file mtime `06:50:58Z` (`c5 :3–4`) | **VERIFIED** | 6 s between the last run second and the file write — a consistent header-then-write order |
| K8 `HEAD=64fae9be3e4e…` (`c5 :5`) | **VERIFIED as capture baseline** | `64fae9b` is the s24 base commit in the snapshot manifest; HEAD is now `e1b9066` (post-capture drift) |
| K9 `snapshot_manifest_sha256=dbaf5a1d…` (`c5 :6–7`) | **VERIFIED** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` → `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`, exact match |
| K10 Host and version block: `host=a7yr9xquq7`, uname string, Python 3.11.2, pytest 9.2.0, `Linux-7.0.0-38-generic-x86_64-with-glibc2.36` (`c5 :8–12`) | **VERIFIED** | `uname -n` → `a7yr9xquq7`; `.venv/bin/python -c "import platform,sys;print(platform.platform());print(sys.version.split()[0])"` → `Linux-7.0.0-38-generic-x86_64-with-glibc2.36` / `3.11.2`; `import pytest` → 9.2.0 |
| K11 `4 passed in 2.42s`, 4 dots, `exit_code=0` (`c5 :15–18`) | **VERIFIED arithmetically** | `tests/test_codec_determinism.py` defines exactly **4** test functions and uses no `parametrize`, so 4 collected tests is the only possible count for that file; the output block shows 4 dots and `4 passed`; exit 0 matches criterion 5's "exits 0" |
| K12 `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` (`c5 :19`) | **VERIFIED** | The file contains no `skipped`/`failure` line; the 4 dots are all passes; the self-check sentence agrees with the output block |
| K13 Scope: this is a single local cell, not the sixteen-cell matrix (`c5` whole file) | **NOTE** | `phase5-results/INDEX.md:15` still specifies sixteen files (`c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`) and marks row 5 **PENDING**; the s24 file proves criterion 5's local-only run on Debian/py3.11 only |

**Count:** 12 of 12 checkable claims verified (K8 at capture time; K11/K12 arithmetically and textually),
0 partial, 0 wrong. K13 is a scope observation. Two minor notes (D1–D2).

## 1. The record (all 19 lines)

| # | Line |
|---|---|
| 1 | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| 2 | `cwd=/home/node/work/memdio` |
| 3–4 | `utc_start=2026-12-17T06:50:49Z` / `utc_end=2026-12-17T06:50:52Z` |
| 5 | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 6–7 | `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` + its sha256 `dbaf5a1d…` |
| 8–9 | `host=a7yr9xquq7`, full `uname` string |
| 10–12 | `python_version=Python 3.11.2`, `pytest_version=pytest 9.2.0`, `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| 13 | blank |
| 14–17 | `--- full pytest output ---`, `....  [100%]`, `4 passed in 2.42s`, `--- end pytest output ---` |
| 18–19 | `exit_code=0`, `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The record is a bare `key=value` block: it does not name the criterion it answers, does not cite the evidence file's own path, and gives `Host`/`python_platform` without the distro line (`Debian GNU/Linux 12`) that the C1/C2/C4 records carry. The command, cwd, UTC window, HEAD, snapshot-manifest hash, versions and exit code are all present, so it remains usable as evidence |
| D2 | Minor | `phase5-results/INDEX.md` is stale about this artifact: row 5 lists a sixteen-cell matrix as **PENDING** and the "Entirely missing" line still names `c5`, although this tracked local record exists and reproduces. The index was amended for c4's local-only recording but not for c5's (or c7's) |

Neither note changes the fact set: size, line count and hash all match, the snapshot copy is
byte-identical, and the recorded run is self-consistent (4 test functions, 4 dots, `4 passed`,
`0 skipped`, exit 0).

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was **not** re-run. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git log`, `git status`, `git show`, `ls`, `uname -n`, `grep`,
`awk`, `od`, `.venv/bin/python --version`, a read-only `platform`/`sys` print and a read-only
`import pytest` version print. Caveats: (a) the worktree is shared and volatile, so HEAD and index
states are point-in-time; (b) the file is tracked and clean, so any later change would appear in
`git status`; (c) `4 passed` is checked against the test functions and parametrisation in the named
file, not by executing it.

## 4. Housekeeping (disclosed)

While checking this record's criterion citation against `plans/phase5-exit-criteria.md`, the criteria
were confirmed to begin at **line 5** (`1. Golden vectors…`) with `5 → 1, 6 → 2, 7 → 3, 8 → 4, 9 → 5,
10 → 6, 11 → 7`. Two of my earlier reports of this session cited criterion 1 at `:7` and criterion 2 at
`:8`; both were off by two and have been corrected in place to `:5` and `:6`
(`plans/work-p5-c1-evidence-facts-qv-s26.md`, `plans/work-p5-c1-evidence-facts-ra-s26.md`,
`plans/work-p5-c2-evidence-facts-qx-s26.md`). Nothing else in those files changed, and no tracked
file was touched.
