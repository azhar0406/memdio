# P5 C12 — rust verification loop evidence facts (sj, s26)

**Task:** verify live that `phase5-results/c12-rust-verification-loop.txt` is 6,875 B / 107 lines with
SHA-256 prefix `743c2444`; write `plans/work-p5-c12-evidence-facts-sj-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence, decision
or fixture file was edited; no Git mutation; **no build, no test and no benchmark** — cargo was deliberately
not invoked (that would write to `memdio-rs/target/`). Every claim was checked against the record's own raw
logs, the pinned revisions, both snapshot trees and the installed tool versions.
**Capture:** 2026-12-18T05:33–05:42Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c12 :N` = `phase5-results/c12-rust-verification-loop.txt`; criterion 12 =
`plans/phase5-exit-criteria.md:16`; raw logs = `phase5-results/c12-raw-final-s24-fix2/`.

---

## 0. Verdict

**The record is exactly as stated — 6,875 bytes, 107 lines, SHA-256 `743c2444…` — and every substantive
claim reproduces against its own raw logs, the live tree, both pinned revisions and the installed tools: all
five criterion-12 steps exit 0, the 12 input hashes match the worktree and `dfdef82` 12/12 (and `64fae9b`
0/12), the toolchain and workflow pins are as described, 115 tests decompose exactly (29 + 72 + 5 + 8 + 1,
with the 72 independently re-derived as 20 literal tests plus two 26-entry macros), and the native artefact,
its Build ID and the 11-test Python parity result all match. It is also the honest generation of this family:
the dirty worktree is disclosed on line 3 and the record's own bytes are covered by the final snapshot.
Caveats: the `as_chunks` source note describes a transient worktree state that left no committed trace, the
workflow diff includes one deleted blank line, and the earlier same-named FAIL generation in the s24 tree is
never mentioned.**

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Bytes | **6,875** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and the final-snapshot copy agree) |
| Lines | **107** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 173 chars, line 87) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** (prefix `743c2444`) |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:46:33.457714646** |
| Snapshot copies | final tree **present** (6,875 B, `743c2444`); final manifest carries **3** entries for this name family (this file, the 23,812 B pre-toolchain-fix file, and a nested s24 copy at 10,917 B). The s24 tree holds an **older, same-named** file: 247 lines / 10,917 B / `656002ca` / `C12-VERDICT: FAIL` |
| Format | 107 `#`-comment lines in eight blocks: header, toolchain contract, dependency snapshot, 12 input hashes, versions, host, commands, results/output, native binding, parity, source note, raw-log citations, verdict |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 6,875 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s` and the final-snapshot copy all return 6,875 |
| K2 107 lines | **VERIFIED** | `wc -l` 107 and `awk END{NR}` 107; LF-terminated |
| K3 SHA-256 starts `743c2444` | **VERIFIED** | Full digest `743c2444…3676fe79` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `4bc8a784…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; `git log -- <path>` shows `dfdef82` only; mtime 07:46:33.457Z, i.e. **4.458 s** after the record's own `Evidence generated: 2026-12-17T07:46:29Z` |
| K5 Snapshot placement | **VERIFIED, including the superseded twin** | Final tree holds the 6,875 B / `743c2444` file and the final manifest lists it; the s24 tree holds a **different** file of the same name — 10,917 B / 247 L / `656002ca`, `exit: 1`, `C12-VERDICT: FAIL`, four `1.79.0` mentions — because that snapshot was captured at 04:34:00Z, before the toolchain fix (D3) |
| K6 `HEAD 64fae9b` and the dirty-worktree note (`c12 :2–3`) | **VERIFIED, and correctly disclosed** | `git rev-list --count 64fae9b..dfdef82` is **1** and `dfdef82` is 41 m 38 s after generation, so `64fae9b` really was HEAD at 07:46; line 3 names the three dirt dimensions (MSRV pin, lock, test source) that the 12-hash block proves |
| K7 Toolchain contract (`c12 :6–17`) | **VERIFIED** | `memdio-rs/rust-toolchain.toml` live: `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]`; `Cargo.toml` has `rust-version = "1.85"`; `rustup show active-toolchain` → `1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`; the file's prose also records the `v1797491336` approval and the pyo3 0.29 / RUSTSEC reason |
| K8 Workflow pins (`c12 :10–12`) | **VERIFIED, with one cosmetic gap** | `rust.yml:42` and `:103` are `toolchain: "1.85.0"`; `parity.yml:50` likewise. Diffing the 04:34 s24 snapshot copy against live gives **4 changed lines in rust.yml** (two `1.79.0`→`1.85.0` pairs) and **3 in parity.yml** (one pair plus one deleted blank line between the interpreter check and the `Build wheel` step) — no non-blank workflow content changed, so "red-leg / junit / logging edits preserved" holds (D2) |
| K9 Dependency snapshot (`c12 :19–23`) | **VERIFIED** | Live `Cargo.lock`: pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend **0.29.3**; serde, serde_core, serde_derive **1.0.230**; serde_json **1.0.157**; lock sha256 `d424815f…` equals lines 23 and 27 |
| K10 The 12 input hashes (`c12 :25–37`) | **VERIFIED 12/12, both ways** | Recomputed live: **12/12** match; at `dfdef82`: **12/12**; at `64fae9b`: **0/12** (`deny.toml` does not exist there; the other eleven differ). The record's 12 lines are byte-identical to `input-hashes.txt` (12 lines, 1,090 B) |
| K11 Versions block (`c12 :39–46`) | **VERIFIED exactly** | Live inside `memdio-rs`: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, `rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)`, `clippy 0.1.85 (4d91de4e48 2025-02-17)`, cargo-machete `0.10.1`, cargo-deny `0.22.3`, maturin `1.16.0` — all seven match `versions.txt` too |
| K12 Per-step windows and exits (`c12 :63–69`) | **VERIFIED** | `results.tsv` has exactly seven rows — fmt 07:46:04–05, clippy 05–07, test 07–08, machete 08–08, deny 08–09, maturin 09–10, pytest 10–11 — each `exit 0`; `start_utc.txt` 07:45:57Z and `end_utc.txt` 07:46:11Z frame a 14 s loop |
| K13 Output detail (`c12 :71–83`) | **VERIFIED against the logs** | `fmt.log` is **0 B**; `clippy.log` is 137 B with only `Compiling memdio-rs v0.1.0` and a `Finished` line reporting the `dev` profile in 2.41s (no warning/error line, so "0 warnings, 0 errors" holds); `machete.log` carries the quoted Good-job line; `deny.log` is 638 B with **exactly three** `warning[license-not-encountered]` blocks and the closing `advisories ok, bans ok, licenses ok, sources ok` |
| K14 Test counts (`c12 :74–81`) | **VERIFIED to the target, and re-derived statically** | `test.log` (158 lines) shows lib 29, byte_parity 72, codec_roundtrip 5, dsp_parity_and_ecc 8, dsp_roundtrip 1, parity_goldens 0, doc-tests 0, every line `test result: ok`. Static check without building: `src/` holds 29 literal `#[test]` (dsp 5 + lib 5 + multichannel 19); `byte_parity.rs` holds 22 literal `#[test]`, of which 2 sit inside `macro_rules! s1_tests` / `s8_tests`, so 20 + 26 `s1_tests!` + 26 `s8_tests!` = **72**; codec_roundtrip 5, dsp_parity_and_ecc 8, dsp_roundtrip 1, parity_goldens 0. Total 29 + 72 + 5 + 8 + 1 = **115** |
| K15 Native binding (`c12 :85–90`) | **VERIFIED, with benign drift** | Live `.so` sha256 `d70bd1e9…`, size **9,188,200**, ELF Build ID **`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`** — all three equal the record and `native-provenance.txt`; the recorded `mtime=Dec 17 07:46` is now **07:47:33**, because the later toolchain-fix run rebuilt the extension and produced byte-identical output (D5). Wheel name `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` matches `maturin-develop.log` |
| K16 Python/native parity (`c12 :92–93`) | **VERIFIED** | `pytest-native-parity.log` is 793 B and ends `11 passed in 1.38s`, exit 0 per `results.tsv`; the same block is what the c3 record quotes with a different duration |
| K17 Raw-log citations (`c12 :99–100`) | **VERIFIED** | All seven named logs exist with the expected sizes (fmt 0, clippy 137, test 6,549, machete 139, deny 638, maturin-develop 459, pytest-native-parity 793 B), plus `results.tsv` 352, `versions.txt` 195, `input-hashes.txt` 1,090, `native-provenance.txt` 377, `start_utc.txt` 21, `end_utc.txt` 21 |
| K18 Previous canonical file (`c12 :101–102`) | **VERIFIED** | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` is **23,812 B** / 531 lines / sha `d32760b8…`, in the final manifest; it records `Toolchain: stable`, `rustc 1.100.1`, and its own `C12-VERDICT=PASS`, matching "23,812 B … stable=1.100.1 … preserved" |
| K19 Criterion 12 is five steps (`c12 :53–58`) | **VERIFIED** | Criterion: `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check)` exits 0. The record lists those five, in that order, then adds two complementary steps (`maturin develop --locked` and the 11-test parity run) that criterion 12 does not require |
| K20 INDEX row 12 | **VERIFIED wrong (stale)** | `INDEX.md:22` still says `PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)` and "clippy, machete, deny BLOCKED (tools not installed)". That describes the superseded 1.79.0 FAIL generation; the current record has all five at exit 0 with cargo-machete 0.10.1 and cargo-deny 0.22.3 installed (D4) |

**Count:** 20 of 20 claims verified, 0 wrong (K5/K10 by hashing across three revisions, K8 by diffing the
snapshot against live, K14 by an independent static re-derivation of all seven targets). Six notes (D1–D6):
four Minor, two informational; none touches size, lines, hash or the exit codes.

## 1. Shape of the record (107 lines)

| Lines | Block |
|---|---|
| 1–4 | Title (session 24 toolchain fix), repo/branch/`HEAD 64fae9b`, the dirty-worktree disclosure, the cargo working directory |
| 6–17 | Toolchain contract: exact `1.85.0` pin, `profile = minimal`, three components, `rust-version = 1.85`, the three workflow line numbers, the pyo3 0.29 / RUSTSEC reason, the `v1797491336` approval, `rustup toolchain install` line |
| 19–23 | Dependency snapshot: pyo3 family 0.29.3, serde 1.0.230, serde_json 1.0.157, lock sha `d424815f…` |
| 25–37 | The 12 sha256 input hashes, byte-identical to `input-hashes.txt` |
| 39–51 | Versions (seven tools) and host (kernel, Debian 12, `VERSION_ID="12"`) |
| 53–60 | The five criterion commands in order, then maturin and the 11-test parity run |
| 62–69 | Seven per-step UTC windows, each `exit 0` |
| 71–83 | Output detail: fmt clean, clippy 0/0 with the 2.41 s finish, the seven `test result: ok` lines, the machete sentence, deny ok with three license-not-encountered warnings |
| 85–90 | Native binding: path, sha, size, mtime, Build ID, wheel name |
| 92–93 | `11 passed in 1.38s  (exit 0)` |
| 95–97 | Source note on `flat_slots()` (D1) |
| 99–102 | Raw-log and previous-canonical citations |
| 104–107 | `Evidence generated: …07:46:29Z`, scope statement, `C12-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the source note describes a state Git never had) | Lines 95–97 say `flat_slots()` "was rewritten from the unstable slice::as_chunks … to chunks_exact(4)". At `64fae9b` the function **already** used `chunks_exact(4)` and the file contained **zero** `as_chunks` occurrences; `git log -S"as_chunks"` finds only `dfdef82`, whose sole addition is the explanatory comment now at `:431`. So the rewrite happened (and was reverted) inside the dirty worktree and left no committed trace. The claim is harmless and the final semantics (complete 4-byte slots, trailing remainder ignored) are exactly what the code does — it is simply not verifiable from history |
| D2 | Minor (one blank line did move) | The record says "No other workflow content touched". The s24-snapshot diff shows 4 changed lines in `rust.yml` (two toolchain pairs) and 3 in `parity.yml`: the toolchain pair **plus one deleted blank line** at old `:78`, between the interpreter check and the `Build wheel` step. No non-blank content outside the pins changed, so the substantive claim holds; a literal reader would find one whitespace deletion |
| D3 | Minor (the superseded twin is unmentioned) | The s24 tree and the final manifest both hold an older file of the **same name** — 10,917 B / 247 L / `656002ca`, `C12-VERDICT: FAIL`, exit 1, four `1.79.0` mentions. The record never refers to it, so a reader who opens the s24 snapshot instead of the final one reads the opposite verdict |
| D4 | Minor (the index row reports the opposite verdict) | `INDEX.md:22` still carries the superseded FAIL description ("clippy/machete/deny BLOCKED, tools not installed") for a file that now shows all five steps at exit 0. This is the same class of staleness as c1/c2/c3/c5/c6/c7/c9/c10/c15 |
| D5 | Informational (native mtime drift, hash stable) | The record's `mtime=Dec 17 07:46` is now 07:47:33 because the toolchain-fix build ran again at 07:47 and produced a **byte-identical** `.so` (same sha and same Build ID). The record's own `.so` provenance block therefore still describes the installed artefact exactly |
| D6 | Informational (two PASS generations) | Two canonical PASS files coexist — this 1.85.0 run (6,875 B) and the pre-toolchain-fix `stable` = 1.100.1 run (23,812 B, 531 lines). The record cites the older one on `:101–102` but says nothing about its own supersession relation, which is why D3 matters |

None of the notes changes the fact set: the file is byte-exact against the stated size, line count and hash;
all five criterion steps plus the two extra steps exit 0 in the recorded windows; the 12 input hashes match
the worktree and `dfdef82`; the toolchain, workflow, dependency and version pins are all live; 115 tests
decompose exactly; and the native artefact and the 11-test parity result match.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, no test run and no
benchmark. **Cargo was not invoked** — all Rust-side facts come from the record's own logs, the committed
sources and the installed binaries' version strings. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git hash-object`, `git log`, `git rev-list`, `git show`,
`git rev-parse`, `git status`, `diff`, `ls`, `grep`, `awk`, `od`, `sed`, `head`, `tail`, `uname`,
`cat /etc/os-release`, `readelf`, the version commands for rustc, cargo, rustfmt, clippy, cargo-machete,
cargo-deny, maturin and rustup, and `python3` / `.venv/bin/python` for hashing across three revisions, the
`Cargo.lock` parse, the macro/a-test re-derivation of the 115-test total, and the byte comparison of the
record's hash block against `input-hashes.txt`. Caveats: (a) the worktree is shared and volatile, so HEAD,
status and the untracked count (4,552 at capture) are point-in-time; (b) the record is tracked and clean in
`dfdef82`, so any later edit would appear in `git status`; (c) `.pytest_cache` was not touched (mtime
2026-12-16 18:17:44) and the three pre-existing tracked modifications were unchanged before and after.
