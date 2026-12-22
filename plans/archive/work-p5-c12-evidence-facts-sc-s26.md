# P5 C12 — rust verification loop evidence facts (sc, s26)

**Task:** verify live that `phase5-results/c12-rust-verification-loop.txt` is 6,875 B / 107 lines with
SHA-256 prefix `743c2444`; write `plans/work-p5-c12-evidence-facts-sc-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, no test and no benchmark. Cargo was not
invoked (that would write to `memdio-rs/target/`); every claim was checked against the record's own raw
logs, the pinned revisions, the snapshot trees and the installed tool versions.
**Capture:** 2026-12-18T04:59–05:15Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c12 :N` = `phase5-results/c12-rust-verification-loop.txt`; criterion 12 =
`plans/phase5-exit-criteria.md:16`; raw logs = `phase5-results/c12-raw-final-s24-fix2/`.

---

## 0. Verdict

**The record is exactly as stated — 6,875 bytes, 107 lines, SHA-256 `743c2444…` — and every substantive
claim checks out against its own raw logs, the live tree and the installed tools: all five criterion-12
steps exit 0, the 12 input hashes match the worktree and `dfdef82` 12/12, the toolchain/workflow pins are
as described, the 115 tests decompose exactly, and the native artefact, its Build ID and the 11-test
Python parity result all match. It is also the honest version of the s24 final-evidence family: the dirty
worktree is disclosed on line 3 and the record is itself covered by the final snapshot.**

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Bytes | **6,875** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and the final-snapshot copy agree) |
| Lines | **107** (`wc -l`, `awk END{NR}`; last byte `\n`) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** (prefix `743c2444`) |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 07:46:33.457 |
| Snapshot copies | final tree **present** with sha `743c2444…`; the final manifest carries an entry for this exact path (6,875 B) as well as the pre-toolchain-fix file (23,812 B) and a nested s24 copy (10,917 B); the s24 tree holds an **older, same-named** file — 247 lines / 10,917 B / `656002ca`, `C12-VERDICT: FAIL` on rustc 1.79.0 — because that snapshot was captured at 04:34:00Z |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 6,875 B | **VERIFIED** | Four independent readings return 6,875, including the final-snapshot tree copy |
| K2 107 lines | **VERIFIED** | `wc -l` 107 and `awk END{NR}` 107; LF-terminated |
| K3 SHA-256 starts `743c2444` | **VERIFIED** | Full digest `743c2444edc7…3676fe79` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `4bc8a784…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -1` → `dfdef82`; mtime 2026-12-17 07:46:33.457Z; the record's own `Evidence generated: 2026-12-17T07:46:29Z` is 4.46 s earlier |
| K5 Snapshot placement | **VERIFIED** | Final tree contains the 6,875 B file with sha `743c2444…` and the final manifest carries an entry for this exact path; the s24 tree contains a *different* file of the same name (10,917 B, `656002ca`, FAIL, 1.79.0), so the record's own bytes are covered by the later snapshot while the earlier snapshot documents the superseded failure |
| K6 `HEAD 64fae9b` and the dirty-worktree note (`c12 :2–3`) | **VERIFIED, and correctly disclosed** | `64fae9b` (2026-12-16 13:25:25Z) was still HEAD at 07:46; `git rev-list --count 64fae9b..dfdef82` is **1** and `dfdef82` dates from 08:28:07Z (42 min later). At `64fae9b` the toolchain pins 1.79.0 with components `[rustfmt, cargo]`, `Cargo.toml` has no `rust-version` and requests pyo3 0.26, and the lock is `d16308e2…` — so the worktree really was dirty in exactly the three dimensions line 3 names (MSRV pin, lock, test source) |
| K7 Toolchain contract (`c12 :6–17`) | **VERIFIED** | `memdio-rs/rust-toolchain.toml` live has `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]` (sha `c5d4a3a3…` = record); `Cargo.toml` has `rust-version = "1.85"` and pyo3 0.29; `rustup show active-toolchain` → `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`; `rustup 1.29.3 (edbc831ce 2026-11-02)` |
| K8 Workflow pins (`c12 :10–12`) | **VERIFIED, including "no other content touched"** | `.github/workflows/rust.yml:42` and `:103` are `toolchain: "1.85.0"`; `.github/workflows/parity.yml:50` likewise. Diffing the 04:34 s24 snapshot copy against live gives **exactly 4 changed lines in rust.yml (two 1.79.0→1.85.0 pairs) and 3 in parity.yml (one pair)** — so between the snapshot and the run nothing else in either workflow changed, which is exactly the claim that the red-leg / junit / logging edits were preserved |
| K9 Dependency snapshot (`c12 :19–23`) | **VERIFIED** | Live `Cargo.lock` resolves pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend at **0.29.3**, `serde` / `serde_core` / `serde_derive` at **1.0.230**, `serde_json` at **1.0.157**; the lock's own sha256 is **`d424815f…`**, equal to line 23 and to line 27 |
| K10 The 12 input hashes (`c12 :25–37`) | **VERIFIED 12/12** | Recomputed live and at `dfdef82`: **12/12** match, and the record's 12 lines are byte-identical to `c12-raw-final-s24-fix2/input-hashes.txt` (12 entries, 1,090 B); at `64fae9b` the score is **0/12** (and `deny.toml` does not exist there at all — it is first committed in `dfdef82`), which is the expected consequence of the disclosed dirty worktree |
| K11 Versions block (`c12 :39–46`) | **VERIFIED exactly** | Live: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, `rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)`, `clippy 0.1.85 (4d91de4e48 2025-02-17)`, cargo-machete `0.10.1`, `cargo-deny 0.22.3`, `maturin 1.16.0` — all seven strings match, as does `versions.txt` |
| K12 Per-step windows and exits (`c12 :63–69`) | **VERIFIED** | `results.tsv` in the cited directory contains exactly the seven rows fmt 07:46:04–05, clippy 05–07, test 07–08, machete 08–08, deny 08–09, maturin 09–10, pytest 10–11, each with exit **0**; `start_utc.txt` 07:45:57Z and `end_utc.txt` 07:46:11Z frame them (14 s total, which the record does not restate) |
| K13 Output detail (`c12 :71–83`) | **VERIFIED against the logs** | `fmt.log` is **0 B** ("no output (clean)"); `clippy.log` is 137 B and contains only `Compiling memdio-rs v0.1.0` plus `Finished \`dev\` profile … in 2.41s` — no warning or error line, so "0 warnings, 0 errors" holds; `machete.log` contains the quoted `didn't find any unused dependencies … Good job!`; `deny.log` is 638 B with **exactly three** `warning[license-not-encountered]` blocks for `deny.toml` lines 12 (`0BSD`), 17 (`Unlicense`), 18 (`Zlib`) and the closing `advisories ok, bans ok, licenses ok, sources ok` |
| K14 Test counts (`c12 :74–81`) | **VERIFIED to the target** | `test.log` (158 lines) shows 7 targets in order lib 29, byte_parity 72, codec_roundtrip 5, dsp_parity_and_ecc 8, dsp_roundtrip 1, parity_goldens 0, doc-tests 0, each `test result: ok. N passed; 0 failed; 0 ignored`; 29+72+5+8+1 = **115**. Static cross-check without building: `src/` has 29 `#[test]` (dsp 5, lib 5, multichannel 19), `codec_roundtrip.rs` 5, `dsp_parity_and_ecc.rs` 8, `dsp_roundtrip.rs` 1, `parity_goldens.rs` 0 — every count matches |
| K15 Native binding (`c12 :85–90`) | **VERIFIED, with a benign drift** | Live `.so` sha256 **`d70bd1e9…`**, size **9,188,200**, ELF BuildID **`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`** — all three equal the record and `native-provenance.txt`; the recorded `mtime=Dec 17 07:46` is now `07:47:33` because the later toolchain-fix run rebuilt the extension at 07:47 and produced **byte-identical** output; the wheel name `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` matches `maturin-develop.log` |
| K16 Python/native parity (`c12 :92–93`) | **VERIFIED** | `pytest-native-parity.log` is 793 B and ends `11 passed in 1.38s` (exit 0 in `results.tsv`), matching line 93; the same log text is what the c3 record quotes minus the duration (c3 recorded `1.29s` in a later run) |
| K17 Raw-log citations (`c12 :99–100`) | **VERIFIED** | All seven named logs exist in `phase5-results/c12-raw-final-s24-fix2/` (`fmt` 0 B, `clippy` 137, `test` 6,549, `machete` 139, `deny` 638, `maturin-develop` 459, `pytest-native-parity` 793), plus `results.tsv` (352 B), `versions.txt` (195 B), `input-hashes.txt` (1,090 B), `native-provenance.txt` (377 B) and `start_utc.txt` / `end_utc.txt`. No directory of that name is missing a cited file |
| K18 Previous canonical file (`c12 :101–102`) | **VERIFIED, though incomplete** | `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is **23,812 B** / 531 lines, sha `d32760b8…`, in the final manifest; it records `Toolchain: stable`, `rustc 1.100.1`, `rustfmt 1.11.0-stable`, `clippy 0.1.100` and its own `C12-VERDICT=PASS` — matching "23,812 B … stable=1.100.1 … preserved". Its stated 04:36Z generation time is consistent with its per-step window ending 04:35:43Z, but the file itself never prints a generation stamp (see D3) |
| K19 Criterion 12 is five steps (`c12 :53–58`) | **VERIFIED** | Criterion: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)`. The record lists the same five in the same order, run sequentially from `memdio-rs`, then adds two complementary steps (`maturin develop --locked`, the 11-test parity run) that criterion 12 does not require |
| K20 INDEX row 12 is badly stale (new check — D4) | **VERIFIED as wrong** | `phase5-results/INDEX.md:22` still says **"PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED) … clippy, machete, deny BLOCKED (tools not installed) - criterion requires all five exit 0"**. That describes the superseded 1.79.0 FAIL record: the current file shows all five exit 0 with cargo-machete 0.10.1 and cargo-deny 0.22.3 installed |

**Count:** 20 of 20 claims verified (K13–K16 against the raw logs and the installed artefacts, K8/K10 by
snapshot-and-revision hash comparison, K14 also by static `#[test]` counting), 0 partial, 0 wrong. Five
notes (D1–D5), all Minor or informational: none of them touches the PASS verdict or the fact set.

## 1. Shape of the record (107 lines)

| Lines | Content |
|---|---|
| 1–4 | Title (REFRESHED 2026-12-17, session 24, toolchain fix); repo/branch/`HEAD 64fae9b…`; explicit dirty-worktree note; cargo working directory |
| 6–17 | Toolchain contract: pin 1.85.0, `rust-version = "1.85"`, the three workflow line references, "no other workflow content touched", the pyo3 0.29/RUSTSEC rationale and vote `v1797491336 = A`, `RUSTC_WRAPPER`/kache note, the `rustup toolchain install` command |
| 19–23 | Dependency snapshot: the five pyo3 0.29.3 crates, serde_json 1.0.154→1.0.157, serde 1.0.229→1.0.230 (yanked), lock sha256 |
| 25–37 | The 12 input hashes (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, three `src/*.rs`, two test files, deny.toml, two workflows) |
| 39–46 | Seven tool versions |
| 48–51 | Host, Debian 12, `VERSION_ID` |
| 53–60 | The five criterion commands plus maturin develop and the 11-test parity run |
| 62–69 | Results table: seven per-step UTC windows, all exit 0 |
| 71–83 | Output detail: fmt clean, clippy 2.41 s, the seven test targets and results, machete, deny with its three non-fatal warnings |
| 85–90 | Native binding: path, sha256, size 9,188,200, mtime, Build ID, wheel name |
| 92–93 | Python/native parity: `11 passed in 1.38s` |
| 95–97 | Source note about `flat_slots()` and `chunks_exact(4)` |
| 99–102 | Raw-log directory and file list; previous canonical file and its size/toolchain |
| 104–107 | Evidence generation stamp, scope (local, not CI evidence), `C12-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (source note describes a state that no recorded revision shows) | Lines 95–97 say `flat_slots()` "was rewritten from the unstable `slice::as_chunks` … to `chunks_exact(4)`". Neither the named base commit nor the 04:34 snapshot ever contains `as_chunks`: at `64fae9b` the function already uses `.chunks_exact(4)`, and the 04:34 snapshot copy (blob sha256 `1b9e82a6…`) also uses it. The committed delta from `64fae9b` is +7/−1: two comment lines, `#![allow(non_snake_case)]`, `#[allow(dead_code)]` and the closure argument rename `c` → `chunk`. So the rewrite it describes is an uncommitted, unobserved intermediate state (plausible, since `as_chunks` is unstable and would fail to compile on 1.85.0), while the *substantive* claim — stable code, same complete 4-byte slots, same trailing remainder ignored — is true of the final source |
| D2 | Minor ("re-checked unchanged after" is not evidenced in the cited directory) | Line 25 says the input hashes were "taken immediately before the checks; **re-checked unchanged after**". The cited `c12-raw-final-s24-fix2/` contains `input-hashes.txt` only (07:45:59, 12 entries) — no post-run file. The later `c12-raw-final-s24-toolchain-fix/` does have identical `input-hashes-pre.txt` / `input-hashes-post.txt` (15 entries each, byte-equal), but that is a different run with a different file list, so the claim is supported elsewhere, not by the artefacts this record points at |
| D3 | Minor (generation history is incomplete) | Lines 101–102 name one previous generation (23,812 B, stable 1.100.1), but an earlier one survives in the s24 snapshot under the *same* name: 247 lines / 10,917 B / sha `656002ca`, `C12-VERDICT: FAIL`, rustc 1.79.0, with clippy and `cargo deny check` failing. A reader reconstructing the FAIL → PASS progression from the record alone misses that step, and a reader who greps the older snapshot for this filename finds the FAIL text. Also, the "generated 2026-12-17T04:36Z" label for the 23,812 B file is not printed anywhere in that file (its per-step window ends 04:35:43Z) |
| D4 | Minor (index row contradicts the record) | `INDEX.md:22` states that clippy, machete and deny are "BLOCKED (tools not installed)" and that "criterion requires all five exit 0" — true of the 1.79.0 FAIL generation, false of the current file, whose five steps all exit 0 with the tools installed and version-pinned. It is the most misleading index row checked in this pass, because it reports the opposite verdict |
| D5 | Informational (two valid PASS generations; a byte-identical native rebuild) | Criterion 12 now has two PASS artefacts on two toolchains: the 23,812 B stable-1.100.1 record and this 6,875 B pinned-1.85.0 record. The latter is the narrower, reproducible one (exact pin, exact input hashes), and its native artefact is genuinely reproducible: the extension rebuilt at 07:47:33 during the follow-up run is **byte-identical** (sha `d70bd1e9…`, 9,188,200 B, same BuildID) to the one this record measured at 07:46 — only the mtime moved. Its `RUSTC_WRAPPER`/kache sentence describes session state and cannot be re-verified today (the variable is unset now, and no `.cargo/config.toml` exists in the repo) |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and
hash; its dirty-worktree disclosure is accurate; its 12 input hashes, three workflow line references and
toolchain/version strings all hold live and at `dfdef82`; its seven per-step windows and exits match
`results.tsv` exactly; the 115 tests decompose exactly in the log and in the static source; and the native
sha, size and Build ID match the installed extension.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and
no benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git ls-tree`, `git rev-parse`, `git rev-list`, `git show`, `git hash-object`, `git diff`, `git log`,
`git status`, `ls`, `grep`, `awk`, `od`, `sed`, `uname`, `readelf -n`, `file`, `cmp`, `rustc/cargo/rustfmt/
clippy/machete/deny/maturin/rustup --version`, `rustup show active-toolchain`, and `python3` /
`.venv/bin/python` for hash recomputation across three revisions, log-versus-record comparison and time
arithmetic. Caveats: (a) the worktree is shared and volatile, so HEAD, status and untracked counts are
point-in-time; (b) the record is tracked and clean in `dfdef82`; (c) the historical dirty states it
describes and the `RUSTC_WRAPPER`/kache setting are not reconstructible from Git, so claims about them are
checked only against the artefacts that survive; (d) the three pre-existing tracked modifications
(`decisions.md`, `memdio-issues.md`, `status.md`) were unchanged before and after this read-only pass.
