# P5 C3 — final-freeze native/Python byte-parity evidence facts (sb, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B / 73
lines with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c4-evidence-facts-sb-s26.md` (the output path
was assigned with the `c4` prefix although the subject is criterion 3; the file name is used verbatim).
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest
command was replayed read-only (bytecode and pytest cache disabled; `.pytest_cache` mtime unchanged,
tracked modifications unchanged).
**Capture:** 2026-12-18T04:52–05:05Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c3 :N` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`; criterion 3 =
`plans/phase5-exit-criteria.md:7`.

---

## 0. Verdict

**The record is exactly as stated — 5,516 bytes, 73 lines, SHA-256 `7dbc44e7…` — and the reported result
reproduces today: `MEMDIO_PARITY_REQUIRE=1` pytest exits 0 with `11 passed`, no skips, and output
byte-for-byte equal to the record except the duration. `output_bytes=793` is exact for both the recorded
and the live block. One Moderate caveat: the 8 build-input hashes match the capture worktree (and
`dfdef82`), not the commit named on line 4.**

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Bytes | **5,516** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` agree) |
| Lines | **73** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`) |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z; path absent at `64fae9b` |
| mtime (UTC) | 2026-12-17 07:52:14.896 |
| Snapshot copies | **none** — absent from both trees and from both manifests (0 entries); mtime is 62.9 s after the 07:51:12Z capture |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | Three independent readings return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73 and `awk END{NR}` 73; LF-terminated |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7dc1d…b046ce75` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `c26f0384…`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82`; mtime 2026-12-17 07:52:14.896Z |
| K5 Record is in no snapshot | **VERIFIED** | Absent from `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree`; **0** manifest entries in either; the manifests' c3 entries are the two older generations (`c3-native-python-byte-parity.txt` 4,562 B and `…-s24.txt` 2,919 B) |
| K6 Snapshot identity block (`c3 :8–14`) | **VERIFIED, verifier included** | `manifest.json` sha256 `b3944c7e104e…dc435808` = `manifest.sha256` file; `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` `faa149c6a9bf…fd802e88`; `contents` 1,542 entries (527 tracked, 1,014 untracked, 1 `venv_binary`), 30,602,759 B; `verify_snapshot.py` → **RESULT: PASS** (rc 0) |
| K7 Native provenance (`c3 :15–31`) | **VERIFIED** | `.so` 9,188,200 B, sha256 `d70bd1e9…`, mtime 07:47:33, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, **81** undefined CPython symbols; build log `c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B); exact build command matches the manifest's `build_provenance` |
| K8 Version block (`c3 :42–49`) | **VERIFIED** | Python 3.11.2; `rustc 1.85.0 (4d91de4e4 2025-02-17)`; `cargo 1.85.0 (d73d2caf9 2024-12-31)`; rustup active `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`; `maturin 1.16.0`; `pytest 9.2.0` — all match live output |
| K9 Eight `build_inputs_sha256` (`c3 :33–41`) | **VERIFIED against the worktree, 0/8 at the named HEAD (see D1)** | Recomputed: **8/8** match the worktree and `dfdef82`; **0/8** match `64fae9b` |
| K10 Command vs criterion 3 | **VERIFIED equivalent, not character-identical** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`. Record `:51`/`:56`: `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` — same env prefix and module, launcher spelled explicitly (D2) |
| K11 "11 passed" reproduces | **VERIFIED (re-execution)** | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_native_python_byte_parity.py` → rc **0**, `11 passed in 2.43s`, **0 skipped**, 11 dots; the timing-normalised output differs from `c3 :63–68` in nothing |
| K12 `output_bytes=793` (`c3 :72`) | **VERIFIED to the byte** | The recorded block is 6 lines = **793 B** including one newline per line; the live replay also produced exactly **793 B** (same warning text, same dot line, 4-character duration in both runs) |
| K13 Suite shape and guard content | **VERIFIED** | `tests/test_native_python_byte_parity.py` has **11** `def test_` bodies at `64fae9b`, `dfdef82`, HEAD and in the worktree; the only change between the first two is a 3-line deletion of unused `import string` and `import numpy`. The 11 include the three that carry criterion 3's "authority/ECC guards" half: `test_ecc_reedsolo_equals_handrolled`, `test_r1_authority_register_rows_are_live`, `test_r1_pymc_is_never_a_format_authority` |
| K14 Timestamps | **VERIFIED** | `UTC start 07:52:13Z`, `end 07:52:14Z`, header stamp `07:52:14Z`, mtime 07:52:14.897Z (+0.897 s); a 1.29 s runtime fits the one-second window |
| K15 The record is not a copy of the c12 raw log (new check — D5) | **VERIFIED as a distinct run** | `phase5-results/c12-raw-final-s24-toolchain-fix/pytest_native.log` is also **793 B** (mtime 07:47:48) and differs from `c3 :63–68` in exactly one token: `11 passed in 1.32s` vs `11 passed in 1.29s`. Equal length is a coincidence of two 4-character durations; the content is a different run at a different time |
| K16 Revision pointers are internally consistent | **VERIFIED** | `c3 :4` `HEAD: 64fae9be…` is byte-identical to the manifest's `repo.base_commit_HEAD`; `git rev-parse dfdef82^1` is the same SHA; `dfdef82` is the commit that adds this path |
| K17 INDEX row 3 is stale (new check — D4) | **VERIFIED** | `phase5-results/INDEX.md:13` names only `c3-native-python-byte-parity.txt` plus `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`; it omits both the 2,919 B s24 record and this 5,516 B final record, and records no exit code |

**Count:** 17 of 17 claims verified (K6/K11 by read-only execution, K9/K13/K15 by hash, diff and run
comparison), 0 partial, 0 wrong. Five notes (D1–D5), one of them Moderate.

## 1. Shape of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title, repo, branch, `HEAD 64fae9b…`, host `uname -a`, `OS: Debian 12`, UTC header stamp |
| 8–14 | Frozen-snapshot identity: path, id, manifest sha256, `manifest.sha256 matches: True`, identity digest, counts, self-verification PASS |
| 15–32 | Native provenance: `.so` path/sha/size/mtime/ABI/ELF/Build ID/`DT_NEEDED`/81 undefined symbols, build command, window, task, raw log, toolchain, rustup override, `source_matches_build_inputs: True` |
| 33–41 | `build_inputs_sha256`: eight files |
| 42–49 | Versions: Python, interpreter, rustc, cargo, rustup, maturin, pytest |
| 50–52 | Commands to run, and the `MEMDIO_PARITY_REQUIRE=1` gate note |
| 54–61 | Rule, `RUN 1`, command, cwd, `env_extra`, UTC start/end, exit code, output label |
| 62–68 | Verbatim merged output: three-line `pytest_asyncio` warning, blank, 11 dots `[100%]`, `11 passed in 1.29s` |
| 70–73 | Rule, `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

Three c3 generations exist: `c3-native-python-byte-parity.txt` (4,562 B, 03:46:03),
`c3-native-python-byte-parity-s24.txt` (2,919 B, 06:52:39) and this final record (5,516 B, 07:52:14).

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the HEAD on line 4 is the base commit, not the built source)** | All eight `build_inputs_sha256` fail at `64fae9b` (**0/8**) and pass at `dfdef82`/worktree (**8/8**); the manifest records **24** modified tracked files at capture. At `64fae9b` the toolchain pins 1.79.0 and `Cargo.toml` requests pyo3 0.26 (record: 1.85.0 / 0.29.3), and even the executed test file differs (`a091def8` vs `ad877012`, 3 lines of unused imports removed). The record has no dirty-state paragraph, so a reader who checks out the named commit cannot reproduce the run and every listed hash mismatches |
| D2 | Minor (command spelling) | Criterion 3 uses bare `pytest`; the record uses `.venv/bin/python -m pytest`. Same interpreter (`.venv/bin/python` is 3.11.2) and same env prefix, but an exact-string check against the criterion fails |
| D3 | Minor (test file not in `build_inputs`) | `build_inputs_sha256` covers only the native build; the suite that produced the 11 results is not hashed, although it is tracked and pinned in the final snapshot (`17,529 B`, sha256 `1b7c3a75a8…`, matching live). Pinning it would have cost nothing and would have made the dirty-worktree provenance explicit |
| D4 | Minor (index stale) | `INDEX.md:13` names only the 03:46 generation and `ci/<run-id>` logs, says "must pair with c8 red leg", and records neither the exit code nor either later record. The row is not wrong about the file it names, but it is not a usable pointer to this evidence |
| D5 | Informational (freeze boundary and a byte-length coincidence) | The FINAL FREEZE record is written 62.9 s after the snapshot capture and therefore lies in no tree and in no manifest (0 entries). Separately, its output block and the c12 raw log are both exactly 793 B; the contents differ only in `1.29s` vs `1.32s`, so the equal length is a coincidence of two 4-character durations, not evidence that the record was copied from that log |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its snapshot and native provenance blocks verify live (verifier PASS, 81 undefined symbols, 8/8
worktree inputs); `output_bytes=793` is exact for both the recorded and the live output; the suite has 11
tests including the three authority/ECC guards; and the recorded result reproduces read-only with rc 0,
11 passed and 0 skipped.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git rev-parse`,
`git show`, `git hash-object`, `git diff --stat`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`,
`sed`, `uname`, `cat /etc/os-release`, `.venv/bin/python -VV`, `rustc --version`, `cargo --version`,
`maturin --version`, `pytest --version`, one read-only replay of the recorded pytest command
(`PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`; stdout to `/tmp/opencode/`), one read-only run of
`source-snapshot-final-s24/verify_snapshot.py`, and `python3` / `.venv/bin/python` for manifest parsing,
hash recomputation across revisions, block byte arithmetic and output diffing. Caveats: (a) the worktree
is shared and volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is tracked
and clean, so any later edit would appear in `git status`; (c) `.pytest_cache` was not touched (mtime
2026-12-16 18:17:44) and the three pre-existing tracked modifications were unchanged.
