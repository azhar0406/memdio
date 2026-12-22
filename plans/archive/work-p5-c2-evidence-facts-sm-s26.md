# P5 C2 — byte-parity final evidence facts (sm, s26)

**Task:** verify live that `phase5-results/c2-byte-parity-final-s24.txt` is 7,551 B / 148 lines with
SHA-256 prefix `b3edf050`; write `plans/work-p5-c2-evidence-facts-sm-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, no test run and no benchmark — cargo was
deliberately not invoked (it would write `memdio-rs/target/`). Every claim was checked against the
record's own bytes, the final-snapshot manifest it cites, the committed sources, the installed native
artefact and the live tool versions.
**Capture:** 2026-12-18T05:44–05:52Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine.

**Citations.** `c2f :N` = `phase5-results/c2-byte-parity-final-s24.txt`; criterion 2 =
`plans/phase5-exit-criteria.md:6`; snapshot = `phase5-results/source-snapshot-final-s24/`; native gate =
`memdio-rs/tests/byte_parity.rs`.

---

## 0. Verdict

**The record is exactly as stated — 7,551 bytes, 148 lines, SHA-256 `b3edf050…` — and every substantive
claim reproduces against its own bytes, the final-snapshot manifest it quotes, the committed sources and
the installed native artefact.** The run block is a complete merged `cargo test --locked --test
byte_parity` capture: exit 0, 72 tests, all `ok`, and the 72 printed names match, as a set, the 20 literal
tests plus the two 26-entry macros compiled from `byte_parity.rs` at `dfdef82`. The provenance header is
the strongest part of this family: its snapshot id, manifest sha, identity digest, 1,542-entry /
30,602,759-byte contents, native sha, size, Build ID, five `dt_needed` libraries, 81 undefined CPython
symbols and all eight build-input hashes are exact; the shipped `verify_snapshot.py` still prints
`RESULT: PASS`. Caveats: the header pairs `HEAD 64fae9b` with the 1.85.0 pin that only existed in the
dirty worktree, it calls itself part of a "frozen snapshot" captured 61.3 s before the file existed, and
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
| Snapshot copies | **absent from both trees and both manifests** — written 61.276 s after the final capture (`07:51:12Z`) and far after the s24 capture (`04:34:00Z`) |
| Shape | 52 header lines, 81-line verbatim output block (`:62–:142`), separator, `output_bytes=3010`, `C2-VERDICT=PASS` |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 7,551 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 7,551 |
| K2 148 lines | **VERIFIED** | `wc -l` 148, `awk END{NR}` 148; LF-terminated throughout |
| K3 SHA-256 starts `b3edf050` | **VERIFIED** | Full digest `b3edf050…2a47d757`; blob id `bf78e7d4…` recomputed by `git hash-object` |
| K4 Tracked, committed, clean | **VERIFIED** | Committed in `dfdef82`; `git log -- <path>` shows that commit only; porcelain empty |
| K5 It is the final-freeze generation, not the earlier captures | **VERIFIED** | Three c2 files: this one 7,551 B / 148 L at 07:52:13Z with rustc **1.85.0**; `c2-byte-parity-s24.txt` 4,249 B / 102 L at 06:51:53Z with rustc **1.100.1**; `c2-byte_parity-ubuntu.txt` 4,538 B / 92 L at 03:27Z with the 1.79.0 pin. All three run 72 tests; durations 0.04 s, 0.02 s, 0.06 s |
| K6 Snapshot provenance block (`c2f :8–14`) | **VERIFIED exactly** | `manifest.json` sha256 is `b3944c7e…dc435808` and `manifest.sha256` carries the same; `snapshot_id` `p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest` `faa149c6…f802e88`; contents `entry_count` 1,542, `tracked_count` 527, `untracked_count` 1,014, `venv_binary_count` 1, `total_bytes` 30,602,759 — all five figures equal the record. A read-only run of the shipped `verify_snapshot.py` prints `OK identity_digest`, `OK snapshot … 1542/1542 files, 30602759 bytes`, `RESULT: PASS` |
| K7 Native extension block (`c2f :15–24`) | **VERIFIED** | Live `.so`: sha256 `d70bd1e9227e…8bfd6a5`, size **9,188,200**, mtime `07:47:33.473Z`, ELF string and Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` as quoted; `readelf -d` shows exactly the five `NEEDED` libraries in the record's order (`libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`); `nm -D --undefined-only` contains **81** symbols matching `Py` (including `_Py_Dealloc` and `_Py_NoneStruct`) |
| K8 The eight build-input hashes (`c2f :33–41`) | **VERIFIED 8/8, three revisions** | Recomputed live: **8/8** match; at `dfdef82`: **8/8**; at `64fae9b`: **0/8** (seven differ, `deny.toml` does not exist there) |
| K9 Toolchain and version block (`c2f :30,:42–49`) | **VERIFIED** | Live: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, `rustup show active-toolchain` = `1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`, maturin 1.16.0, `Cargo.lock` pyo3 0.29.3; `python -VV` = `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` character-for-character as quoted; pytest 9.2.0 |
| K10 Criterion 2's proof command, right cwd | **VERIFIED** | Criterion: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. Record: `command: cargo test --locked --test byte_parity`, `cwd: /home/node/work/memdio/memdio-rs`, `env_extra: <none>` — the same invocation, with the env explicitly clean |
| K11 Exit 0 and 72 tests all ok (`c2f :58–60,:68,:142`) | **VERIFIED, including the name set** | Exactly **72** distinct `test … ok` lines and `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`. Independently re-derived from `git show dfdef82:memdio-rs/tests/byte_parity.rs`: 20 literal `#[test]` fns plus 26 `s1_tests!` and 26 `s8_tests!` expansions = **72**, and the record's name set equals the expected set exactly (0 missing, 0 extra, 0 duplicates) |
| K12 `output_bytes=3010` and `C2-VERDICT=PASS` (`c2f :146–148`) | **VERIFIED arithmetically, with a one-line nuance** | The byte span `:62–:143` measures **3,010** bytes; the visible output itself, `:62–:142`, measures **3,009** — the figure therefore includes the one trailing blank line (D3) |
| K13 `HEAD: 64fae9b` (`c2f :4`) | **VERIFIED as the capture baseline** | `git rev-list --count 64fae9b..dfdef82` = 1, and `dfdef82` is **35 m 53.7 s** after the file's mtime, so `64fae9b` really was HEAD at 07:52 |
| K14 Host and OS lines (`c2f :5–6`) | **VERIFIED exactly** | `uname -a` matches the quoted line character-for-character, including the `Sep  4` double space and the `#38-Ubuntu SMP` kernel build string; `/etc/os-release` gives `Debian GNU/Linux 12 (bookworm)` |
| K15 The `Running …` binary path (`c2f :66`) | **VERIFIED as a live artifact name** | `memdio-rs/target/debug/deps/byte_parity-b0eef8420fb18c3e` (12,088,408 B) exists today, mtime 10:12; the hash is a function of the crate and test target, so its presence confirms the name is real, not a transcription error |

**Count:** 15 of 15 claims verified, 0 wrong (K5/K8 by comparison across three files and three revisions,
K6 by manifest parsing plus a read-only verifier run, K7 by `readelf` and `nm` on the installed `.so`,
K11 by an independent source re-derivation of the 72-test set). Five notes (D1–D5): three Minor, two
informational; none touches size, lines, hash, exit code, test set or provenance figures.

## 1. Structure of the record (148 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (final freeze), repo, branch, `HEAD 64fae9b`, host `uname`, true OS, header-capture stamp `07:52:13Z` |
| 8–14 | Frozen-snapshot identity: id, manifest sha256, `manifest.sha256 matches: True`, identity digest, contents, self-verification PASS |
| 15–31 | Native build provenance: path, sha, size, mtime, ABI note, ELF line, Build ID, five `dt_needed` libs, 81 undefined CPython symbols, exact build command, build window, toolchain line, rustup override, `source_matches_build_inputs: True` |
| 33–41 | The eight `build_inputs_sha256` entries |
| 42–49 | Version block: Python (with build date), rustc, cargo, rustup, maturin, pytest |
| 50–52 | Commands to run and the cargo cwd |
| 54–61 | `RUN 1` header: command, cwd, empty env, UTC start `07:52:11Z` / end `07:52:13Z`, exit 0, "stdout+stderr (verbatim, merged; complete):" |
| 62–142 | The verbatim block: three `Compiling` lines, a `Finished` line reporting the test profile in 1.55s, `Running tests/byte_parity.rs (…byte_parity-b0eef8420fb18c3e)`, `running 72 tests`, 72 `test … ok` lines, the `test result: ok.` line |
| 143–145 | Blank line, blank line, separator |
| 146–148 | `VERIFY SUMMARY:`, `run 1: exit code 0; output_bytes=3010`, `C2-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the 1.85.0 pin was uncommitted at the quoted HEAD) | The header pairs `HEAD: 64fae9be…` with `pin=1.85.0` and `rustup_active_toolchain: 1.85.0…`. `git show 64fae9b:memdio-rs/rust-toolchain.toml` gives `channel = "1.79.0"`; 1.85.0 enters Git only in `dfdef82`. So the record is accurate about the dirty worktree it ran in, but — unlike the c12 record, which discloses its dirty worktree on line 3 — it presents the pin as if it were committed at that HEAD |
| D2 | Minor (a "frozen snapshot" that cannot contain the file) | Lines 8–14 present the record as part of `source-snapshot-final-s24` (`07:51:12Z`), but the file's mtime is `07:52:13.276Z`, **61.276 s later**, and it is indeed absent from both snapshot trees and both manifests (0 entries). All quoted snapshot facts are true; only the self-locating label is unfulfillable, because a snapshot cannot freeze a file written after it |
| D3 | Minor (one trailing blank line is counted) | `output_bytes=3010` equals bytes for the span `:62–:143`; the visible output ends at `:142` (`test result: ok. 72 passed …`) and measures **3,009** bytes. The single extra byte is the blank line that separates the block from the closing separator, so the recorded figure is internally consistent but its convention ("with the block's trailing blank line") is unstated |
| D4 | Informational (no raw capture behind this record) | Unlike the c12 family, c2 has **no raw log directory** — nothing under `phase5-results/` other than the three `.txt` files, so `output_bytes`, the `1.55s` compile time and the `0.04s` test time cannot be re-derived from a second artefact. The printed binary hash `byte_parity-b0eef8420fb18c3e` now names a 10:12 rebuild, which says nothing about the 07:52 binary; those runtime numbers are therefore record-only, though the shape (72 tests, 0 failures) is independently confirmed from source |
| D5 | Informational (the index row predates this file) | `phase5-results/INDEX.md:12` still describes C2 as `c2-byte_parity-{ubuntu,macos}.txt` with "macOS file **PENDING**" and does not index the 7,551 B final-freeze record at all. The row also predates the 1.85.0 toolchain fix, so it understates the current evidence even for the Ubuntu leg it names |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; the run is criterion 2's command from the right directory, exit 0 with 72 passing tests whose names
match the compiled source exactly; the snapshot, native-extension and build-input figures it quotes are
all live and correct; and its host, toolchain and version blocks match the machine character-for-character.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and
no benchmark. **Cargo was not invoked** (it would write `memdio-rs/target/`), so rust-side facts come from
the record's own bytes, the committed sources at `dfdef82`, the final-snapshot manifest and the installed
binaries' version strings. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git hash-object`, `git log`, `git rev-list`, `git show`, `git rev-parse`, `git status`, `ls`, `grep`,
`awk`, `sed`, `head`, `uname`, `cat /etc/os-release`, `readelf`, `nm`, `file`, the version commands for
rustc, cargo, rustup, maturin and python/pytest, one read-only run of the shipped
`phase5-results/source-snapshot-final-s24/verify_snapshot.py`, and `.venv/bin/python` for the manifest
parse, the byte arithmetic and the independent 72-name re-derivation. Caveats: (a) the worktree is shared
and volatile, so HEAD, status and the untracked count (4,605 at capture) are point-in-time; (b) the record
is tracked and clean in `dfdef82`, so any later edit would show in `git status`; (c) the three
pre-existing tracked modifications were unchanged before and after, and `.pytest_cache` was not touched.
