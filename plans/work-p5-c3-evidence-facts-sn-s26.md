# P5 C3 — native/Python byte-parity evidence facts (sn, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B / 73
lines with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c3-evidence-facts-sn-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest run
was replayed read-only with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider` and its output kept under
`/tmp/opencode/`; cargo and maturin were not invoked.
**Capture:** 2026-12-18T05:48–05:56Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine.

**Citations.** `c3f :N` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`; criterion 3 =
`plans/phase5-exit-criteria.md:7`; snapshot = `phase5-results/source-snapshot-final-s24/`; native gate =
`tests/_parity_native.py:224–243`; test module = `tests/test_native_python_byte_parity.py`.

---

## 0. Verdict

**The record is exactly as stated — 5,516 bytes, 73 lines, SHA-256 `7dbc44e7…` — and the run it contains
reproduces: exit 0, 11 passed, 0 skipped, with output of 793 bytes that the replay matches byte-for-byte
apart from the duration string of identical width.** The provenance header is a faithful copy of the
final-snapshot manifest: manifest sha, `manifest.sha256 matches: True`, snapshot id, identity digest,
1,542 entries / 30,602,759 bytes, the native sha, size, Build ID, five `dt_needed` libraries and 81
undefined CPython symbols all check out, the shipped verifier still prints `RESULT: PASS`, and all eight
build-input hashes match the worktree **and** `dfdef82`. The strength of the record is that its 11 tests
are exactly the criterion's subject matter — byte parity, MC3M framing, ECC three-way equality and the two
R1 authority guards. The real weakness is its HEAD label: the artefact was built and the suite run from a
dirty worktree whose eight build inputs and test module differ from `64fae9b`, and unlike the c12 record
it discloses none of that.**

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Bytes | **5,516** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **73** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 373 chars, `:23`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`) |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:52:14.896806238** (0.897 s after its own `07:52:14Z` stamp) |
| Snapshot copies | **absent from both trees and both manifests** — written 62.897 s after the final capture (`07:51:12Z`) |
| Shape | 53 header lines, separator, 8-line `RUN 1` header, 6-line verbatim output (`:63–:68`), blank, separator, 3-line summary ending `C3-VERDICT=PASS` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73, `awk END{NR}` 73; LF-terminated |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7…b046ce75`; `git hash-object` reproduces blob `c26f0384…` |
| K4 Tracked, committed, clean | **VERIFIED** | Only commit is `dfdef82`; porcelain empty; `git rev-list --count 64fae9b..dfdef82` = 1 |
| K5 It is the final-freeze generation | **VERIFIED** | Three c3 files: this one 5,516 B / 73 L at 07:52:14Z; `c3-native-python-byte-parity-s24.txt` 2,919 B / 30 L at 06:52:39Z (`11 passed in 1.45s`); `c3-native-python-byte-parity.txt` 4,562 B / 71 L at 03:46:03Z with the 1.79.0 pin (`11 passed in 68.27s`). All three record 11 passing tests |
| K6 Snapshot provenance block (`c3f :8–14`) | **VERIFIED exactly** | `manifest.json` sha256 `b3944c7e…dc435808` and `manifest.sha256` identical; `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` `faa149c6…f802e88`; contents `entry_count` 1,542, `tracked_count` 527, `untracked_count` 1,014, `venv_binary_count` 1, `total_bytes` 30,602,759 — all five match; the shipped `verify_snapshot.py` prints `OK identity_digest`, `OK snapshot … 1542/1542 files, 30602759 bytes`, `RESULT: PASS` |
| K7 Native-extension block (`c3f :15–24`) | **VERIFIED** | Live `.so`: sha256 `d70bd1e9227e…8bfd6a5`, size **9,188,200**, mtime `07:47:33.473Z`, the quoted ELF line and Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`; `readelf -d` gives exactly the five `NEEDED` libraries in the record's order (`libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`); `nm -D --undefined-only` yields exactly **81** `Py`-matching symbols |
| K8 The eight build-input hashes (`c3f :33–41`) | **VERIFIED 8/8, three revisions** | Recomputed: **8/8** live, **8/8** at `dfdef82`, **0/8** at `64fae9b` (seven differ, `deny.toml` does not exist there) |
| K9 Toolchain and version block (`c3f :30,:42–49`) | **VERIFIED** | Live: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, rustup active toolchain `1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`, maturin 1.16.0, pyo3 0.29.3 from `Cargo.lock`, pytest 9.2.0; `python -VV` = `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`, i.e. the nested string on `:43` is exact |
| K10 Criterion 3's proof command (`c3f :51,:56–58`) | **VERIFIED equivalent** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0. Record: `/home/node/work/memdio/.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`, `cwd: /home/node/work/memdio`, `env_extra: MEMDIO_PARITY_REQUIRE=1` — the same env prefix and module, with the explicit interpreter path instead of the bare `pytest` launcher |
| K11 `MEMDIO_PARITY_REQUIRE=1` is a hard gate, not a skip (`c3f :52`) | **VERIFIED in code** | `tests/_parity_native.py:224–243` `require_native()`: when the flag is truthy every absence path re-raises, and `pytest.skip` is only reachable when the flag is unset; the module imports it at `:48` and calls it at `:131` under the docstring "hard-fails under MEMDIO_PARITY_REQUIRE=1" |
| K12 Exit 0 and 11 passed, 0 skipped (`c3f :61,:67–68`) | **VERIFIED (re-execution)** | Replay with the same env: **rc 0**, 11 tests, `11 passed in 1.76s`, and the word "skipped" appears **0** times in the captured output |
| K13 The output block is complete and reproduces (`c3f :63–68`) | **VERIFIED to the byte** | Six lines, 185 / 429 / 0 / 76 / 79 / duration. The 429-character line is the full `pytest_asyncio` deprecation paragraph, not a cut; the next line is the warning call site. The replay matches lines 1–5 exactly and differs only in the duration (`1.29s` → `1.76s`, both 18 chars), so the block is **793 B** recorded and **793 B** live |
| K14 `output_bytes=793` (`c3f :72`) | **VERIFIED arithmetically, exactly** | Bytes of `:63–:68` = **793**, and of `:63–:69` (which adds the blank separator line) = 794. The recorded figure matches the output without any off-by-one |
| K15 `HEAD: 64fae9b` (`c3f :4`) | **VERIFIED as the capture baseline** | The file's mtime is **35 m 52.1 s** before `dfdef82`, and exactly one commit separates `64fae9b` from `dfdef82`, so `64fae9b` was HEAD at 07:52 |
| K16 Host and OS (`c3f :5–6`) | **VERIFIED exactly** | `uname -a` matches the quoted line character-for-character, including `Sep  4` and `#38-Ubuntu SMP`; `/etc/os-release` gives `Debian GNU/Linux 12 (bookworm)` |
| K17 The 11 tests are the criterion's subject matter | **VERIFIED** | `--collect-only` returns the 11 node ids and the record's dot line is 11 dots: `test_zlib_stream_c0_c5`, `test_zlib_stream_c6_1mib`, `test_crc32_c0_c6`, `test_rs_blocks_three_way`, `test_ecc_reedsolo_equals_handrolled`, `test_header_surface_c0_c6`, `test_mem3_frame_three_way_text`, `test_mc3m_framing_and_slots`, `test_normalized_signal_three_way`, `test_r1_authority_register_rows_are_live`, `test_r1_pymc_is_never_a_format_authority` — byte parity plus the authority/ECC guards the criterion names |

**Count:** 17 of 17 claims verified, 0 wrong (K6 by manifest parsing and a read-only verifier run, K7 by
`readelf`/`nm`, K8 by hashing across three revisions, K12/K13 by replaying the recorded command, K17 by
independent collection). Six notes (D1–D6): one Moderate, two Minor, three informational.

## 1. Structure of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (final freeze), repo, branch, `HEAD 64fae9b`, host `uname`, true OS, header stamp `07:52:14Z` |
| 8–14 | Frozen-snapshot identity: id, manifest sha256, `manifest.sha256 matches: True`, identity digest, contents, self-verification PASS |
| 15–31 | Native build provenance: path, sha, size, mtime, ABI, ELF line, Build ID, five `dt_needed` libs, 81 undefined CPython symbols, exact build command, build window, toolchain, rustup override, `source_matches_build_inputs: True` |
| 33–41 | The eight `build_inputs_sha256` entries |
| 42–49 | Versions: Python (with build date), executable, rustc, cargo, rustup, maturin, pytest |
| 50–53 | Commands to run, the `MEMDIO_PARITY_REQUIRE=1` note, separator |
| 55–62 | `RUN 1`: command, cwd, env, UTC start `07:52:13Z` / end `07:52:14Z`, exit 0, verbatim-output preamble |
| 63–68 | The complete merged output: two-line deprecation warning, warn call site, 11 dots `[100%]`, `11 passed in 1.29s` |
| 70–73 | Separator, `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the HEAD label does not cover what was built and run)** | The header pins `HEAD: 64fae9be…` and prints `source_matches_build_inputs: True`. That claim is true of the **worktree**: all eight inputs hash-match live and at `dfdef82`, but at `64fae9b` they are **0/8** (the 1.85.0 pin and `deny.toml` did not exist there), and the manifest itself records `modified_tracked_count: 24`. The test module too differs from that commit: `64fae9b` has 17,563 B / 439 L and still imports `numpy` and `string`, while the worktree (= `dfdef82`) has 17,529 B / 436 L with those imports deleted. So the run used a dirty worktree that is not `64fae9b`, and nothing in the record says so — the c12 record states its dirty worktree on line 3, this one stays silent |
| D2 | Minor (a "frozen snapshot" that cannot contain the file) | Lines 8–14 present the record as part of `source-snapshot-final-s24` (`07:51:12Z`), yet the file's mtime is `07:52:14.897Z`, **62.897 s later**, and it is absent from both snapshot trees and both manifests (0 entries). Every quoted snapshot figure is true; only the self-locating label cannot be |
| D3 | Minor (two older generations are unmentioned) | The same criterion has three records: the 03:46:03Z file (4,562 B / 71 L, 1.79.0 pin, `11 passed in 68.27s`) and the 06:52:39Z file (2,919 B / 30 L, `11 passed in 1.45s`). This final file neither names nor supersedes them, so a reader cannot tell which generation is current without checking mtimes and hashes |
| D4 | Minor (the index row names the oldest file) | `phase5-results/INDEX.md:13` still lists `c3-native-python-byte-parity.txt` (the 03:46 4,562 B generation) with "Proper evidence header; must pair with c8 red leg", and does not index either s24 generation. The c8 pairing requirement may still hold, but the row's file is not the current evidence |
| D5 | **Informational (positive: byte accounting is exact)** | Unlike the c2 record, whose `output_bytes=3010` counts a trailing blank line, here `output_bytes=793` equals the visible output `:63–:68` exactly, and the replay regenerates 793 B with only the duration changing between two equal-width strings. The evidence block is therefore self-consistent at the byte level |
| D6 | Informational (runtime numbers are record-only) | c3 keeps no raw capture directory: the durations (`1.29s`, and the older `1.45s` / `68.27s`) and the `MEMDIO_PARITY_REQUIRE removed unless set here` env note cannot be re-derived from a second artefact. The replay confirms the shape (rc 0, 11 passed, 793 B) but not the historical wall-clock figures |

None of the notes changes the fact set: the file is byte-exact on size, line count and hash; the run is
criterion 3's command with the native-required env, exit 0, 11 passed, 0 skipped, output complete and
reproducible; the snapshot, native-extension and build-input figures it quotes are all true of the tree it
describes; and the 11 tests are precisely the byte-parity, MC3M, ECC and authority guards the criterion
names.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git diff --stat`, `git rev-parse`, `git status`,
`ls`, `grep`, `awk`, `sed`, `head`, `uname`, `cat /etc/os-release`, `readelf`, `nm`, the version commands
for rustc, cargo, rustup, maturin and python/pytest, two read-only pytest invocations (the recorded run
replayed and one `--collect-only`, both with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), one
read-only run of the shipped `phase5-results/source-snapshot-final-s24/verify_snapshot.py`, and
`.venv/bin/python` for manifest parsing, byte arithmetic and the block comparison. Caveats: (a) the
worktree is shared and volatile, so HEAD, status and the untracked count (4,622 at capture, 4,627 by the
end) are point-in-time; (b) the record is tracked and clean in `dfdef82`, so a later edit would appear in
`git status`; (c) the three pre-existing tracked modifications were unchanged before and after and
`.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
