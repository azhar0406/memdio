# P5 C5 — determinism evidence facts, third dedicated pass (rl, s26)

**Task:** verify live that `phase5-results/c5-codec-determinism-s24.txt` is 858 B / 19 lines with
SHA-256 prefix `9e2b1353`; write `plans/work-p5-c5-evidence-facts-rl-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
pytest command was **not** re-run.
**Capture:** 2026-12-18T04:09–04:12Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c5 :N` = `phase5-results/c5-codec-determinism-s24.txt`.

---

## 0. Verdict

**The record is exactly as stated: 858 bytes, 19 lines, SHA-256 `9e2b1353…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes | **858** (`stat -c %s`, `wc -c`, `git cat-file -s`, final-manifest entry, snapshot copy) |
| Lines | **19** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`) |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 06:50:58 |
| Final snapshot | present, 858 B, digest `9e2b1353…`, recorded there as `origin: untracked` |
| Earlier s24 snapshot | absent from the tree **and** from its 691-file manifest (captured 04:34:00Z) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 858 B | **VERIFIED** | Five independent readings agree: `stat`, `wc -c`, `git cat-file -s`, the final-snapshot tree copy and the final manifest entry (`size: 858`) |
| K2 19 lines | **VERIFIED** | `wc -l` 19, `awk END{NR}` 19, `grep -c ""` 19; LF-terminated |
| K3 SHA-256 starts `9e2b1353` | **VERIFIED** | Full digest `9e2b13531429…2c17a41`; the snapshot copy and the final manifest entry carry the same digest |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `45398588…` from `dfdef82`; porcelain empty; mtime 06:50:58Z |
| K5 Command is criterion 5's proof command (`c5 :1`) | **VERIFIED** | `plans/phase5-exit-criteria.md:9` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` to exit 0; `c5 :1` is that command with `.venv/bin/python -m` in front |
| K6 `cwd=/home/node/work/memdio` (`c5 :2`) | **VERIFIED** | Repository root; the criterion's own working directory |
| K7 Run window `06:50:49Z`–`06:50:52Z` vs mtime `06:50:58Z` (`c5 :3–4`) | **VERIFIED** | 6 s between the recorded end second and the file write — header-then-write ordering |
| K8 `HEAD=64fae9be…` (`c5 :5`) | **VERIFIED against the cited baseline** | The manifest named at `c5 :6` records `repo.base_commit_HEAD = 64fae9be3e4e729893fcbe87dc66d3e42e71062e`, `captured_at_utc 2026-12-17T04:34:00Z`, `snapshot_id p5-stable-s24-20261217T043400Z-07a76158`. Current HEAD `e1b9066` is post-capture drift |
| K9 `snapshot_manifest` path and sha256 (`c5 :6–7`) | **VERIFIED** | `phase5-results/source-snapshot-s24/manifest.json` hashes to `dbaf5a1d4f64…6db1a5cd91`, exactly the recorded value |
| K10 Host and environment block (`c5 :8–12`) | **VERIFIED** | `uname -n` → `a7yr9xquq7`; full uname string matches; `.venv/bin/python` → 3.11.2; `platform.platform()` → `Linux-7.0.0-38-generic-x86_64-with-glibc2.36`; `pytest.__version__` → 9.2.0 |
| K11 `4 passed in 2.42s`, 4 dots, `exit_code=0` (`c5 :15–18`) | **VERIFIED arithmetically** | `tests/test_codec_determinism.py` defines exactly **4** `def test_*` with no `parametrize` at `64fae9b`, at HEAD and in the worktree; line 15 contains exactly 4 dots; exit 0 is the criterion's pass condition |
| K12 `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` (`c5 :19`) | **VERIFIED** | No `skipped`/`failed` line anywhere in the record or the output block; the module's contract is "a required-but-absent extension raises, never skips" (`tests/test_codec_determinism.py:33–34`), so a pass under `MEMDIO_PARITY_REQUIRE=1` proves the native extension was importable |
| K13 The tested file was byte-identical at the cited baseline and today | **VERIFIED (new check)** | Both manifests carry `tests/test_codec_determinism.py` with `size: 7668`, `sha256: e572c8578353…`; the live worktree file hashes to the same `e572c857…` and is clean. So the 4-test set the record ran is exactly the set present now |
| K14 The record's own position in the snapshot timeline is consistent | **VERIFIED (new check)** | The s24 manifest (04:34:00Z capture, 691 files) contains **0** c5 entries, while the final manifest (07:51:12Z, 1,542 entries) carries it as `path: phase5-results/c5-codec-determinism-s24.txt`, `size: 858`, `sha256: 9e2b1353…`, `origin: untracked` — exactly what a 06:50 file that was committed only later (`dfdef82`) should look like |
| K15 The 4-test set is unchanged by the only post-capture edit to the file | **VERIFIED** | `git diff --stat 64fae9b HEAD -- tests/test_codec_determinism.py` → `1 file changed, 1 deletion(-)`; the sole change removes an unused `import hashlib`, so the test count stays 4 |
| K16 The record answers criterion 5 locally only | **NOTE (scope)** | `phase5-results/INDEX.md:15` specifies a sixteen-file matrix `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` and marks row 5 **PENDING**; the s24 file proves one local Debian/py3.11 cell, which is what `plans/phase5-exit-criteria.md:9` labels **Local-only** |

**Count:** 15 of 15 checkable claims verified (K11/K13/K15 arithmetically and by hash comparison),
0 partial, 0 wrong. K16 is a scope observation. Three notes (D1–D3).

## 1. The record (all 19 lines)

| # | Line |
|---|---|
| 1–2 | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` / `cwd=/home/node/work/memdio` |
| 3–4 | `utc_start=2026-12-17T06:50:49Z` / `utc_end=2026-12-17T06:50:52Z` |
| 5 | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 6–7 | snapshot-manifest path + `dbaf5a1d…` sha256 |
| 8–9 | `host=a7yr9xquq7` and the full uname string |
| 10–12 | Python 3.11.2, pytest 9.2.0, `Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| 13 | blank |
| 14–17 | output markers, `....  [100%]`, `4 passed in 2.42s` |
| 18–19 | `exit_code=0`, `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The record is a bare `key=value` block: no criterion reference, no evidence-file path, no OS distro line (`Debian GNU/Linux 12`) and no interpreter executable path, all of which the C1/C2/C3/C4 records carry. Command, cwd, UTC window, HEAD, manifest hash, versions, exit code and skip check are present, so it remains usable |
| D2 | Minor | The cited baseline cannot contain the evidence it baselines. The s24 manifest was captured at 04:34:00Z with 691 files and no c5 entry, while the run is at 06:50Z; the file first appears in the final manifest at 07:51:12Z, still marked `origin: untracked`. Citing the s24 manifest is correct as a source-state anchor, but the pair "baseline manifest + later run" is not self-documenting |
| D3 | Minor | `phase5-results/INDEX.md` is stale about this artifact: row 5 lists a sixteen-cell matrix as **PENDING** and the "Entirely missing" line still names `c5`, although this tracked local record exists and reproduces |

None of the notes changes the fact set: size, line count and hash are exact, the snapshot copy and the
final manifest entry agree, and the run block is self-consistent (4 test functions, 4 dots,
`4 passed`, `0 skipped`, exit 0).

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git diff`, `git log`,
`git status`, `ls`, `uname -n`, `grep`, `awk`, `od`, `python3` (manifest parsing and hash comparison
only), `.venv/bin/python --version` and read-only `platform`/`sys`/`pytest` prints. Caveats: (a) the
worktree is shared and volatile, so HEAD, status and snapshot facts are point-in-time; (b) the record
is tracked and clean, so any later edit would appear in `git status`; (c) `4 passed` is checked
against the test functions and parametrisation plus the manifest's own content hash for that file —
not by executing the suite.
