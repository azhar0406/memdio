# P5 C3 — native/Python byte-parity evidence facts (sv, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B / 73 lines
with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c3-evidence-facts-sv-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest run
was replayed read-only with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`, output kept under
`/tmp/opencode/`; cargo and maturin were not invoked.
**Capture:** 2026-12-18T06:08–06:18Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's porcelain status is empty.

**Citations.** `c3f :N` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`; criterion 3 =
`plans/phase5-exit-criteria.md:7`; snapshot = `phase5-results/source-snapshot-final-s24/`; native gate =
`tests/_parity_native.py:224–243`; suite = `tests/test_native_python_byte_parity.py`.

---

## 0. Verdict

**The record is exactly as stated — 5,516 bytes, 73 lines, SHA-256 `7dbc44e7…` — and the run it contains
reproduces precisely: exit 0, 11 passed, 0 skipped, with a six-line output block that is 793 bytes recorded
and 793 bytes live, matching byte-for-byte except a duration string of identical width.** The provenance
header is a faithful copy of the final-snapshot manifest (manifest sha, `manifest.sha256 matches: True`,
snapshot id, identity digest, 1,542 entries / 30,602,759 bytes), the native block checks out to the byte
(`d70bd1e9`, 9,188,200 B, Build ID `142fc95a`, five `NEEDED` libraries, 81 undefined CPython symbols), the
shipped verifier prints `RESULT: PASS`, and all eight build-input hashes match the worktree **and**
`dfdef82`. `output_bytes=793` is exact for the visible span — no off-by-one — and the 11 tests are exactly
the criterion's subject. The real weakness is the HEAD label: the artefact was built and the suite run from
a dirty worktree whose eight build inputs and test module differ from `64fae9b`, and unlike the c12 record
this file discloses none of that.**

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Bytes | **5,516** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **73** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`) |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:52:14.896806238** (0.897 s after its own `07:52:14Z` stamp) |
| Snapshot copies | **absent from both trees and both manifests** — written 62.897 s after the final capture (`07:51:12Z`); the final manifest instead holds the 06:52 twin and the 03:46 file (D2) |
| Shape | 53 header lines (title→commands), separator, 8-line `RUN 1` header, 6-line merged output (`:63–:68`), separator, 3-line summary ending `C3-VERDICT=PASS` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73, `awk END{NR}` 73; LF-terminated |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7…b046ce75`; `git hash-object` reproduces blob `c26f0384…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 07:52:14.897Z |
| K5 It is the final-freeze generation | **VERIFIED** | Three c3 files: this 5,516 B / 73 L at 07:52:14Z (`11 passed in 1.29s`); `c3-native-python-byte-parity-s24.txt` 2,919 B / 30 L at 06:52:39Z (`11 passed in 1.45s`); `c3-native-python-byte-parity.txt` 4,562 B / 71 L at 03:46:03Z with the 1.79.0 pin (`11 passed in 68.27s`). All three record 11 passing tests |
| K6 Snapshot provenance block (`c3f :8–14`) | **VERIFIED exactly** | `manifest.json` sha256 `b3944c7e…dc435808` equals `manifest.sha256`; `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` `faa149c6…f802e88`; contents `entry_count` 1,542, `tracked_count` 527, `untracked_count` 1,014, `venv_binary_count` 1, `total_bytes` 30,602,759; the shipped `verify_snapshot.py` prints `OK … 1542/1542 files, 30602759 bytes`, `RESULT: PASS` |
| K7 Native-extension block (`c3f :16–24`) | **VERIFIED** | Live `.so`: sha256 `d70bd1e9…8bfd6a5`, size **9,188,200**, mtime `07:47:33.473Z`, the quoted ELF/Build ID line `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`; `readelf -d` gives exactly **5** `NEEDED` entries; `nm -D --undefined-only` yields exactly **81** `Py`-matching symbols |
| K8 The eight build-input hashes (`c3f :33–41`) | **VERIFIED 8/8, three revisions** | Recomputed: **8/8** live, **8/8** at `dfdef82`, **0/8** at `64fae9b` (seven differ; `deny.toml` does not exist there) |
| K9 Toolchain and version block (`c3f :30,:42–49`) | **VERIFIED** | Live: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, rustup active `1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`, maturin 1.16.0, pyo3 0.29.3 (`Cargo.lock`), pytest 9.2.0; `python -VV` matches the nested string on `:43` character-for-character |
| K10 Criterion 3's proof command (`c3f :51,:56–58`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. Record: `.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`, `cwd: /home/node/work/memdio`, `env_extra: MEMDIO_PARITY_REQUIRE=1` — same env prefix and module, explicit interpreter instead of the bare launcher |
| K11 The prefix is a hard gate, not a skip (`c3f :52`) | **VERIFIED in code** | `tests/_parity_native.py:224–243` `require_native()`: under a truthy flag every absence path re-raises, and `pytest.skip` is only reachable when the flag is unset |
| K12 Exit 0, 11 passed, 0 skipped (`c3f :61,:67–68`) | **VERIFIED (re-execution)** | Replay with the recorded env: **rc 0**, `11 passed`, `0 skipped`, and the word "skipped" appears nowhere |
| K13 The output block is complete and reproduces (`c3f :63–68`) | **VERIFIED to the byte** | Six lines, 185 / 429 / 0 / 76 / 79 / 18 chars. The 429-character line is the full `pytest_asyncio` paragraph (ending `… Set it to "fixture-scope" to keep the current behavior.`), the blank line before the `warnings.warn(...)` call site is present, and the replay matches lines 1–5 exactly, differing only in the duration (`1.29s` → `1.78s`, both 18 chars) — **793 B recorded, 793 B live** |
| K14 `output_bytes=793` (`c3f :72`) | **VERIFIED arithmetically, exactly** | Bytes of `:63–:68` = **793**; `:63–:69` (adding the blank separator) = 794. No off-by-one, unlike the c2 record's 3,010 |
| K15 `HEAD: 64fae9b` (`c3f :4`) | **VERIFIED as the capture baseline** | `git rev-list --count 64fae9b..dfdef82` = 1 and `dfdef82` is **35 m 52.1 s** after the file's mtime, so `64fae9b` was HEAD at 07:52 |
| K16 Host and OS (`c3f :5–6`) | **VERIFIED exactly** | `uname -a` matches the quoted line character-for-character **including** `Fri Sep  4` (two spaces) and `#38-Ubuntu SMP`; `/etc/os-release` gives `Debian GNU/Linux 12 (bookworm)` |
| K17 The 11 tests are the criterion's subject | **VERIFIED** | `--collect-only` returns 11 node ids and the record's dot line has 11 dots: `test_zlib_stream_c0_c5`, `test_zlib_stream_c6_1mib`, `test_crc32_c0_c6`, `test_rs_blocks_three_way`, `test_ecc_reedsolo_equals_handrolled`, `test_header_surface_c0_c6`, `test_mem3_frame_three_way_text`, `test_mc3m_framing_and_slots`, `test_normalized_signal_three_way`, `test_r1_authority_register_rows_are_live`, `test_r1_pymc_is_never_a_format_authority` — byte parity plus the authority/ECC guards the criterion names |

**Count:** 17 of 17 claims verified, 0 wrong (K6 by manifest parsing plus a verifier run, K7 by
`readelf`/`nm`, K8 by hashing across three revisions, K12/K13 by replaying the recorded command, K17 by
independent collection). Six notes (D1–D6): one Moderate, three Minor, two informational.

## 1. Structure of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (native-required byte parity / authority / ECC, final freeze), repo, branch, `HEAD 64fae9b`, host, true OS, stamp `07:52:14Z` |
| 8–14 | Frozen-snapshot identity: id, manifest sha256, `manifest.sha256 matches: True`, identity digest, contents, self-verification PASS |
| 16–24 | Native build provenance: path, sha, size, mtime, ABI, ELF line, Build ID, five `dt_needed` libs, 81 undefined CPython symbols |
| 25–32 | Build provenance: exact maturin command, working directory, build window `07:47:29Z..07:47:33Z`, build task, raw log, toolchain line, rustup override, `source_matches_build_inputs: True` |
| 33–41 | The eight `build_inputs_sha256` entries |
| 42–49 | Versions: Python with build date, executable, rustc, cargo, rustup, maturin, pytest |
| 50–53 | Commands to run, the `MEMDIO_PARITY_REQUIRE=1` note (missing `.so` fails hard), separator |
| 55–62 | `RUN 1`: command, cwd, `env_extra`, UTC `07:52:13Z`–`07:52:14Z`, exit 0, merged-output preamble |
| 63–68 | The complete merged output: plugin-path warning (185), full paragraph (429), blank, warn call site (76), 11 dots `[100%]` (79), `11 passed in 1.29s` (18) |
| 70–73 | Separator, `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the HEAD label does not cover what was built and run)** | The header pins `HEAD: 64fae9be…` and prints `source_matches_build_inputs: True`. That is true of the **worktree**: all eight inputs hash-match live and at `dfdef82`, but at `64fae9b` they are **0/8** (the committed `rust-toolchain.toml` there says `channel = "1.79.0"`, and `deny.toml` does not exist at that commit), and the cited manifest records `modified_tracked_count: 24`. The suite differs too: `64fae9b:tests/test_native_python_byte_parity.py` is 17,563 B / 439 L and still imports `numpy` and `string`, while the worktree (= `dfdef82`) is 17,529 B / 436 L with those imports removed. So the run used a dirty worktree that is not `64fae9b`, and nothing in the file says so — the c12 record states its dirty worktree on line 3, this one stays silent |
| D2 | Minor (a "frozen snapshot" that cannot contain the file, and points at another c3 record) | Lines 8–14 present the record as part of `source-snapshot-final-s24` (`07:51:12Z`), yet its mtime is `07:52:14.897Z`, **62.897 s later**, and it is absent from both snapshot trees and both manifests. The final manifest does hold c3 evidence — but the **06:52** twin `c3-native-python-byte-parity-s24.txt` (2,919 B, `30b24587`) and the 03:46 file (4,562 B, `e4b223e6`) — so a reader following the citation lands on a different, earlier generation |
| D3 | Minor (two older generations are unmentioned) | The same criterion has three records (4,562 B / 71 L at 03:46:03Z with the 1.79.0 pin and 68.27 s; 2,919 B / 30 L at 06:52:39Z with 1.45 s; this 5,516 B / 73 L at 07:52:14Z with 1.29 s). This file neither names nor supersedes the earlier two, so a reader cannot tell which generation is current without comparing mtimes and hashes |
| D4 | Minor (the index row names the oldest file) | `phase5-results/INDEX.md:13` lists `c3-native-python-byte-parity.txt` (the 03:46 4,562 B generation) as **PRESENT** with "Proper evidence header; must pair with c8 red leg", and indexes neither s24 generation. The c8 pairing note may still stand, but the row's file is not the current evidence |
| D5 | **Informational (positive: byte accounting and transcript fidelity are exact)** | `output_bytes=793` equals the visible output `:63–:68` exactly (`:63–:69` would be 794); the replay regenerates 793 B; only the duration changes, between two 18-character strings; and the 429-character warning line is the full paragraph with its trailing sentence, with the blank line before `warnings.warn(...)` preserved — unlike the c2 record (one blank line counted, D3 there) and the c6 record (paragraph reworded and blank line dropped) |
| D6 | Informational (the runtime figure is record-only) | c3 keeps no raw capture directory of its own; the 1.29 s figure (and the older 1.45 s / 68.27 s) cannot be re-derived from a second artefact. My replay confirms the shape (rc 0, 11 passed, 793 B, 11 dots) at 1.78 s, but not the historical wall-clock value |

None of the notes changes the fact set: the file is byte-exact on size, line count and hash; the run is
criterion 3's command with the native-required env, exit 0, 11 passed, 0 skipped, output complete and
reproducible at 793 B; the snapshot, native-extension and build-input figures it quotes are all true of the
tree it describes; and the 11 tests are precisely the byte-parity, MC3M, ECC and authority guards the
criterion names.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `git branch`, `ls`,
`grep`, `awk`, `sed`, `head`, `tail`, `uname`, `cat`, `readelf`, `nm`, the version commands for rustc,
cargo, rustup, maturin, python and pytest, one read-only replay of the recorded command plus one
`--collect-only` run (both with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), one read-only run of the
shipped `phase5-results/source-snapshot-final-s24/verify_snapshot.py`, and `.venv/bin/python` for manifest
parsing, byte arithmetic and block comparison. Caveats: (a) the worktree is shared and volatile, so HEAD,
status and the untracked count (4,732 at capture) are point-in-time; (b) the record is tracked and clean in
`dfdef82`, so a later edit would appear in `git status`; (c) the three pre-existing tracked modifications
were unchanged before and after and `.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
