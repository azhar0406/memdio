# P5 C6 — loader pipeline parity evidence facts (rn, s26)

**Task:** verify live that `phase5-results/c6-loader-pipeline-parity-s24.txt` is 1,895 B / 24 lines
with SHA-256 prefix `f157e654`; write `plans/work-p5-c6-evidence-facts-rn-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark, and the recorded
pytest command was **not** re-run.
**Capture:** 2026-12-18T04:16–04:22Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c6 :N` = `phase5-results/c6-loader-pipeline-parity-s24.txt`.

---

## 0. Verdict

**The record is exactly as stated: 1,895 bytes, 24 lines, SHA-256 `f157e654…`.** Its arithmetic is
consistent (12 dots, `12 passed`, exit 0, `0 skipped`), but its `HEAD 64fae9b` line does not describe
the test file it actually ran — see D1.

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Bytes | **1,895** (`stat -c %s`, `wc -c`, `git cat-file -s`, final-snapshot copy, final manifest entry) |
| Lines | **24** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** (prefix `f157e654`) |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 07:15:00 |
| Final snapshot | present, 1,895 B, digest `f157e654…`, recorded as `origin: untracked` |
| Earlier s24 snapshot | absent from the tree **and** from its 691-file manifest (captured 04:34:00Z) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,895 B | **VERIFIED** | Five independent readings agree: `stat`, `wc -c`, `git cat-file -s`, the final-tree copy and the final manifest entry (`size: 1895`) |
| K2 24 lines | **VERIFIED** | `wc -l` 24, `awk END{NR}` 24, `grep -c ""` 24; LF-terminated |
| K3 SHA-256 starts `f157e654` | **VERIFIED** | Full digest `f157e6541ede…0c08c0`; the snapshot copy is byte-identical (`cmp` clean) and the final manifest entry carries the same digest |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `cbcc1814…` from `dfdef82`; porcelain empty; mtime 2026-12-17 07:15:00Z |
| K5 Command is criterion 6's proof command (`c6 :4`) | **VERIFIED** | `plans/phase5-exit-criteria.md:10` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` to exit 0; `c6 :4` is that command with `.venv/bin/python -m` in front, carrying the same env flag |
| K6 `cwd` and the UTC window (`c6 :5–7`) | **VERIFIED** | `/home/node/work/memdio` is the repo root; window 07:14:38Z→07:14:50Z is **12.0 s**, consistent with `12 passed in 11.59s`, and the file's 07:15:00Z mtime is 10 s after the window ends |
| K7 `HEAD: 64fae9be…` is the cited baseline's commit (`c6 :8`) | **VERIFIED against the manifest named at `c6 :9`** | `source-snapshot-s24/manifest.json` records `repo.base_commit_HEAD = 64fae9be3e4e729893fcbe87dc66d3e42e71062e` and `captured_at_utc 2026-12-17T04:34:00Z`; current HEAD `e1b9066` is post-capture drift. The HEAD line is however not the version that was tested — see D1 |
| K8 `Snapshot manifest sha256: dbaf5a1d…` (`c6 :9`) | **VERIFIED** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` → `dbaf5a1d4f64…1a5cd91`, exactly the recorded value |
| K9 Host/version lines (`c6 :10–13`) | **VERIFIED** | `.venv/bin/python --version` → 3.11.2; `pytest.__version__` → 9.2.0; `/etc/os-release` `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`; `uname -n` → `a7yr9xquq7`; `uname -srm` → `Linux 7.0.0-38-generic x86_64`, all as recorded |
| K10 `12 passed in 11.59s`, 12 dots, `Exit code: 0` (`c6 :19–23`) | **VERIFIED arithmetically** | `tests/test_loader_pipeline_parity.py` defines exactly **12** `def test_` functions with no `parametrize` in the worktree and at HEAD; line 19 contains exactly **12** dots; line 20 reads `12 passed in 11.59s`; line 23 reads `Exit code: 0` |
| K11 `0 skipped, 0 failed` (`c6 :24`) | **VERIFIED** | No `skipped`/`failed` token occurs anywhere in the record except that self-check line; the module's only skip path (`:378–381`) is guarded by `not native["native"]`, so its non-execution proves the extension was importable and the run was in real native mode |
| K12 The **tested** file content is pinned and unchanged | **VERIFIED (new check)** | Both manifests record `tests/test_loader_pipeline_parity.py` at **18,049 B / sha256 `ce94813c…`**; the live worktree file hashes to the same `ce94813c…` and is clean, with the same 12 test functions — so the 12-test set the record ran is provably today's set |
| K13 Snapshot placement is consistent | **VERIFIED** | s24 manifest (04:34:00Z, 691 entries): **0** c6 entries; final manifest (07:51:12Z, 1,542 entries): exactly one, `size 1895`, `sha256 f157e654…`, `origin: untracked` — exactly what a 07:15 file committed only at 08:28 should look like |

**Count:** 13 of 13 claims verified (K10/K12 arithmetically and by hash), 0 partial, 0 wrong.
Four notes (D1–D4).

## 1. The record (all 24 lines)

| Lines | Content |
|---|---|
| 1–3 | Ruled title block: "Criterion 6 evidence: loader pipeline parity passes in required native parity mode" |
| 4–5 | Command (with `MEMDIO_PARITY_REQUIRE=1`) and working directory |
| 6–8 | UTC start `07:14:38Z`, UTC end `07:14:50Z`, HEAD `64fae9be…` |
| 9–13 | Snapshot manifest sha `dbaf5a1d…`, Python 3.11.2, pytest 9.2.0, Debian GNU/Linux 12, full uname |
| 15–21 | `FULL TEST OUTPUT`: pytest-asyncio deprecation warning (3 lines), 12 dots + `[100%]`, `12 passed in 11.59s`, end marker |
| 23–24 | `Exit code: 0`, `Skip/failure check : 0 skipped, 0 failed` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (reproducibility)** | The `HEAD 64fae9b` line does not describe the tested file. At `64fae9b` the committed `tests/test_loader_pipeline_parity.py` is 13,639 B / blob `063284d4` with **11** test functions; the run produced **12 passed** from the then-uncommitted worktree version (18,049 B / `ce94813c`), which is +111 lines adding `test_native_present_opt_in_selects_rust_and_frames_match()` and entered Git only in `dfdef82` (08:28Z). A checker who re-runs at the cited commit gets `11 passed`, not 12. The record has no dirty-state paragraph, unlike the strongest C1/C3 records. Mitigation: the same s24 manifest it cites pins the tested file at `ce94813c` (K12), so the exact content is recoverable |
| D2 | Minor | The cited baseline cannot contain the evidence it baselines: the s24 manifest was captured 2 h 40 m before the run (04:34:00Z, 691 files) and has **0** c6 entries, while the file first appears in the final manifest at 07:51:12Z still marked `origin: untracked`. Citing it is defensible as a source-state anchor (it does pin the test file), but the pair "baseline manifest + later run" is not self-documenting |
| D3 | Minor | `phase5-results/INDEX.md` is stale about this artefact: row 6 (`:16`) still lists a sixteen-cell matrix (`c6-loader-contract-USE_RUST{0,1}-…`) as **PENDING**, `:50` names c6 among "entirely missing", and `:55` lists it under "PENDING rerun after source fixes" — although this tracked local record exists, is committed, and reproduces |
| D4 | Informational | The suite's only `pytest.skip` (`:378–381`) is guarded purely by `not native["native"]` and does **not** consult `MEMDIO_PARITY_REQUIRE`, unlike `tests/_parity_native.require_native()` which raises instead of skipping under the flag. In require mode with an absent extension this module would therefore report 1 skipped rather than a hard failure. The recorded `0 skipped` shows the branch was not taken, so the point is latent, not a defect in this evidence |

None of the notes changes the fact set: size, line count and hash are exact, the snapshot copy is
byte-identical, the command matches criterion 6, and the run block is self-consistent (12 test
functions, 12 dots, `12 passed in 11.59s`, exit 0, `0 skipped`, 0 failed).

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`cmp`, `git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git diff`, `git log`,
`git status`, `git hash-object`, `ls`, `find`, `grep`, `awk`, `sed`, `uname`, `/etc/os-release`,
`python3` (manifest parsing, hash comparison, window arithmetic), `.venv/bin/python --version` and a
read-only `import pytest` version print. Caveats: (a) the worktree is shared and volatile, so HEAD and
status are point-in-time; (b) the record is tracked and clean, so any later edit would appear in
`git status`; (c) `12 passed` is checked against the test functions and parametrisation plus the
manifest's own content hash for that file — not by executing the suite.
