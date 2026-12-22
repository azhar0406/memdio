# WORK — P5 Criterion 4 local evidence recheck (session 25, read-only)

**Task:** verify the C4 local evidence files and the `phase5-results/INDEX.md` row against live claims.
**Mode:** READ-ONLY. No source, test, evidence, index or plan file was edited except this report; no Git mutation, no test execution beyond `pytest --collect-only`, no benchmark.
**When:** 2026-12-17T11:49–11:52Z (report written 11:52Z).
**Repo / branch / HEAD:** `/home/node/work/memdio`, `phase5-parity`, **`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`)**.
**Environment verified live:** `.venv/bin/python` = Python 3.11.2, pytest 9.2.0, `/etc/os-release` → `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"`.

## 1. Artifacts under review

| Artifact | sha256 | Size | mtime | git |
|---|---|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | 2,818 B | 2026-12-17T04:35:42Z | tracked, clean (committed `dfdef82`, 08:28:07Z) |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | 2,817 B | 2026-12-17T04:35:51Z | tracked, clean (same commit) |
| `phase5-results/INDEX.md` (row 4 and presence-check line) | — | 8,095 B | 2026-12-17T04:36Z | tracked, clean |
| `tests/test_codec_parity_matrix.py` (artifact the evidence tests) | `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383` | 22,337 B | 2026-12-16T12:49:58Z | tracked, clean |

**Provenance:** both evidence files are preserved byte-exact in `phase5-results/source-snapshot-final-s24/` (tree copies hash-identical) and listed in that snapshot's `manifest.json` (`files[]`, `origin: untracked`, sizes 2,818 / 2,817, same sha256). Snapshot captured 2026-12-17T07:51:12Z at HEAD `64fae9b`. They do **not** appear in the earlier `source-snapshot-s24` tree (created after that snapshot).

## 2. Claim-by-claim verification

| # | Claim (evidence file / INDEX row 4) | Live check | Verdict |
|---|---|---|---|
| C1 | Both expected files exist with these exact names | both present, names match INDEX row exactly | ✅ |
| C2 | `USE_RUST=0` leg: `12 passed`, exit 0, 0 failed, 0 skipped | evidence body: `............ [100%]` / `12 passed in 14.66s`; `Exit code: 0`; no "skipped" in output | ✅ |
| C3 | `USE_RUST=1` leg: `12 passed`, exit 0, 0 failed, 0 skipped | `12 passed in 9.34s`; `Exit code: 0`; no "skipped" | ✅ |
| C4 | Exact commands, env-prefix included, verbatim | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` and `MEMDIO_USE_RUST=1 …` — both match criterion 4's command plus the leg override | ✅ |
| C5 | Interpreter Python 3.11.2, pytest 9.2.0 | live `python -V` 3.11.2, `pytest --version` 9.2.0 | ✅ |
| C6 | Host is Debian 12 bookworm; "Ubuntu" only in kernel build string | live `/etc/os-release` PRETTY_NAME matches; `uname -a` contains `#38-Ubuntu SMP` | ✅ |
| C7 | `MEMDIO_PARITY_REQUIRE=1` is a hard gate, no skip path | `tests/_parity_native.py` gate semantics present (`MEMDIO_PARITY_REQUIRE`, raises when native unavailable) | ✅ |
| C8 | Required set is exactly the 12 named tests | live `pytest --collect-only -q tests/test_codec_parity_matrix.py` → **12 tests collected**, ids identical to the list in both evidence files (`test_p_c01_c0_empty` … `test_no_numeric_tolerance_predicates`); file defines exactly 12 `def test_` functions | ✅ |
| C9 | Recorded UTC 2026-12-17T04:35:06Z | file mtimes 04:35:42Z / 04:35:51Z; the header explicitly says the runs happened "minutes earlier" and 04:35:06Z is the metadata capture time, not a per-run window | ⚠ accurate as described, but timestamps are compose-time only (see G5) |
| C10 | INDEX row 4 expected files, **PRESENT (local Debian py3.11)**, "Both legs exit 0, 12/12 passed, 0 skipped; proper evidence header", supersession note, reference to `plans/work-p5-c4-evidence-s24.md` | all four elements match live files; the referenced work report exists and documents the supervisor decision (v1797482345 = A), the base/opt-out/native runs (9.57 s / 14.66 s / 9.34 s) and the skip policy | ✅ |
| C11 | Criterion 4 is Local-only and covers normalization pin + MC3M framing | `plans/phase5-exit-criteria.md:8` says Local-only, command `test_codec_parity_matrix.py`; the 12 tests include `test_mem3_signal_normalization_pinned`, `test_mc3m_framing_byte_identical`, `test_no_numeric_tolerance_predicates` | ✅ |
| C12 | Prior review `plans/review-p5-c4-evidence-s24.md` verdict | **APPROVED**, with an independent read-only rerun and collect-only check; two non-blocking notes (headers checklist, base leg not an evidence file) | ✅ consistent |

## 3. Discrepancies and gaps (none invalidate the PASS)

| ID | Finding | Severity |
|---|---|---|
| G1 | **No HEAD / source hash / snapshot reference in either evidence header.** The run cannot be tied to a commit from the files alone; unlike c5/c12 evidence they record no commit, hash manifest or input hashes. Mitigation: the tested file `tests/test_codec_parity_matrix.py` is byte-identical (`32f66104…`) in the live tree and in both preserved snapshot trees, and the evidence files themselves are manifest-pinned at HEAD `64fae9b`. | Medium (provenance quality, not correctness) |
| G2 | **INDEX presence-check line is stale:** "`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md` committed; c9/c10/c11/c12/c14/c15 are untracked." Live: `git ls-files phase5-results` returns **2,310 paths**, including c4, c9, c10, c11, c12, c14, c15 and the snapshot trees. | Medium (documentation defect in INDEX.md) |
| G3 | **Cited raw captures gone:** the s24 review verified raw runs at `/tmp/opencode/p5c4/{base,rust0,rust1}.out`; that scratch directory no longer exists. The two evidence files are the only durable record (they are git- and manifest-pinned, so this is acceptable). | Low |
| G4 | **Base leg not an evidence file:** the no-override run (`12 passed in 9.57s`) is documented only in `plans/work-p5-c4-evidence-s24.md`; INDEX refers to "both legs" (the two USE_RUST files). Prior review marked this non-blocking. | Low |
| G5 | **Header time semantics:** `Recorded (UTC) 04:35:06Z` precedes the file mtimes by 36–45 s and is described as the run window "minutes earlier"; there are no per-run start/end stamps. Durations (14.66 s / 9.34 s) are the only timing record. | Low |
| G6 | **Adjacent staleness unchanged:** INDEX row 12 still reports C12 clippy/machete/deny "BLOCKED" although C12 evidence has been `PASS` since 07:46Z (see `plans/work-p5-c12-status-s25.md`). Out of C4 scope; noted because it sits in the same index. | Low (separate task) |

## 4. Verdict

- **C4 local evidence: intact, internally consistent and reproducible against the live tree.** Names, both exit codes, 12/12 passed with 0 skips, exact commands, interpreter/pytest/host metadata and the 12-test required set all verify; the files are byte-identical to the final-s24 manifest copies.
- **INDEX row 4 is accurate** for C4 itself (presence, host token, counts, supersession, reference). The index's *presence-check line* (G2) is stale and should be corrected in a separate write task, together with the long-standing C12 row (G6).
- No edits were made; no test was executed except `--collect-only`; the evidence remains untouched and byte-stable.

## 5. Commands used (read-only)

```bash
sha256sum phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
stat -c '%y %s %n' phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt
git ls-files phase5-results | wc -l
git status --porcelain phase5-results/c4-codec*
sha256sum tests/test_codec_parity_matrix.py
.venv/bin/python -m pytest -q --collect-only tests/test_codec_parity_matrix.py
grep PRETTY_NAME /etc/os-release
.venv/bin/python -m pytest --version
# manifest cross-check
python3 -c "import json;m=json.load(open('phase5-results/source-snapshot-final-s24/manifest.json'));print([e for e in m['files'] if 'c4-codec' in e['path']])"
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-recheck-s25.md` | created (this report) |