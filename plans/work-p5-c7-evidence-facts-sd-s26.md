# P5 C7 — opt-out leg evidence facts (sd, s26)

**Task:** verify live that `phase5-results/c7-optout-leg-s24.txt` is 1,256 B / 16 lines with SHA-256
prefix `7cf06505`; write `plans/work-p5-c7-evidence-facts-sd-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest
command was replayed read-only three times (flag `0`, flag unset, flag `1`) with bytecode and pytest
caching disabled, so `.pytest_cache` mtime and the three pre-existing tracked modifications were unchanged.
**Capture:** 2026-12-18T05:05–05:12Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c7 :N` = `phase5-results/c7-optout-leg-s24.txt`; criterion 7 =
`plans/phase5-exit-criteria.md:11`.

---

## 0. Verdict

**The record is exactly as stated — 1,256 bytes, 16 lines, SHA-256 `7cf06505…` — and it is a faithful,
complete capture: merged stdout+stderr (the `pytest_asyncio` warning included), 16 dots, `16 passed in
14.72s`, exit 0. Every field (host, versions, HEAD, manifest digest, timestamp) verifies live and the run
reproduces at 16 passed, rc 0. One Moderate caveat belongs to the criterion rather than to the record's
honesty: `MEMDIO_USE_RUST` is inert for both modules in the command, so this "opt-out leg" passes
identically with the flag set to 0, unset or 1, and the loader fallback contract it is meant to prove is
exercised only by other suites.**

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | **1,256** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and the final-snapshot copy agree) |
| Lines | **16** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`) |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit); absent at `64fae9b` |
| mtime (UTC) | 2026-12-17 06:51:55.298 |
| Snapshot copies | final tree **present**, sha `7cf06505…`, **1** final-manifest entry (1,256 B); s24 tree **absent**, 0 entries (s24 capture was 04:34:00Z) |
| Format | Six `Key: value` header lines, a `---` fence, then the merged pytest output and `Exit Code: 0` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,256 B | **VERIFIED** | Four independent readings return 1,256, including the final-snapshot tree copy |
| K2 16 lines | **VERIFIED** | `wc -l` 16 and `awk END{NR}` 16; LF-terminated |
| K3 SHA-256 starts `7cf06505` | **VERIFIED** | Full digest `7cf06505…f63ca58` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `55287bf8…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82`; mtime 2026-12-17 06:51:55.298Z |
| K5 Snapshot placement | **VERIFIED** | Final tree contains the file with sha `7cf06505…` and the final manifest holds **1** entry for this path (1,256 B); the s24 tree and manifest hold **0**, correct because the s24 snapshot (`p5-stable-s24-20261217T043400Z-07a76158`, captured 04:34:00Z, 691 entries, 18,850,739 B) predates the 06:51 run |
| K6 Command (`c7 :1`) vs criterion 7 | **VERIFIED equivalent, not character-identical** | Criterion: `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`. Record: the same env prefix and the same two modules with the launcher spelled `.venv/bin/python -m pytest`. `scripts/phase5_verify.sh` gate 7 runs the identical command through `$PY`, so the record matches the project's own verifier |
| K7 Host line (`c7 :3`) | **VERIFIED** | Live `uname -a` is byte-identical (`Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux`); the host is the evidence host, quoted only as recorded data |
| K8 Versions line (`c7 :2`) | **VERIFIED** | Live `.venv/bin/python` → `Python 3.11.2`; `pytest 9.2.0` |
| K9 Timestamp (`c7 :4`) and mtime | **VERIFIED** | `Thu Dec 17 06:51:07 UTC 2026` is a correct weekday/date; the file was written **48.3 s** later (mtime 06:51:55.298Z) |
| K10 HEAD line (`c7 :5`) | **VERIFIED, and accurate for the run time** | `64fae9b` was the branch head at 06:51 (authored 2026-12-16 13:25:25Z); `dfdef82`, which commits this file, dates from 08:28:07Z and `git rev-list --count 64fae9b..dfdef82` is 1 with `dfdef82^1 = 64fae9b`. So the HEAD line is not the base-commit mislabel seen in the c2/c3 final records |
| K11 Manifest digest (`c7 :6`) | **VERIFIED** | `phase5-results/source-snapshot-s24/manifest.json` sha256 is exactly `dbaf5a1d4f64…db1a5cd91`, matching line 6 and the snapshot's own `manifest.sha256`; the manifest's base commit `64fae9be…` matches the HEAD line |
| K12 Output block (`c7 :9–14`) is complete | **VERIFIED to the byte** | Six lines = **794 B**; the live merged stdout+stderr of the same command is also **794 B** and all six lines match after normalising the duration. Unlike the c5 record, this one **includes** the `pytest_asyncio` deprecation warning (its two text lines, the blank line and `  warnings.warn(...)`), so the capture is stdout+stderr, not stdout only |
| K13 Result line (`c7 :14`) | **VERIFIED (re-execution)** | Replay with `MEMDIO_USE_RUST=0`: rc **0**, `16 passed in 15.12s`, 16 dots, 0 skipped, 0 failed; the suite split is 12 tests in `test_codec_parity_matrix.py` plus 4 in `test_codec_determinism.py` = **16** |
| K14 Exit code (`c7 :16`) | **VERIFIED** | `Exit Code: 0` matches the replay's rc 0 in all three flag states |
| K15 The flag does not change this run (key finding — D1) | **VERIFIED by experiment** | With `MEMDIO_USE_RUST=0`, unset and `=1` the command yields `16 passed` each time and byte-identical output after duration normalisation (`15.12s` / `14.13s` / `13.88s`). Neither test module references the variable (**0 occurrences**), `memdio_rs/__init__.py` is a 382-line pure-Python module that imports neither `_loader` nor `memdio_rs_native`, and `memdio_rs._loader` is **not** in `sys.modules` after `require_native()`; only `memdio_rs/_loader.py:24` reads it in code. With `MEMDIO_USE_RUST=0` the gate still returns the native module `memdio_rs_native` |
| K16 INDEX row 7 is stale (new check — D4) | **VERIFIED** | `phase5-results/INDEX.md:17` records criterion 7 as **PENDING** for 8 files `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`; none of those exists, the single delivered file is not named, and the row's note only says "Cross-reference to c4/c5 USE_RUST=0 cells" |

**Count:** 16 of 16 claims verified (K13/K15 by read-only re-execution in three flag states, K12 by byte
comparison against the live merged stream, K5/K11 by manifest inspection), 0 partial, 0 wrong. Five notes
(D1–D5), one Moderate; the Moderate one concerns what the criterion proves, not whether the file tells the
truth about what happened.

## 1. Shape of the record (16 lines)

| Lines | Content |
|---|---|
| 1 | `Command:` the exact `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q …` invocation |
| 2 | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3 | `Host:` full `uname` string |
| 4 | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5 | `HEAD: 64fae9b` |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d…481a5cd91` |
| 7 | blank |
| 8, 15 | `---` fences around the captured output |
| 9–12 | The `pytest_asyncio` deprecation warning: two wrapped text lines, a blank line, `  warnings.warn(...)` |
| 13 | `................` padded to `[100%]` |
| 14 | `16 passed in 14.72s` |
| 16 | `Exit Code: 0` |

There is no `output_bytes` field, no per-file pass split, no branch line and no build provenance (D2/D3).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the "opt-out leg" does not exercise the opt-out)** | Criterion 7 asks that the opt-out/fallback leg preserve parity, and its proof sets `MEMDIO_USE_RUST=0` while running the matrix and determinism suites. Those suites never consult the variable: 0 occurrences in either file, `memdio_rs` is the pure-Python implementation (no native import, no `_loader`), and `memdio_rs._loader` is never imported by them, so the three flag states produce identical results (K15). The parity these tests assert is native-versus-pure-Python comparison inside one process, not a switched backend. The real opt-out contract is covered elsewhere — `tests/test_loader_pipeline_parity.py` (12 tests, isolated subprocess per documented `MEMDIO_USE_RUST` value, framed-byte equality between backends) and `tests/test_rust_loader_optin.py` (7 tests) — and neither file is in criterion 7's command. The record is accurate about the run; what needs strengthening is the criterion (add the loader suites to the gate, or state plainly that this leg is a parity rerun with the flag present) |
| D2 | Minor (no byte/exit accounting and a snapshot older than the run) | The record states no `output_bytes`, no per-file counts and no step timings, so the only arithmetic a reviewer can do is the total size; the cited manifest is the 04:34 snapshot, 2 h 17 m before the 06:51 run, so it pins a source tree that cannot contain the record or the run state |
| D3 | Minor (abbreviated revision and no branch line) | `HEAD: 64fae9b` is a 7-character abbreviation, unique today but weaker than the full 40-character SHA used by c2/c3/c12; there is no branch line, so a reader cannot tell the branch from the record alone |
| D4 | Minor (index row stale) | `INDEX.md:17` still calls criterion 7 **PENDING** for an eight-file `USE_RUST0-py3{11..14}-{ubuntu,macos}` matrix; the delivered single file is unnamed and no exit code is recorded |
| D5 | Informational (durations and cache) | Recorded `14.72s`; replays gave `15.12s` (flag 0), `14.13s` (unset) and `13.88s` (flag 1), so the duration is load-dependent, not a contract. The recorded command would also have written the project `.pytest_cache` when it ran; the replays here used `-p no:cacheprovider`, which left the cache mtime at 2026-12-16 18:17:44 |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its command is criterion 7's invocation with an explicit launcher (and matches the project verifier's
gate 7); its host, versions, timestamp, HEAD and manifest digest all verify live; the captured block is a
complete merged stdout+stderr capture that reproduces byte-for-byte apart from the duration; and
`16 passed`, exit 0 reproduce read-only.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git rev-parse`,
`git rev-list`, `git show`, `git hash-object`, `git log`, `git status`, `git grep`, `ls`, `grep`, `awk`,
`od`, `sed`, `uname`, `cat /etc/os-release`, `.venv/bin/python -VV`, `pytest --version`, three read-only
replays of the recorded pytest command (`MEMDIO_USE_RUST` = `0`, unset, `1`; `PYTHONDONTWRITEBYTECODE=1`,
`-p no:cacheprovider`; output under `/tmp/opencode/`), one read-only `require_native()` probe under
`MEMDIO_USE_RUST=0`, and `python3` / `.venv/bin/python` for manifest parsing, hash recomputation, block
byte arithmetic and time arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and
untracked counts are point-in-time; (b) the record is tracked and clean in `dfdef82`; (c) `.pytest_cache`
was not touched and the three pre-existing tracked modifications were unchanged before and after.
