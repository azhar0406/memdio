# P5 C5 — determinism evidence facts (sd, s26)

**Task:** verify live that `phase5-results/c5-codec-determinism-s24.txt` is 858 B / 19 lines with SHA-256
prefix `9e2b1353`; write `plans/work-p5-c5-evidence-facts-sd-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest
command was replayed read-only with bytecode and pytest caching disabled (`.pytest_cache` mtime unchanged,
the three pre-existing tracked modifications unchanged before and after).
**Capture:** 2026-12-18T05:03–05:08Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c5 :N` = `phase5-results/c5-codec-determinism-s24.txt`; criterion 5 =
`plans/phase5-exit-criteria.md:9`.

---

## 0. Verdict

**The record is exactly as stated — 858 bytes, 19 lines, SHA-256 `9e2b1353…` — and the reported result
reproduces today: `MEMDIO_PARITY_REQUIRE=1` pytest exits 0 with `4 passed`, no skips and no failures, and
the recorded output block is byte-identical to live stdout apart from the duration (98 B both sides). Its
`HEAD=64fae9b` line was the true HEAD at run time, its manifest digest is real, and the file is covered by
the final snapshot. Caveats: the block is stdout-only (a 694 B stderr deprecation warning is omitted), the
cited snapshot predates the run by 2 h 16 m, and no build inputs are pinned.**

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Bytes | **858** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and the final-snapshot copy agree) |
| Lines | **19** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (prefix `9e2b1353`) |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit); absent at `64fae9b` |
| mtime (UTC) | 2026-12-17 06:50:58.906 |
| Snapshot copies | final tree **present**, sha `9e2b1353…`, **1** final-manifest entry (858 B); s24 tree **absent**, 0 entries — the s24 capture was 04:34:00Z, 2 h 16 m before the file |
| Format | `key=value` lines plus a fenced output block — not the `#`-header template of c2/c3/c12 |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 858 B | **VERIFIED** | Four independent readings return 858, including the final-snapshot tree copy |
| K2 19 lines | **VERIFIED** | `wc -l` 19 and `awk END{NR}` 19; LF-terminated |
| K3 SHA-256 starts `9e2b1353` | **VERIFIED** | Full digest `9e2b13531429…82c17a41` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `45398588…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82`; mtime 2026-12-17 06:50:58.906Z |
| K5 Snapshot placement | **VERIFIED** | Final tree contains the file with sha `9e2b1353…` and the final manifest holds **1** entry for this path (858 B, `9e2b1353`, untracked at capture); the s24 tree and manifest hold **0**, correct because the s24 capture (`p5-stable-s24-20261217T043400Z-07a76158`, 691 entries, 18,850,739 B) predates the run |
| K6 Command (`c5 :1`) vs criterion 5 | **VERIFIED equivalent, not character-identical** | Record: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`; criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`. Same env prefix and the same single module; only the launcher is spelled explicitly, so an exact-string comparison against the criterion returns False |
| K7 Timing (`c5 :3–4`) | **VERIFIED** | `utc_start=2026-12-17T06:50:49Z`, `utc_end=06:50:52Z` — a 3 s window that contains the recorded `2.42s`; the file's mtime is 06:50:58.906Z, 6.9 s after `utc_end` |
| K8 `HEAD=64fae9be…` (`c5 :5`) | **VERIFIED, and accurate for the run time** | At 06:50 the branch really was at `64fae9b` (authored 2026-12-16 13:25:25Z). The "wip(s24)" commit `dfdef82` that would commit this file was created 2026-12-17 08:28:07Z, 97 minutes later, and `git rev-list --count 64fae9b..dfdef82` is 1 with `dfdef82^1 = 64fae9b`. So the HEAD line is not the base-commit mislabel seen in the c2/c3 final records |
| K9 Snapshot pin (`c5 :6–7`) | **VERIFIED** | `phase5-results/source-snapshot-s24/manifest.json` sha256 is exactly **`dbaf5a1d4f64…db1a5cd91`**, equal to line 7 and to the snapshot's own `manifest.sha256` file; the manifest's `snapshot_id` is `p5-stable-s24-20261217T043400Z-07a76158`, `captured_at_utc` 2026-12-17T04:34:00Z, contents 691 entries (527 tracked, 163 untracked, 1 venv binary), 18,850,739 B, `repo.base_commit_HEAD` `64fae9be…` — the same SHA as the record's HEAD line |
| K10 Host and kernel (`c5 :8–9`) | **VERIFIED** | `host=a7yr9xquq7` and the recorded `uname` string (`Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64`) match the live kernel string; the host is the evidence host, quoted only as recorded data |
| K11 Version triple (`c5 :10–12`) | **VERIFIED exactly** | Live `.venv/bin/python` → `Python 3.11.2`; `pytest 9.2.0`; `platform.platform()` → `Linux-7.0.0-38-generic-x86_64-with-glibc2.36` (glibc 2.36) — character-identical to the record's three fields |
| K12 `exit_code=0` and `skip_or_failure_check=PASS` (`c5 :18–19`) | **VERIFIED (re-execution)** | Replay of the recorded command: rc **0**, `4 passed in 5.42s`, **0 skipped**, **0 failed**, 4 dots — exactly `4 passed, 0 skipped, 0 failed` |
| K13 Output block (`c5 :15–16`) | **VERIFIED to the byte, as stdout** | Recorded block = 79 + 1 + 17 + 1 = **98 B**; live stdout for the same command = **98 B**; line 1 (`....` padded to `[100%]`, 79 chars) is character-identical and line 2 is identical after normalising the duration (`2.42s` vs `5.42s`). The stderr stream (694 B) is not in the block — see D1 |
| K14 Suite covers criterion 5's two conjuncts | **VERIFIED** | `tests/test_codec_determinism.py` has **4** `def test_` bodies at `64fae9b`, `dfdef82`, HEAD and in the worktree: `test_ecc_reedsolo_equals_handrolled`, `test_codec_fresh_processes_have_identical_sha256` (two real `subprocess.run` fresh processes per payload, R6), `test_bench_ordering_matches_h1_goldens` (`derive_seed` / `shuffle_cells` / `codec_order` against the H1 golden book), `test_native_ecc_matches_both_python_implementations` |
| K15 Goldens are present and pinned | **VERIFIED** | `GOLDENS_PATH` is `tests/parity_vectors/codec_vectors.json` (**2,272,381 B**, sha256 `16a46764…`), read fail-closed (the suite fails rather than skips when it is absent), present in the final snapshot tree and in the final manifest with the same sha as live; the suite contains **0** tolerance tokens (`pytest.approx`, `isclose`, `allclose`, `1e-`) |
| K16 Native is hard-required, not skippable | **VERIFIED** | `_native_module()` calls `require_native()` (`tests/_parity_native.py:224`), whose docstring states a required-but-absent extension raises and never skips; the same vocabulary is what `MEMDIO_PARITY_REQUIRE=1` sets |
| K17 INDEX row 5 is stale (new check — D4) | **VERIFIED** | `phase5-results/INDEX.md:15` describes 16 files `c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` as **PENDING**, naming neither this record nor any pass; only one c5 file exists under `phase5-results/` |

**Count:** 17 of 17 claims verified (K12/K13 by read-only re-execution and byte comparison, K5/K9/K15 by
manifest inspection, K8 by commit-time arithmetic), 0 partial, 0 wrong. Five notes (D1–D5), none of them
touching the size, line count, hash, command, host, versions, exit code or output block.

## 1. Shape of the record (19 lines)

| Lines | Content |
|---|---|
| 1–2 | `command=` the exact invocation; `cwd=/home/node/work/memdio` |
| 3–4 | `utc_start=2026-12-17T06:50:49Z`, `utc_end=2026-12-17T06:50:52Z` |
| 5 | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 6–7 | `snapshot_manifest=` s24 path; `snapshot_manifest_sha256=dbaf5a1d…481a5cd91` |
| 8–9 | `host=a7yr9xquq7`; `uname=` full kernel string |
| 10–12 | `python_version=Python 3.11.2`; `pytest_version=pytest 9.2.0`; `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| 13 | blank |
| 14, 17 | `--- full pytest output ---` and `--- end pytest output ---` fences |
| 15–16 | The 4-dot progress line `[100%]` and `4 passed in 2.42s` |
| 18–19 | `exit_code=0`; `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

The record carries no `output_bytes` field, no toolchain or build-provenance block and no
`build_inputs_sha256` — a materially lighter template than the c2/c3/c12 records (D3).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor ("full pytest output" is stdout only) | The fence says *full*, but the command also writes a 694 B stderr stream — `pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset`, its three-line explanation and `warnings.warn(...)` — which the record omits. The recorded 2-line block is a faithful *stdout* capture (98 B both sides) and the omission does not affect `4 passed`, but the same-day c3 record merges that warning in, so the two records use different capture conventions without saying so |
| D2 | Minor (the cited snapshot predates the run and nothing pins the run state) | The record pins `source-snapshot-s24` (04:34:00Z) while the run is at 06:50:49Z; the pinned manifest therefore describes neither the record's own bytes (they are only in the *final* snapshot, 07:51:12Z) nor the worktree that ran. No `build_inputs_sha256` and no suite hash are given, and the executed suite did change after the named commit (`tests/test_codec_determinism.py` blob `09b29e23`, 7,683 B at `64fae9b` → `5c4c1eb6`, 7,668 B at `dfdef82`/HEAD/worktree; the delta is the single unused `import hashlib` line). Inert for these 4 tests, but the exact bytes executed are unpinned |
| D3 | Minor (template differs from the heavier records) | This is a `key=value` record with an exit-code field, whereas c2/c3/c12 use a `#` header with snapshot identity, toolchain versions, build provenance and an `output_bytes=` field. Nothing is wrong, but cross-record byte arithmetic (as done for c2/c3) has no analogue here, and two conventions serve the same "final evidence" purpose |
| D4 | Minor (index row stale) | `INDEX.md:15` records criterion 5 as **PENDING** and describes a 16-file matrix (`USE_RUST{0,1}` × four Python minors × two OSes). Only `c5-codec-determinism-s24.txt` exists under `phase5-results/`, the live run passes, and the row names neither the file nor any exit code |
| D5 | Informational (runtime is not reproducible within a factor of two) | Recorded `4 passed in 2.42s`; read-only replays today produced `4.77s`, `5.24s` and `5.42s` (the suite spawns fresh interpreters per payload, so wall time tracks machine load). The record's own 3 s start/end window comfortably contains 2.42 s; the numeric duration should not be treated as reproducible |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its command is criterion 5's invocation with an explicit launcher; its `HEAD` line is the real HEAD
at run time; its manifest digest, snapshot id, host, kernel, Python, pytest and platform strings all match
live; the suite's 4 tests cover "fresh-process hashes and seed/order goldens" with a fail-closed golden
file; and the recorded `4 passed`, 0 skipped, exit 0 reproduce read-only with a stdout block that is
byte-identical apart from the duration.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git rev-parse`,
`git rev-list`, `git show`, `git hash-object`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`, `sed`,
`uname`, `.venv/bin/python -VV`, `platform.platform()`, `pytest --version`, one read-only replay of the
recorded pytest command with stdout and stderr captured separately under `/tmp/opencode/`
(`PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`), and `python3` / `.venv/bin/python` for manifest
parsing, hash recomputation, block byte arithmetic and output comparison. Caveats: (a) the worktree is
shared and volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is tracked and
clean in `dfdef82`, so any later edit would appear in `git status`; (c) `.pytest_cache` was not touched
(mtime 2026-12-16 18:17:44) and the three pre-existing tracked modifications were unchanged.
