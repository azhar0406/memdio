# P5 C3 — native/Python byte-parity evidence facts (sh, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B / 73 lines
with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c3-evidence-facts-sh-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest run
and the shipped snapshot verifier were replayed read-only with bytecode and pytest caching disabled, so
`.pytest_cache` and the three pre-existing tracked modifications were unchanged before and after.
**Capture:** 2026-12-18T05:21–05:31Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c3f :N` = the final record; criterion 3 = `plans/phase5-exit-criteria.md:7`; snapshot
verifier = `phase5-results/source-snapshot-final-s24/verify_snapshot.py`.

---

## 0. Verdict

**The record is exactly as stated — 5,516 bytes, 73 lines, SHA-256 `7dbc44e7…` — and virtually every
header claim checks out: the final-snapshot identity block, the native artefact's sha/size/BuildID/DT_NEEDED
and 81 undefined CPython symbols, the toolchain string, and the run's own block are all reproducible
(merged output is 793 B, `11 passed`, exit 0, 0 skipped, and I reproduced the snapshot's `RESULT: PASS`
with the shipped verifier: 1542/1542 files, 30,602,759 bytes). Two structural caveats stand out. First, the
record postdates the snapshot it invokes by 62.9 s, so it appears in **no** snapshot tree and the manifest it
cites cannot contain its own bytes. Second, its `HEAD: 64fae9b` cannot reproduce its own build inputs: all
eight `build_inputs_sha256` entries match the **worktree** 8/8 but **0/8** at `64fae9b`, and no
dirty-worktree disclosure appears anywhere in the file.**

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Bytes | **5,516** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` all agree) |
| Lines | **73** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`) |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:52:14.896806238** |
| Snapshot copies | **none** — absent from the s24 tree, the final tree, and both manifests (0 entries); written **62.9 s** after the final capture (07:51:12Z) |
| Sibling generations | `c3-native-python-byte-parity.txt` (4,562 B / 71 L / `e4b223e6`, 03:46) and `c3-native-python-byte-parity-s24.txt` (2,919 B / 30 L / `30b24587`, 06:52); the final record mentions neither |
| Format | 53 `#` header lines, two `====` rules, a RUN block with merged output, and a two-line VERIFY SUMMARY |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s` all return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73 and `awk END{NR}` 73; LF-terminated (53 comment + 2 rule + 2 blank + 16 body) |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7…b046ce75` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `c26f0384…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-17 07:52:14.896806238 |
| K5 Snapshot placement | **VERIFIED as "absent everywhere"** | Not in `source-snapshot-s24/tree`, not in `source-snapshot-final-s24/tree`, and **0 entries** in either manifest. Cause: mtime is 62.9 s after the final capture (`p5-final-s24-…`, 07:51:12Z), so the record cannot be inside the snapshot it cites (D2) |
| K6 HEAD / branch / host lines (`:2–:6`) | **VERIFIED** | Branch `phase5-parity` is live; `64fae9be…` was the real head at 07:52 (`dfdef82` is the single later commit, 08:28:07Z, i.e. 35 m 53 s after); `uname` and `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` match live |
| K7 Snapshot identity block (`:8–:14`) | **VERIFIED, independently reproduced** | `snapshot_id` is `p5-final-s24-20261217T075112Z-faa149c6`; manifest sha256 is `b3944c7e…435808`; `manifest.sha256` holds the same digest; `identity_digest` is `faa149c6…802e88`; contents are 1542 entries (527 tracked, 1014 untracked, 1 native .so) totalling 30,602,759 B. Running the shipped `verify_snapshot.py` prints exactly **`RESULT: PASS`**, `1542/1542 files, 30602759 bytes` |
| K8 The entry arithmetic closes | **VERIFIED** | Tree holds 1541 files / 21,414,559 B; plus the native `.so` at 9,188,200 B gives **1542 entries / 30,602,759 B** — exactly line 13 |
| K9 Native artefact (`:16–:22`) | **VERIFIED** | Live `.so` sha256 `d70bd1e9…e8bfd6a5`, size **9,188,200**, mtime **07:47:33.473**; `file` output is byte-identical to line 21 (`BuildID[sha1]=142fc95a3dfc…`, "with debug_info, not stripped"); `readelf -n` gives the same Build ID; `EXT_SUFFIX` is `.cpython-311-x86_64-linux-gnu.so` |
| K10 DT_NEEDED and symbol counts (`:23–:24`) | **VERIFIED** | `readelf -d` lists libz.so.1, libgcc_s.so.1, libm.so.6, libc.so.6, ld-linux-x86-64.so.2 (line 23 ends correctly at the fifth entry; it is 373 characters, not truncated); `nm -D --undefined-only \| grep -c Py` = **81**, matching line 24 |
| K11 Build provenance (`:25–:31`) | **VERIFIED** | Cargo `crate-type = ["cdylib", "rlib"]` supports the "cdylib" wording; the cited `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B, mtime 07:47:33) and shows `Found CPython 3.11`, `Found pyo3 bindings`, the wheel and `Installed memdio-rs-0.1.0`; `maturin 1.16.0`, `rustc`/`cargo 1.85.0` and the rustup override `1.85.0-… (overridden by '…/memdio-rs/rust-toolchain.toml')` all match live |
| K12 `source_matches_build_inputs: True` and the 8 hashes (`:32–:41`) | **VERIFIED for the worktree, WRONG as an implication of line 4** | All eight hashes match the worktree **8/8** and `64fae9b` **0/8** (`deny.toml` does not exist at that revision; the other seven differ). So the flag is true of the dirty worktree that was built, not of the HEAD named four lines above (D1) |
| K13 Versions block (`:43–:49`) | **VERIFIED** | Live Python 3.11.2 (`.venv/bin/python`), pytest 9.2.0, rustc/cargo 1.85.0, maturin 1.16.0, active toolchain `1.85.0-…` — every string matches |
| K14 Command (`:51`) vs criterion 3 | **VERIFIED equivalent, not character-identical** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py`; record: the same env prefix and module with `.venv/bin/python -m` in front. RUN 1 (`:56`) drops the env prefix but `:58` records `env_extra: MEMDIO_PARITY_REQUIRE=1` and the native-required gate |
| K15 Output block (`:63–:68`) and `output_bytes=793` (`:72`) | **VERIFIED to the byte** | Recorded block = **793 B**; a live merged stdout+stderr replay is also **793 B**; lines 1–5 are character-identical (185 / 429 / 0 / 76 / 79) and line 6 differs only in the duration (`1.29s` recorded vs `3.00s` live — both 18 characters, which is why the byte count is stable) |
| K16 `11 passed`, exit 0, 0 skipped (`:61`, `:67–:68`) | **VERIFIED (re-execution)** | Replay rc **0**, `11 passed`, 11 dots, zero skips; `--collect-only -q` returns **11** node ids and the suite's `def test_` count is 11 |
| K17 The suite covers criterion 3's two halves | **VERIFIED** | Byte-parity tests: `test_zlib_stream_c0_c5`, `test_zlib_stream_c6_1mib`, `test_crc32_c0_c6`, `test_rs_blocks_three_way`, `test_ecc_reedsolo_equals_handrolled`, `test_header_surface_c0_c6`, `test_mem3_frame_three_way_text`, `test_mc3m_framing_and_slots`, `test_normalized_signal_three_way`. Authority/ECC guards: `test_r1_authority_register_rows_are_live` (requires live S1–S6 rows in the register files) and `test_r1_pymc_is_never_a_format_authority` |
| K18 `C3-VERDICT=PASS` (`:73`) | **VERIFIED** | Consistent with the reproduced run, the verified native artefact and the passing snapshot self-verification |

**Count:** 18 of 18 claims verified, 0 wrong (K7/K8 reproduced with the shipped verifier, K12 by hashing the
eight inputs against the worktree and `64fae9b`, K15/K16 by read-only re-execution). Six notes (D1–D6); one
Moderate (D1), the rest Minor or informational.

## 1. Shape of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (FINAL FREEZE s24), repo, branch, `HEAD: 64fae9b…`, host `uname`, Debian OS, header capture stamp 07:52:14Z |
| 8–14 | Frozen-snapshot block: path, `snapshot_id`, manifest sha256, "manifest.sha256 matches: True", `identity_digest`, entries 1542 (527/1014/1), total_bytes 30,602,759, self-verification PASS |
| 15–32 | Native extension and build provenance: path, sha256, size, mtime, ABI/EXT_SUFFIX, `file` description, Build ID, DT_NEEDED, 81 undefined CPython symbols, exact build command, working directory, build window 07:47:29–07:47:33, task id, raw log path, toolchain pin, rustup override, `source_matches_build_inputs: True` |
| 33–41 | The eight `build_inputs_sha256` entries (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-toolchain.toml, src/dsp.rs, src/lib.rs, src/multichannel.rs) |
| 42–52 | Versions block and the command to run, with the `MEMDIO_PARITY_REQUIRE=1` gate note |
| 53–54 | `#` and a `====` rule |
| 55–69 | RUN 1: command, cwd, env, UTC start 07:52:13Z, UTC end 07:52:14Z, exit code 0, merged output (6 lines: the deprecation warning, blank, `warnings.warn`, 11 dots, `11 passed in 1.29s`) |
| 70–73 | `====` rule, VERIFY SUMMARY (`output_bytes=793`) and `C3-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (HEAD and build inputs are not co-reproducible, and the dirty worktree is not disclosed)** | Line 4 pins `HEAD: 64fae9b`, and line 32 asserts `source_matches_build_inputs: True` over the eight hashes on `:33–:41`. Those hashes match the **worktree** 8/8 and `64fae9b` **0/8** — `deny.toml` does not exist at that revision, and `Cargo.toml`, `Cargo.lock`, `build.rs`, `rust-toolchain.toml`, `dsp.rs`, `lib.rs` and `multichannel.rs` all differ (the s24 toolchain/pyo3/parity changes). The record nowhere says "worktree" or "dirty" (`grep -ci "dirty\|modified\|worktree"` = 0), while the snapshot it cites records `modified_tracked_count: 24`. A reader who checks out `64fae9b` cannot rebuild this artefact; a reader who uses the snapshot can, and the eight hashes make the check possible — so the defect is disclosure, not fabrication |
| D2 | Minor (the record postdates the snapshot it invokes) | The final capture is 07:51:12Z and the file's mtime is 07:52:14.897 — 62.9 s later — so the record is in neither snapshot tree nor either manifest, and the snapshot it cites structurally cannot attest its own bytes. This is the same shape as the c2 record; unlike c2, the cited snapshot here *does* pin the sources that produced the artefact, which is what the block is for |
| D3 | Minor (generation history incomplete) | Two earlier same-family records survive — `c3-native-python-byte-parity.txt` (4,562 B / 71 L / `e4b223e6`, mtime 03:46) and `c3-native-python-byte-parity-s24.txt` (2,919 B / 30 L / `30b24587`, mtime 06:52) — and the final file never names them, so a reader cannot reconstruct the supersession chain from the record alone |
| D4 | Minor (index row points at the wrong generation and a non-existent path) | `INDEX.md:13` lists criterion 3 as `c3-native-python-byte-parity.txt` (the **old** 4,562 B file) plus `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`, a CI path that does not exist in this repo; the 5,516 B final record is not named at all, and "must pair with c8 red leg" is a cross-reference, not a verdict |
| D5 | Informational (build window and duration) | The build window `:27` is 07:47:29Z..07:47:33Z; only its end is independently observable (`.so` mtime 07:47:33.473, log mtime 07:47:33), and the raw log carries no timestamps — it does show `Blocking waiting for file lock on package cache`, i.e. concurrent cargo use. The recorded duration (1.29 s) is not reproducible (replay 3.00 s) but, because both strings are 18 characters, `output_bytes=793` stays exact either way |
| D6 | **Positive, not a defect** | The snapshot block is unusually verifiable for this evidence family: I re-ran the shipped `verify_snapshot.py` and it printed `RESULT: PASS` with `1542/1542 files, 30602759 bytes`, the identity digest recomputed, the tree/native split closes the byte total exactly, and the native `.so` still hashes to `d70bd1e9…` with the same Build ID — so the artefact the run exercised is the artefact still installed |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and hash;
its snapshot identity block, native provenance and version strings all hold live; its command is criterion
3's invocation with an explicit launcher; its output block is 793 B and reproduces line-for-line apart from
the duration; and `11 passed`, 0 skipped, exit 0 reproduce read-only.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no benchmark.
Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`,
`git log`, `git rev-list`, `git show`, `git rev-parse`, `git branch`, `git status`, `find`, `ls`, `grep`,
`awk`, `od`, `sed`, `file`, `readelf`, `nm`, `uname`, `cat /etc/os-release`, version commands for Python,
pytest, rustc, cargo, maturin and rustup, one read-only pytest replay and one `--collect-only` run
(`PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`), one read-only run of the shipped
`verify_snapshot.py` (default mode, snapshot copies only), and `python3` / `.venv/bin/python` for manifest
parsing, hashing across revisions, tree arithmetic and time arithmetic. Caveats: (a) the worktree is shared
and volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is tracked and clean in
`dfdef82`, so any later edit would appear in `git status`; (c) `.pytest_cache` was not touched (mtime
2026-12-16 18:17:44) and the three pre-existing tracked modifications were unchanged before and after.
