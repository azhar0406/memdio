# P5 C2 — final-freeze byte-parity evidence facts (sa, s26)

**Task:** verify live that `phase5-results/c2-byte-parity-final-s24.txt` is 7,551 B / 148 lines with
SHA-256 prefix `b3edf050`; write `plans/work-p5-c2-evidence-facts-sa-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. No `cargo` invocation
was run (that would compile into `memdio-rs/target/`); instead the already-built test binary listed in
the record was executed read-only, and the snapshot verifier was run read-only.
**Capture:** 2026-12-18T04:44–04:55Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c2 :N` = `phase5-results/c2-byte-parity-final-s24.txt`; criterion 2 =
`plans/phase5-exit-criteria.md:6`.

---

## 0. Verdict

**The record is exactly as stated — 7,551 bytes, 148 lines, SHA-256 `b3edf050…` — and its content is
internally sound: the 72 test names are the suite's own, `output_bytes=3010` reproduces to the byte, the
snapshot identity block and the native provenance block verify live, and 8/8 build-input hashes match the
worktree. One Moderate caveat: those 8 hashes match the dirty worktree that became `dfdef82`, not the
commit the record names (0/8 at `64fae9b`).**

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Bytes | **7,551** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` agree) |
| Lines | **148** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (prefix `b3edf050`) |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z; path absent at `64fae9b` |
| mtime (UTC) | 2026-12-17 07:52:13.275 |
| Snapshot copies | **none** — absent from both trees and from both manifests (0 entries); mtime is 61 s after the 07:51:12Z capture |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 7,551 B | **VERIFIED** | Three independent readings return 7,551 |
| K2 148 lines | **VERIFIED** | `wc -l` 148 and `awk END{NR}` 148; LF-terminated |
| K3 SHA-256 starts `b3edf050` | **VERIFIED** | Full digest `b3edf050087c…2a47d757` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `bf78e7d4…`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82`; mtime 2026-12-17 07:52:13.275Z |
| K5 Record is in no snapshot | **VERIFIED** | Absent from `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree`; **0** manifest entries in either manifest; the manifest's own c2 entries are the older `c2-byte_parity-ubuntu.txt` (4,538 B) and `c2-byte-parity-s24.txt` (4,249 B) |
| K6 Snapshot identity block (`c2 :8–14`) | **VERIFIED, verifier included** | `manifest.json` sha256 **`b3944c7e104e…dc435808`** and `manifest.sha256` file agree; `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` `faa149c6a9bf…fd802e88`; `captured_at_utc` 07:51:12Z; `contents` = 1,542 entries (527 tracked, 1,014 untracked, 1 `venv_binary`), `total_bytes` **30,602,759**; `verify_snapshot.py` → **RESULT: PASS** (rc 0) |
| K7 Native provenance (`c2 :15–26,:29–31`) | **VERIFIED** | `.so` 9,188,200 B, sha256 `d70bd1e9227e1c05…` prefix `d70bd1e9`, mtime 2026-12-17 07:47:33, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`, **81** undefined CPython symbols, five `DT_NEEDED` libs (`libz`, `libgcc_s`, `libm`, `libc`, `ld-linux`); the cited build log `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B, mtime 07:47) and shows maturin/editable install |
| K8 Toolchain block (`c2 :30–31,:45–49`) | **VERIFIED** | Live `(cd memdio-rs && rustc --version)` → `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`; `rustup show active-toolchain` → `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`; `maturin 1.16.0`; `pytest 9.2.0`; Python 3.11.2 |
| K9 Eight `build_inputs_sha256` (`c2 :33–41`) | **VERIFIED against the worktree, 0/8 at the named HEAD (see D1)** | Recomputed: **8/8** match the worktree **and** the final snapshot tree copies **and** `dfdef82`/HEAD content; **0/8** match `64fae9b` content |
| K10 72 test names are the suite's | **VERIFIED** | 72 unique `test … ok` lines; their name set is **exactly equal** to `--list` of the built `byte_parity` binary (72/72, no extras either way) and all 72 names appear literally in `memdio-rs/tests/byte_parity.rs`, which has 22 `#[test]` bodies plus the `s1_tests!` / `s8_tests!` macros that expand to the rest |
| K11 `output_bytes=3010` (`c2 :147`) | **VERIFIED to the byte** | The recorded output block is 81 lines = **3,009 B** including one `\n` per line; the record leaves two empty lines after it, and the live byte count adds the final `\n` → **3,010** — exactly the claimed figure |
| K12 Result line and exit code (`c2 :60,:142`) | **VERIFIED (read-only replay)** | Running the listed binary `memdio-rs/target/debug/deps/byte_parity-b0eef8420fb18c3e` directly: rc **0**, 72 `ok` lines, `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.07s` (record: 0.04s); **0** lines with an `ignored` status; `--list` prints `72 tests, 0 benchmarks` (see D2 on the binary's mtime) |
| K13 Command equals criterion 2 | **VERIFIED** | Criterion: `(cd memdio-rs && cargo test --locked --test byte_parity)`; record `c2 :51` gives `cd memdio-rs && cargo test --locked --test byte_parity` and `:55–56` records the bare command with `cwd: /home/node/work/memdio/memdio-rs` — same invocation minus the subshell wrapper |
| K14 Timestamps | **VERIFIED** | `UTC start 07:52:11Z`, `end 07:52:13Z`, file mtime 07:52:13.275Z (+0.276 s), header capture stamp 07:52:13Z |
| K15 Output is complete, not elided | **VERIFIED** | The block contains all five cargo status lines, the blank line, `running 72 tests`, 72 test lines, a blank line and the full result line; no `…`, `[...]` or `(truncated)` marker anywhere; the block byte count reproduces the record's own `output_bytes` (K11) |
| K16 The named HEAD is the snapshot's base commit | **VERIFIED** | `c2 :4` `HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e` is byte-identical to the manifest's `repo.base_commit_HEAD`; `git rev-parse dfdef82^1` = the same SHA |
| K17 `source_matches_build_inputs: True` (`c2 :32`) | **VERIFIED as a worktree statement, not a HEAD statement** | True for the 07:52 worktree (8/8) and for the snapshot tree (8/8); false for the commit on line 4 (0/8). The manifest records `modified_tracked_count: 24` at capture — the record itself never mentions the dirty state (D1) |
| K18 INDEX row 2 (new check) | **VERIFIED as stale** | `phase5-results/INDEX.md:12` lists only `c2-byte_parity-{ubuntu,macos}.txt` plus `ci/<run-id>/byte_parity-{os}.log`, marks macOS **PENDING**, and names neither this 148-line final record nor the 102-line `c2-byte-parity-s24.txt` (D4) |

**Count:** 18 of 18 claims verified (K6/K12 by read-only execution, K9/K17 by hash and revision diff,
K10/K11 by set comparison and byte arithmetic), 0 partial, 0 wrong. Five notes (D1–D5), one of them
Moderate.

## 1. Shape of the record (148 lines)

| Lines | Content |
|---|---|
| 1–7 | Title, repo, branch, `HEAD 64fae9b…`, host `uname -a`, `OS: Debian 12`, UTC header stamp |
| 8–14 | Frozen-snapshot identity: path, `snapshot_id`, manifest sha256, `manifest.sha256 matches: True`, identity digest, entry/byte counts, self-verification PASS |
| 15–32 | Native extension provenance: `.so` path/sha/size/mtime/ABI/ELF/Build ID/`DT_NEEDED`/81 undefined symbols, exact build command, build window, task, raw log, toolchain, rustup override, `source_matches_build_inputs: True` |
| 33–41 | `build_inputs_sha256`: eight files (deny.toml, Cargo.lock, Cargo.toml, build.rs, rust-toolchain.toml, dsp.rs, lib.rs, multichannel.rs) |
| 42–49 | Versions: Python, interpreter, rustc, cargo, rustup, maturin, pytest |
| 50–51 | Commands to run: `cd memdio-rs && cargo test --locked --test byte_parity` |
| 53–54 | 80-column `===` rule and `RUN 1` |
| 55–61 | Command, cwd, `env_extra`, UTC start/end, exit code, output label |
| 62–142 | Verbatim merged output: 5 cargo status lines, blank, `running 72 tests`, 72 `… ok` lines, blank, full `test result` line |
| 145–148 | Rule, `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=3010`, `C2-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (the HEAD on line 4 is the base commit, not the built source)** | All eight `build_inputs_sha256` values fail at `64fae9b` (**0/8**) and pass at `dfdef82`/HEAD/worktree/snapshot (**8/8**). The capture worktree had **24** modified tracked files (manifest `modified_tracked_count`), among them every build input: at `64fae9b` `rust-toolchain.toml` pins **1.79.0** (record: 1.85.0), `Cargo.toml` requests **pyo3 0.26** (record and lock: **0.29.3**), and `deny.toml` is 26 lines shorter; even the test file differs (`byte_parity.rs` blob `afb25276` at `64fae9b` vs `f5eebff7` now, +7/−1 lines of attributes and comments). The record has no dirty-state paragraph, so a reader who checks out the commit it names cannot reproduce the run and will see every listed hash mismatch. Mitigation: the snapshot tree carries the exact built bytes (8/8), and the record cites that snapshot id |
| D2 | Minor (the recorded test binary is gone) | `target/debug/deps/byte_parity-b0eef8420fb18c3e` now has mtime **2026-12-17 10:12**, i.e. it was rebuilt after the 07:52 run; the target name is stable across rebuilds, so today's binary replays the same 72 names and passes (K12), but it is not the artefact that produced the recorded bytes. Consequently the recorded `Finished … in 1.55s` and `finished in 0.04s` cannot be re-checked without rebuilding (not attempted, per the read-only rule) |
| D3 | Minor (test inputs are not pinned by the record) | `build_inputs_sha256` covers only the native build (deny.toml, Cargo files, build.rs, toolchain, three `src/*.rs`). It does not pin `memdio-rs/tests/byte_parity.rs`, `parity_goldens.rs`, `tests/parity_vectors/codec_vectors.json` or `signals.bin` — the bytes that actually decide the 72 results. All four are tracked and present in the final snapshot with sha256 matching live (`9bfab806…`, `ada1c0a5…`, `16a46764…`, `3c2ad100…`), so pinning them would have been free |
| D4 | Minor (index stale) | `INDEX.md:12` describes the Ubuntu/macOS two-file plan and `ci/<run-id>` logs; it does not name the final-freeze record at all (nor the 06:51 s24 record). The row's "macOS file PENDING" is a plan-era statement; the final record's own verdict is PASS |
| D5 | Informational (evidence outside its own freeze) | The record calls itself FINAL FREEZE but is written 61 s **after** the 07:51:12Z snapshot capture: it appears in neither tree and has **0** manifest entries, so its own bytes are not covered by the snapshot it cites. Two earlier c2 generations exist — `c2-byte_parity-ubuntu.txt` (92 L / 4,538 B, 03:28:32) and `c2-byte-parity-s24.txt` (102 L / 4,249 B, 06:51:53, the one inside the final manifest) — so this is the third and newest generation |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its 72 test names match the suite and the built binary exactly; `output_bytes=3010` is arithmetically
exact; the snapshot identity block, the native provenance block and the 8 build-input hashes verify against
the worktree and the snapshot; and the recorded result (72 passed, 0 failed, 0 ignored, exit 0) is
reproducible today from the listed binary.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git diff --stat`, `git log`, `git status`, `ls`,
`grep`, `awk`, `od`, `sed`, `uname`, `cat /etc/os-release`, `.venv/bin/python -VV`, `rustc --version`,
`cargo --version`, `rustup show active-toolchain`, `maturin --version`, `pytest --version`, one read-only
run of the recorded test binary plus its `--list` (stdout to `/tmp/opencode/`), one read-only run of
`source-snapshot-final-s24/verify_snapshot.py`, and `python3` / `.venv/bin/python` for manifest parsing,
hash recomputation across revisions, name-set comparison and byte arithmetic. Caveats: (a) the worktree is
shared and volatile, so HEAD, status and untracked counts are point-in-time; (b) the record is tracked and
clean, so any later edit would appear in `git status`; (c) the `target/` tree is git-ignored and was not
touched; the three pre-existing tracked modifications were unchanged before and after.
