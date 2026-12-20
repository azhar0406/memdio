# P5 C12 — Rust verification loop evidence facts (su, s26)

**Task:** verify live that `phase5-results/c12-rust-verification-loop.txt` is 6,875 B / 107 lines with
SHA-256 prefix `743c2444`; write `plans/work-p5-c12-evidence-facts-su-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. Cargo was used only for
`--version` probes against the pinned 1.85.0 toolchain (no compile, no `target/` write); the record's pytest
step was replayed read-only with `PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`.
**Capture:** 2026-12-18T06:05–06:16Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Tracked modifications present:
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — all from concurrent agents, none mine; the
subject file's porcelain status is empty.

**Citations.** `c12f :N` = `phase5-results/c12-rust-verification-loop.txt`; criterion 12 =
`plans/phase5-exit-criteria.md:16`; raw logs = `phase5-results/c12-raw-final-s24-fix2/`; twin =
`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt`; s24 manifest =
`phase5-results/source-snapshot-s24/manifest.json`; final manifest =
`phase5-results/source-snapshot-final-s24/manifest.json`.

---

## 0. Verdict

**The record is exactly as stated — 6,875 bytes, 107 lines, SHA-256 `743c2444…` — and it is the strongest
evidence file in the C-series.** It states its dirty worktree on line 3 (the only record in the family that
does), names the approved MSRV exception and vote id, lists a dependency snapshot with CVE/yank rationale,
records twelve input hashes, gives a seven-row results table that an independent `results.tsv` corroborates
to the second and to the exit code, prints per-step output detail whose test counts sum to 115, pins the
toolchain contract in four files that all still read `1.85.0`, and points at a non-clobber raw-log
directory that is really there. Every check passes on re-verification: fmt, clippy, test, machete and deny
all have exit 0 in the raw logs, and the installed `cargo-machete 0.10.1` / `cargo-deny 0.22.3` are present
today. Three soft spots remain: the `as_chunks` source note cannot be reconciled with Git history (no
revision ever contained it), the file overwrote a same-path generation whose verdict was **FAIL**, which
still sits in the s24 tree, and the index row still describes that older FAIL state as "clippy/machete/deny
BLOCKED (tools not installed)".**

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Bytes | **6,875** (`stat -c %s`, `wc -c`, `git cat-file -s` agree) |
| Lines | **107** (`wc -l`, `awk END{NR}`; last byte `\n`; longest line 373 chars) |
| SHA-256 | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** (prefix `743c2444`) |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 **07:46:33.457714646** (4.458 s after its own `Evidence generated: 07:46:29Z`) |
| Snapshot copies | final tree **present, `cmp`-identical** and final manifest 1 entry (6,875 B, `743c2444`); s24 tree holds a **different, older** 10,917 B file at the same path |
| Shape | 22 lines of toolchain contract + dependency snapshot, 12 input hashes, 6 versions, 4 host lines, 5 commands, 7 results rows, 7 output-detail blocks, native block, parity line, source note, log pointer, superseded pointer, scope, verdict |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 6,875 B | **VERIFIED** | `stat`, `wc -c` and `git cat-file -s HEAD:` all return 6,875 |
| K2 107 lines | **VERIFIED** | `wc -l` 107, `awk END{NR}` 107; LF-terminated |
| K3 SHA-256 starts `743c2444` | **VERIFIED** | Full digest `743c2444…3676fe79`; `git hash-object` reproduces blob `4bc8a784…` |
| K4 Tracked, committed, clean | **VERIFIED** | Sole commit `dfdef82`; porcelain empty; mtime 07:46:33.458Z |
| K5 Final-snapshot placement | **VERIFIED** | `source-snapshot-final-s24/tree/…` holds the 6,875 B copy, `cmp` identical; the final manifest lists it once (6,875 B, `743c2444`). Written 4 m 38.5 s before the 07:51:12Z capture |
| K6 The s24 copy at the same path is a different file | **VERIFIED (this is D2)** | `source-snapshot-s24/tree/…` is **10,917 B**, sha `656002ca`, mtime 04:00:20, and its own text reads "Criterion-12 gate: FAIL … `C12-VERDICT: FAIL`" with a `deny.toml:16` deserialize error. The s24 manifest lists that 10,917 B object; the final manifest lists both it (as the tree copy) and this 6,875 B file |
| K7 Criterion 12's five commands (`c12f :54–58`) | **VERIFIED** | `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`, "sequential, from memdio-rs/, all with the pinned 1.85.0 toolchain" — exactly criterion 12's chain, in order, in the right directory |
| K8 Results table (`c12f :63–69`) vs `results.tsv` | **VERIFIED to the second** | Seven rows, all exit 0: fmt 07:46:04–05, clippy 05–07, test 07–08, machete 08–08, deny 08–09, maturin 09–10, pytest 10–11. `results.tsv` carries the same seven steps with the same UTC windows and `0` in the exit column; `start_utc.txt` 07:45:57Z and `end_utc.txt` 07:46:11Z bracket the 14 s window |
| K9 `test` counts (`c12f :71–78`) | **VERIFIED** | Seven `test result: ok.` lines, 29 / 72 / 5 / 8 / 1 / 0 / 0 = **115 passed**, 0 failed, 0 ignored; the raw `test.log` has the identical seven lines with the same per-suite durations (0.01 / 0.04 / 0.06 / 0.15 / 0.16 / 0.00 / 0.00 s) |
| K10 Versions block (`c12f :40–46`) | **VERIFIED exactly** | Under the 1.85.0 pin: `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, `rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)`, `clippy 0.1.85 (4d91de4e48 2025-02-17)`, `cargo-machete 0.10.1`, `cargo-deny 0.22.3`, `maturin 1.16.0` — all reproduced live and recorded in `versions.txt` |
| K11 The twelve input hashes (`c12f :26–37`) | **VERIFIED 12/12, three revisions** | Recomputed: **12/12** live, **12/12** at `dfdef82`, **0/12** at `64fae9b`. Paths: `memdio-rs/{Cargo.toml,Cargo.lock,build.rs,rust-toolchain.toml,src/lib.rs,src/dsp.rs,src/multichannel.rs,tests/byte_parity.rs,tests/dsp_parity_and_ecc.rs}`, `deny.toml`, `.github/workflows/{rust,parity}.yml` |
| K12 Toolchain contract (`c12f :8–12`) | **VERIFIED in all four files** | `memdio-rs/rust-toolchain.toml` has `channel = "1.85.0"` (exact), `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]`; `memdio-rs/Cargo.toml` has `rust-version = "1.85"`; `.github/workflows/rust.yml:42` and `:103` and `.github/workflows/parity.yml:50` all read `toolchain: "1.85.0"` |
| K13 MSRV exception record (`c12f :6,:14`) | **VERIFIED** | `decisions.md:190` is the `v1797491336` entry and `:205` heads "Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)"; the toolchain file itself documents the pyo3 0.29 / RUSTSEC-2026-0176·0177 reason |
| K14 Native block (`c12f :86–90`) | **VERIFIED, with a stale mtime** | The installed `.so` is sha256 `d70bd1e9…8bfd6a5`, size **9,188,200**, Build ID `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` — exactly as printed. Its live mtime is **07:47:33**, one minute after the record's `mtime=Dec 17 07:46` (a second, byte-identical rebuild, D4) |
| K15 Python/native parity step (`c12f :93`) | **VERIFIED** | Raw `pytest-native-parity.log` ends `11 passed in 1.38s` with 11 dots and exit 0; my replay of the same command returned **rc 0, 11 passed** (1.95 s) |
| K16 Host block (`c12f :48–51`) | **VERIFIED** | `uname` tokens match live; `/etc/os-release` gives `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` and `VERSION_ID="12"` |
| K17 `HEAD 64fae9be…` + dirty-worktree disclosure (`c12f :2–3`) | **VERIFIED and exceptional** | `git rev-list --count 64fae9b..dfdef82` = 1 and `dfdef82` is 41 m 33.5 s after this file, so `64fae9b` was HEAD; line 3 states "dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag" — the only C-series record that discloses this instead of implying a clean tree |
| K18 Raw-log directory (`c12f :99–100`) | **VERIFIED** | `phase5-results/c12-raw-final-s24-fix2/` contains exactly the promised artefacts: `fmt.log` (0 B), `clippy.log` (137), `test.log` (6,549), `machete.log` (139), `deny.log` (638), `maturin-develop.log` (459), `pytest-native-parity.log` (793) plus `results.tsv`, `versions.txt`, `input-hashes.txt`, `native-provenance.txt`, `start_utc.txt`, `end_utc.txt` |
| K19 Superseded-file pointer (`c12f :101–102`) | **VERIFIED** | The twin exists: 531 lines / **23,812 B**, sha `d32760b8`, and its own version block reads `rustc 1.100.1 (20ddd0171 2026-11-25)` / `cargo 1.100.1`, matching "stable=1.100.1"; it is a final-manifest entry (23,812 B, `d32760b8`) |
| K20 The source note (`c12f :95–97`) | **PARTIAL (this is D1)** | The claim "flat_slots() was rewritten from the unstable slice::as_chunks … to chunks_exact(4); semantics unchanged" is true only in its second half. **No revision of `memdio-rs/tests/byte_parity.rs` ever contained `as_chunks`** (`git log --all -S as_chunks` returns only `dfdef82`, where the token appears inside the explanatory comment); `64fae9b` already used `.chunks_exact(4)`. The real `64fae9b→dfdef82` delta is the comment, a closure rename, `#![allow(non_snake_case)]` and `#[allow(dead_code)]` |
| K21 `C12-VERDICT=PASS` and scope (`c12f :104–107`) | **VERIFIED consistent** | The five criterion steps all exit 0 in `results.tsv` and the raw logs, so the PASS verdict follows from the artefacts; the scope line ("Not CI evidence (criterion 13)") is the correct limitation — no CI run backs it |

**Count:** 21 claims — **20 verified, 1 partial (K20), 0 wrong**. Six notes (D1–D6): four Minor, two
informational.

## 1. Structure of the record (107 lines)

| Lines | Content |
|---|---|
| 1–4 | Title (criterion 12, refreshed s24 toolchain fix), repo/branch/HEAD, dirty-worktree disclosure, cargo working directory |
| 6–18 | Toolchain contract: pin, profile/components, `rust-version`, the three workflow lines, untouched-content note, pyo3/RUSTSEC rationale, vote id, rustup install command |
| 20–23 | Dependency snapshot: pyo3 0.29.3, serde_json 1.0.154→1.0.157, serde 1.0.229→1.0.230, `Cargo.lock` sha |
| 25–37 | Twelve input hashes, declared as taken before the checks and re-checked unchanged after |
| 39–46 | Versions: rustc, cargo, rustfmt, clippy, cargo-machete, cargo-deny, maturin |
| 48–51 | Host: uname, `PRETTY_NAME`, `VERSION_ID` |
| 53–59 | The five commands plus the two follow-up steps (maturin develop, pytest) |
| 61–69 | Results table with the seven UTC windows and exit codes |
| 71–78 | Output detail: fmt clean, clippy counts, seven `test result: ok.` lines, machete, deny |
| 80–90 | Native binding: path, sha, size, mtime, Build ID, wheel |
| 92–93 | Python/native parity: `11 passed in 1.38s` |
| 95–97 | Source note (`as_chunks` → `chunks_exact`), see D1 |
| 99–102 | Raw-log directory and previous canonical file |
| 104–107 | Generation stamp, scope, `C12-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | Minor (the source note misdescribes the edit) | Line 95 says `flat_slots()` "was rewritten from the unstable slice::as_chunks (not stable at 1.85.0) to chunks_exact(4)". Git cannot corroborate it: no revision of the file ever contained `as_chunks`, `64fae9b` already used `.chunks_exact(4)` with `.map(\|c\| [c[0], c[1], c[2], c[3]])`, and the actual `64fae9b→dfdef82` change is a comment, a closure rename to `chunk`, `#![allow(non_snake_case)]` and `#[allow(dead_code)]` — which is what makes the file clippy-clean under `-D warnings`. "Semantics unchanged" is accurate; the rewrite story is not checkable and reads as if the 1.85.0 pin forced a code change it did not |
| D2 | Minor (the path overwrote a FAIL generation) | The 04:34 snapshot captured a **different** file at this exact path: 10,917 B, sha `656002ca`, verdict `C12-VERDICT: FAIL`, whose denial came from `deny.toml:16` ("failed to deserialize config"). It still exists in `source-snapshot-s24/tree/…` and as a final-manifest entry, but the record names only the later `pre-toolchain-fix` twin (`c12f :101`) and says nothing about this earlier, same-path FAIL — so a reader who follows the s24 manifest finds a contrary record with no explanation |
| D3 | Minor (the index row still describes the FAIL generation) | `phase5-results/INDEX.md:22` marks criterion 12 "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)**" and adds "clippy, machete, deny BLOCKED (tools not installed) - criterion requires all five exit 0". That is the 04:00 state, not this one: the record shows all five exit 0 and the tools are installed (`cargo machete --version` → 0.10.1, `cargo deny --version` → cargo-deny 0.22.3). The index never mentions the PASS record |
| D4 | Minor (the native mtime field is no longer live) | The record prints `mtime=Dec 17 07:46` for the `.so` rebuilt inside the run. The installed binary now reads **07:47:33.473**, one minute later: the c2/c3 toolchain-fix step rebuilt it again from the same inputs, byte-identically (same sha `d70bd1e9…`, same Build ID `142fc95a…`, same 9,188,200 B). The hash claim therefore still holds; only the mtime column has drifted |
| D5 | Informational (the twin's own generation stamp cannot be reconciled from disk) | The record says the previous canonical file was "generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain". The toolchain part is right (its version block shows `rustc 1.100.1`, `cargo 1.100.1`), but the file's mtime is **07:44:35**, 3 h 08 m after that stamp — it was evidently written or re-saved when it was preserved, so the printed generation time is not the file's timestamp |
| D6 | **Informational (positive: the reference model for the family)** | Disclosure (dirty worktree on line 3), rationale with the approving vote id, a dependency snapshot naming the CVEs and the yanked version, twelve pre/post input hashes, a results table backed by an independent `results.tsv`, per-step output whose counts sum to 115, native provenance, a real non-clobber log directory, a named superseded twin and an explicit "not CI evidence" scope. Nothing in the C2/C3/C5/C6/C7 records comes close to this auditability |

None of the notes changes the fact set: size, line count and hash are exact; the five criterion commands all
exit 0 in an independent results file; the 115 test counts, the twelve input hashes and the toolchain
contract all reproduce; the native binding and the 11-test parity follow-up are byte- and result-accurate;
and the file is present in the final snapshot tree and manifest. The defects are provenance detail (D1,
D5), path hygiene (D2) and a stale index (D3).

## 3. Read-only statement

Only this report file was written inside the repo; no Git mutation, no network call, no build and no
benchmark. Cargo was invoked **only** as `rustup run 1.85.0`/global `--version` probes (rustc, cargo,
clippy, rustfmt, machete, deny), which compile nothing and write no `target/` artefacts; `cargo fmt`,
`clippy`, `test`, `machete` and `deny` were **not** re-run (the raw logs were read instead). Facts came from
`stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`, `git hash-object`, `git log`, `git
rev-list`, `git show`, `git diff`, `git grep`, `git rev-parse`, `git status`, `git branch`, `cmp`, `ls`,
`grep`, `awk`, `sed`, `head`, `tail`, `uname`, `cat`, `readelf`, version probes for rustc, cargo, clippy, rustfmt, machete and deny, one read-only
pytest replay (`PYTHONDONTWRITEBYTECODE=1 -p no:cacheprovider`), and `.venv/bin/python` for manifest
parsing, byte arithmetic and hash comparison. Caveats: (a) the worktree is shared and volatile, so HEAD,
status and the untracked count (4,714 at capture) are point-in-time; (b) the record is tracked and clean in
`dfdef82`, so any later edit would show in `git status`; (c) the three pre-existing tracked modifications
were unchanged before and after and `.pytest_cache` was not touched (mtime still 2026-12-16 18:17:44).
