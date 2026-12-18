# P5 C2 — byte-parity final evidence facts (ss, s26)

**Task:** verify live that `phase5-results/c2-byte-parity-final-s24.txt` is 7,551 B / 148 lines with
SHA-256 prefix `b3edf050`; write `plans/work-p5-c2-evidence-facts-ss-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, no test run and no benchmark — cargo was
deliberately not invoked (it would write `memdio-rs/target/`). Each claim was re-checked against the
record's own bytes, the final-snapshot manifest it quotes, the committed sources at `dfdef82` and the
installed native artefact.
**Capture:** 2026-12-18T05:59–06:07Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's own porcelain status is empty.

**Citations.** `c2f :N` = `phase5-results/c2-byte-parity-final-s24.txt`; criterion 2 =
`plans/phase5-exit-criteria.md:6`; snapshot = `phase5-results/source-snapshot-final-s24/`; test target =
`memdio-rs/tests/byte_parity.rs`.

---

## 0. Verdict

**The record is exactly as stated — 7,551 bytes, 148 lines, SHA-256 `b3edf050…` — and its substance holds
against the record's own bytes, the manifest it quotes, the committed sources at `dfdef82` and the
installed `.so`.** The run is a complete merged `cargo test --locked --test byte_parity` capture from
`memdio-rs`: exit 0, 72 tests, all `ok`, and the 72 printed names are exactly the 20 literal tests plus the
two 26-entry macro expansions compiled from `byte_parity.rs`. The provenance header is unusually strong:
snapshot id, manifest sha, identity digest, 1,542 entries / 30,602,759 bytes, native sha, size, Build ID,
five `NEEDED` libraries, 81 undefined CPython symbols and all eight build-input hashes check out, and the
shipped verifier still prints `RESULT: PASS`. Caveats: the header pairs `HEAD 64fae9b` with a 1.85.0 pin
that only existed in the dirty worktree, it calls itself part of a "frozen snapshot" that could not contain
it — the final manifest instead records the **earlier** c2 file at the sibling path — and
`output_bytes=3010` counts one trailing blank line beyond the visible output.**

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Bytes | **7,551** (`stat -c %s`, `wc -c`, `git cat-file -s` and the blob agree) |
| Lines | **148** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 373 chars, `:23`) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (prefix `b3edf050`) |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:52:13.275746618** (0.276 s after its own `07:52:13Z` stamp) |
| Snapshot copies | **absent from both trees and both manifests** — written 61.276 s after the final capture (`07:51:12Z`); the final manifest instead lists the 06:51 twin `c2-byte-parity-s24.txt` (4,249 B, `4d16dd2f`) |
| Shape | 52 header lines, 81-line output block (`:62–:142`), two blank lines, separator, `output_bytes=3010`, `C2-VERDICT=PASS` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 7,551 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 7,551 |
| K2 148 lines | **VERIFIED** | `wc -l` 148, `awk END{NR}` 148; LF-terminated |
| K3 SHA-256 starts `b3edf050` | **VERIFIED** | Full digest `b3edf050…2a47d757`; `git hash-object` reproduces blob `bf78e7d4…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 07:52:13.276Z |
| K5 It is the final-freeze generation | **VERIFIED** | Three c2 files: this one 7,551 B / 148 L at 07:52:13Z (rustc 1.85.0, `0.04s`); `c2-byte-parity-s24.txt` 4,249 B / 102 L at 06:51:53Z (rustc 1.100.1, `0.02s`); `c2-byte_parity-ubuntu.txt` 4,538 B / 92 L at 03:28:32Z (1.79.0 pin, `0.06s`). All three run 72 tests |
| K6 Snapshot provenance block (`c2f :8–14`) | **VERIFIED exactly** | `manifest.json` sha256 `b3944c7e…dc435808` equals `manifest.sha256`; `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` `faa149c6…f802e88`; contents `entry_count` 1,542, `tracked_count` 527, `untracked_count` 1,014, `venv_binary_count` 1, `total_bytes` 30,602,759. The shipped `verify_snapshot.py` prints `RESULT: PASS` (1542/1542 files, 30602759 bytes) |
| K7 Native block (`c2f :15–24`) | **VERIFIED** | Live `.so` sha256 `d70bd1e9…8bfd6a5`, size **9,188,200**, mtime `07:47:33.473Z`, the quoted ELF line and Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`; `readelf -d` reports exactly **5** `NEEDED` entries matching the five libraries printed in order; `nm -D --undefined-only` yields exactly **81** `Py`-matching symbols |
| K8 Eight build-input hashes (`c2f :33–41`) | **VERIFIED 8/8, three revisions** | Recomputed: **8/8** live, **8/8** at `dfdef82`, **0/8** at `64fae9b` (seven differ, `deny.toml` absent there) |
| K9 Build provenance lines (`c2f :25–32`) | **VERIFIED** | `raw_build_log` `phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` exists (559 B); its `build_start_utc.txt` / `build_end_utc.txt` read `07:47:29Z` / `07:47:33Z`, exactly the quoted window; the manifest's native record carries the same sha, size, mtime, build command and 8-input map, so `source_matches_build_inputs: True` is the snapshot's own field (see D1) |
| K10 Toolchain and version block (`c2f :30,:42–49`) | **VERIFIED** | Live: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, rustup active `1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`, maturin 1.16.0, pyo3 0.29.3, pytest 9.2.0; `python -VV` matches the quoted nested string character-for-character |
| K11 Criterion 2's proof command (`c2f :51,:55–57`) | **VERIFIED equivalent** | Criterion: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. Record: `command: cargo test --locked --test byte_parity`, `cwd: /home/node/work/memdio/memdio-rs`, `env_extra: <none>` |
| K12 Exit 0 and 72 tests all ok (`c2f :58–60,:68,:142`) | **VERIFIED, including the name set** | Exactly **72** distinct `test … ok` lines plus `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`. Independent re-derivation from `git show dfdef82:memdio-rs/tests/byte_parity.rs`: 20 literal `#[test]` fns + 26 `s1_tests!` + 26 `s8_tests!` = **72**, and the record's name set equals the expected set (0 missing, 0 extra, 0 duplicates) |
| K13 `output_bytes=3010` and verdict (`c2f :146–148`) | **VERIFIED arithmetically, with a one-line nuance** | Byte sums: `:62–:140` = 2,913, `:62–:141` = 2,914, `:62–:142` = **3,009**, `:62–:143` = **3,010**. The recorded figure is the span that includes the blank line after `test result: ok …`, so the visible output is 3,009 B (D3) |
| K14 `HEAD: 64fae9b` (`c2f :4`) | **VERIFIED as the capture baseline** | `git rev-list --count 64fae9b..dfdef82` = 1 and `dfdef82` is **35 m 53.7 s** after the file's mtime, so `64fae9b` was HEAD at 07:52 |
| K15 Host and OS (`c2f :5–6`) | **VERIFIED exactly** | `uname -a` matches the quoted line character-for-character, including `Sep  4` (two spaces) and the `#38-Ubuntu SMP` kernel string; `/etc/os-release` gives `Debian GNU/Linux 12 (bookworm)` |
| K16 The printed target path (`c2f :66`) | **VERIFIED as a real artefact name** | `memdio-rs/target/debug/deps/byte_parity-b0eef8420fb18c3e` (12,088,408 B) exists, mtime Dec 17 10:12; the hash names the same target today, so the printed path is not a transcription error (it says nothing about the 07:52 bytes, D5) |

**Count:** 16 of 16 claims verified, 0 wrong (K6 by manifest parsing plus a read-only verifier run, K7 by
`readelf`/`nm`, K8 by hashing across three revisions, K12 by an independent source re-derivation).
Six notes (D1–D6): one Moderate, three Minor, two informational.

## 1. Structure of the record (148 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (Rust byte-parity test, final freeze), repo, branch, `HEAD 64fae9b`, host, true OS, header stamp `07:52:13Z` |
| 8–14 | Snapshot identity: id, manifest sha256, `manifest.sha256 matches: True`, identity digest, contents, self-verification PASS |
| 15–24 | Native extension: path, sha, size, mtime, ABI, ELF line, Build ID, five `dt_needed` libs, 81 undefined symbols |
| 25–32 | Build provenance: exact build command, working directory, build window, build task id, raw-log path, toolchain line, rustup override, `source_matches_build_inputs: True` |
| 33–41 | The eight `build_inputs_sha256` entries |
| 42–49 | Versions: Python with build date, Python executable, rustc, cargo, rustup, maturin, pytest |
| 50–52 | Commands to run, the `cargo` working directory, blank |
| 54–61 | `RUN 1`: command, cwd, `env_extra: <none>`, UTC `07:52:11Z`–`07:52:13Z`, exit 0, merged-output preamble |
| 62–142 | The complete merged output: three `Compiling` lines, ``Finished `test` profile … in 1.55s``, `Running tests/byte_parity.rs (…byte_parity-b0eef8420fb18c3e)`, blank, `running 72 tests`, 72 `test … ok` lines, blank, `test result: ok. 72 passed … in 0.04s` |
| 143–145 | Blank line, blank line, separator |
| 146–148 | `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=3010`, `C2-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (quoted HEAD is not the tree that was built or tested)** | The header pins `HEAD: 64fae9be…` and prints `source_matches_build_inputs: True`. That field is true of the **worktree**: all eight inputs hash-match live and at `dfdef82`, but at `64fae9b` they are **0/8** — the committed `memdio-rs/rust-toolchain.toml` there says `channel = "1.79.0"`, and `deny.toml` does not exist at that commit. The cited manifest itself records `modified_tracked_count: 24`. The record never mentions the dirty worktree, unlike the c12 record, which states it on line 3. Everything the record says is true of the tree it ran in; the gap is that the HEAD label invites the reader to assume the committed tree |
| D2 | Minor (a "frozen snapshot" that cannot contain the file, and points at a different c2 file) | Lines 8–14 present the record as part of `source-snapshot-final-s24` (`07:51:12Z`), but its mtime is `07:52:13.276Z`, **61.276 s later**, and it is absent from both snapshot trees and both manifests. Worse for a reader following the citation: the final manifest's only `c2-*` evidence entry is `phase5-results/c2-byte-parity-s24.txt` (4,249 B / 102 L, `4d16dd2f`, the 06:51 generation), so the quoted snapshot really does hold a c2 record — just not this one. The s24 manifest holds only `c2-byte_parity-ubuntu.txt` (4,538 B, `f9304987`) |
| D3 | Minor (one trailing blank line is counted) | `output_bytes=3010` equals the byte sum of `:62–:143`; the visible output ends at `:142` (`test result: ok. 72 passed …`) at **3,009** bytes, so the extra byte is the blank line before the closing separator. The figure is internally consistent but its convention is unstated |
| D4 | Minor (the index row predates every s24 generation) | `phase5-results/INDEX.md:12` still describes C2 as `c2-byte_parity-{ubuntu,macos}.txt` (2) with marker `PRESENT (ubuntu)` and "macOS file **PENDING**", and says only that the Ubuntu file "has proper evidence header". It indexes neither the 4,249 B s24 record nor this 7,551 B final-freeze record, and its notes predate the 1.85.0 toolchain fix |
| D5 | Informational (no raw capture behind the run) | There is no c2 raw-log directory; the only c2 artefacts are the three `.txt` files, so `output_bytes`, the `1.55s` compile time and the `0.04s` test time cannot be re-derived from a second record. The printed binary hash now names a 10:12 rebuild, which says nothing about the 07:52 binary. The shape (72 tests, 0 failures) is independently confirmed from source; the timings are record-only |
| D6 | Informational (three generations, no supersession statement) | The 03:28:32Z file (4,538 B / 92 L, 1.79.0 pin, `0.06s`), the 06:51:53Z file (4,249 B / 102 L, rustc 1.100.1, `0.02s`) and this 07:52:13Z file (7,551 B / 148 L, 1.85.0, `0.04s`) all report 72 passed. The final record names and supersedes neither, so a reader must compare mtimes and toolchain lines to know which is current — which is exactly how D2 arises |

None of the notes changes the fact set: the file is byte-exact on size, line count and hash; the run is
criterion 2's command from the right directory, exit 0, 72 passing tests whose names match the compiled
source exactly; the snapshot, native-extension and build-input figures are all true of the tree they
describe; and the host, toolchain and version lines match the machine character-for-character.

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build, no test run
and no benchmark. **Cargo was not invoked** (it would write `memdio-rs/target/`), so Rust-side facts come
from the record's bytes, the committed sources at `dfdef82`, the final-snapshot manifest and the installed
binaries' version strings. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `git branch`,
`cmp`, `ls`, `grep`, `awk`, `sed`, `head`, `tail`, `uname`, `cat`, `cat -A`, `readelf`, `nm`, the version
commands for rustc, cargo, rustup, maturin, python and pytest, one read-only run of the shipped
`phase5-results/source-snapshot-final-s24/verify_snapshot.py`, and `.venv/bin/python` for the manifest
parse, the byte arithmetic and the independent 72-name re-derivation. Caveats: (a) the worktree is shared
and volatile, so HEAD, status and the untracked count (4,685 at capture) are point-in-time; (b) the record
is tracked and clean in `dfdef82`, so any later edit would show in `git status`; (c) the three pre-existing
tracked modifications were unchanged before and after and `.pytest_cache` was not touched (mtime still
2026-12-16 18:17:44).
