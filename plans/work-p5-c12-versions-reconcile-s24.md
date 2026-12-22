# P5 C12 versions.txt reconciliation (s24)

**Task:** locate the `versions.txt` entries under `phase5-results`, state which commands produced
each, their timestamps, and reconcile their differing toolchain versions (1.100.1 vs 1.85.0) to the
toolchain pin (1.85.0).

**Mode:** READ-ONLY. No evidence, source, or Git file was modified; only this report was written. Tool
version probes were run in read-only `--version` mode from two working directories to demonstrate
pin resolution. No build, benchmark, or toolchain change.

**Bottom line:** there are **four** `versions.txt` files (task's "both" refers to the two distinct
toolchain families): one at **04:35Z records floating `stable` = 1.100.1**; three from **07:43–07:47Z
record the pinned **1.85.0** toolchain. The 1.100.1 capture predates the approved MSRV exception
(vote v1797491336, Decision A) that re-pinned the project to 1.85.0; it is preserved historical
evidence, not a competing claim. The canonical evidence (loop file + toolchain-fix capture) is the
1.85.0 set.

---

## 1. Inventory — all four `versions.txt` and their producing commands

All paths under `phase5-results/`. Each was produced by a `--version` probe set captured into
`versions.txt` at the start of the corresponding C12 verification run.

| capture dir | UTC window (`start_utc.txt`–`end_utc.txt`) | versions.txt mtime | toolchain recorded | producing commands (reconstructed from file format) |
|---|---|---|---|---|
| `c12-raw-final-s24/` | `04:35:18Z`–`04:35:31Z` (chain `04:35:39Z`–`04:35:43Z`) | 04:35:18Z | **1.100.1** (floating stable) | `uname -a`; `cat /etc/os-release` (PRETTY_NAME/NAME/VERSION_ID); `rustc --version`; `cargo --version`; `rustfmt --version`; `cargo clippy --version`; `cargo machete --version`; `cargo deny --version` — run from the **repo root**, where `rust-toolchain.toml` is not in scope, so rustup selects default `stable` (1.100.1). Emits `key: value` lines under `== host ==`/`== versions ==`. |
| `c12-raw-final-s24-fix/` | `07:43:32Z`–`07:44:14Z` | 07:45:19Z | **1.85.0** (pinned) | `rustc --version`; `cargo --version`; `rustfmt --version`; `cargo clippy --version`; `cargo machete --version`; `cargo deny --version`; `maturin --version` — bare version lines, no host/UTC. Run from a directory where the pin resolves (1.85.0). |
| `c12-raw-final-s24-fix2/` | `07:45:57Z`–`07:46:11Z` | 07:45:59Z | **1.85.0** (pinned) | Same probe set as `-fix/`. Its `versions.txt` is byte-identical to `-fix/` (both sha `9bfff425…`, 195 B). This run's results (L63–69 windows 07:46:04–07:46:11Z) are the values transcribed into the canonical `c12-rust-verification-loop.txt`. |
| `c12-raw-final-s24-toolchain-fix/` | `07:47:22Z`–`07:47:48Z` (build `07:47:29Z`–`07:47:33Z`) | 07:47:22Z | **1.85.0** (pinned) | `rustc --version`; `cargo --version`; `rustfmt --version`; `cargo clippy --version`; `cargo machete --version`; `cargo deny --version`; `maturin --version`; `python --version` — plus `branch`, `head`, `utc_start`, `host`, `hostname`, `os`, `pwd`, and an explicit `toolchain=1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')` line. Emits `key=value` lines. This is the richest, canonical raw capture. |

**Snapshot copies:** all four live `versions.txt` match their counterparts in
`phase5-results/source-snapshot-final-s24/tree/phase5-results/` byte-for-byte (sha checked this
audit), so the captures are preserved in the final frozen snapshot.

**Note on commands:** the exact shell redirection is not stored inside `versions.txt` itself (no file
named `loop.txt` exists; commands for the five-step chain live in `results.tsv` and the loop file).
The producing commands above are reconstructed from each file's literal `key: value` / bare-line /
`key=value` format and the tool-version probe set prescribed by
`plans/work-p5-rerun-checklist-s23.md:38` and `plans/phase5-ci-evidence-plan.md:74` (`rustc
--version` / `cargo --version` etc.). The task's provenance question is answered by format + content +
directory context, not by a stored command log.

---

## 2. The two toolchain families, side by side

| tool | 04:35Z capture (`c12-raw-final-s24`) | 1.85.0 captures (`-fix`, `-fix2`, `-toolchain-fix`) |
|---|---|---|
| rustc | 1.100.1 (20ddd0171 2026-11-25) | 1.85.0 (4d91de4e4 2025-02-17) |
| cargo | 1.100.1 (3acc79c0c 2026-11-05) | 1.85.0 (d73d2caf9 2024-12-31) |
| rustfmt | 1.11.0-stable (20ddd01716 2026-11-25) | 1.8.0-stable (4d91de4e48 2025-02-17) |
| clippy | 0.1.100 (20ddd01716 2026-11-25) | 0.1.85 (4d91de4e48 2025-02-17) |
| machete | 0.10.1 | 0.10.1 |
| deny | cargo-deny 0.22.3 | cargo-deny 0.22.3 |
| maturin | absent | 1.16.0 |
| host | Linux a7yr9xquq7 … Debian 12 | same host; toolchain-fix also records OS/hostname/branch/head |

The differing tools are exactly the four toolchain-bound ones (rustc/cargo/rustfmt/clippy); the
independent helper tools (machete 0.10.1, deny 0.22.3) match across captures, confirming this is a
**toolchain-version** difference, not a different tool set.

---

## 3. Provenance reconciliation to the pin (1.85.0)

**Root cause of the split — working directory / rustup override:**

- `memdio-rs/rust-toolchain.toml` pins `channel = "1.85.0"` (exact, not floating `stable`), with
  `profile = "minimal"` and components rustfmt/cargo/clippy. rustup applies the pin only when the
  current directory is `memdio-rs/` (or below).
- **Read-only probe performed for this report:** from the **repo root**
  (`/home/node/work/memdio`), `rustc --version` → `1.100.1` and `cargo --version` → `1.100.1`;
  from **`memdio-rs/`**, `rustc --version` → `1.85.0`, `cargo --version` → `1.85.0`, `rustfmt
  --version` → `1.8.0-stable`, `cargo clippy --version` → `0.1.85`. This exactly reproduces the two
  families and explains the 04:35Z capture's 1.100.1 values: those `--version` probes ran **from the
  repo root**, outside the pin's scope. The 07:43–07:47Z captures ran where the pin resolves.
- The toolchain-fix `versions.txt` states this explicitly:
  `toolchain=1.85.0-x86_64-unknown-linux-gnu (overridden by '…/memdio-rs/rust-toolchain.toml')`.

**Decision authority:** the re-pin to 1.85.0 is an approved exception —
`decisions.md` §"Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)" pins
Rust 1.85.0 in `rust-toolchain.toml`, `rust-version = "1.85"` in `Cargo.toml`, and both
`.github/workflows/rust.yml` / `parity.yml`. It was required because pyo3 0.29 (fix for
RUSTSEC-2026-0176/0177) needs rustc ≥ 1.83; the revert-to-pyo3-0.26 option was rejected.

**Chronology:** 04:35Z capture on floating stable 1.100.1 → approved MSRV exception and re-pin to
1.85.0 → 07:43Z, 07:45Z, 07:46Z, 07:47Z re-captures on the pinned 1.85.0 toolchain. The canonical
loop file (`c12-rust-verification-loop.txt`, generated 07:46:29Z) records the 1.85.0 versions
(L40–45), `C12-VERDICT=PASS`, and preserves the earlier run as
`PREVIOUS CANONICAL FILE: …/c12-rust-verification-loop-pre-toolchain-fix-s24.txt (23,812 B,
generated 2026-12-17T04:36Z on the stable=1.100.1 toolchain; preserved)` (L101–102).

**Canonical choice:** the 1.85.0 captures are canonical and authoritative because they match the
approved pin and the criterion-12 verification loop; the 04:35Z 1.100.1 capture is retained,
correctly labelled, historical evidence. There is no contradiction to resolve — only a documented
before/after toolchain change. `plans/work-p5-evidence-header-audit-s24.md:163–165` and
`plans/work-p5-c12-evidence-header-check-fix-s24.md` §4 already classify it this way.

---

## 4. Additional notes / limitations

- The earlier historical file `phase5-results/c12-raw-versions.txt` (2026-12-16 18:16Z) records yet
  an older toolchain (rustc/cargo 1.79.0 with failed clippy/machete/deny probes) and is out of this
  task's scope; mentioned only to avoid confusion.
- Capture commands are reconstructed from file format and the prescribed probe set (§1 note); the
  files do not embed their own shell command line. The tool version values themselves were
  re-probed live in this audit and reproduce both families.
- Tool version probes were read-only; no `rustup` change, build, or benchmark was performed.
- No source, evidence, or Git file was changed.

---

## 5. Conclusion

Four `versions.txt` files exist under `phase5-results`: one 04:35Z capture on floating `stable`
**1.100.1** (produced by `--version` probes from the repo root, outside the pin's scope) and three
07:43–07:47Z captures on the pinned **1.85.0** toolchain (probes from `memdio-rs/`, where
`rust-toolchain.toml channel = "1.85.0"` applies). The split is fully explained by rustup pin
resolution plus the approved MSRV exception (v1797491336 Decision A). The 1.85.0 captures —
especially `c12-raw-final-s24-toolchain-fix/versions.txt` and the canonical loop file — are
authoritative; the 1.100.1 capture is preserved pre-fix history, not a conflict. Read-only; no
mutations.

---

*Prepared for P5-C12-VERSIONS-RECONCILE (s24). Read-only; no build, no benchmark.*
