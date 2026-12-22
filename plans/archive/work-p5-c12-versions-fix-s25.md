# P5 C12 versions audit — corrected (s25)

**Objective:** Reconcile the legacy C12 version log with the host-default toolchain, the project's
pinned toolchain, and the later C12 version captures. This report corrects
`plans/work-p5-c12-versions-s25.md` against `plans/review-work-p5-c12-versions-s25.md`.

**Mode and scope:** Read-only artifact audit. This file is the only write. No source, evidence,
decision, or other plan file was changed; no Git mutation, build, test, or benchmark was run. Version
values below are either transcribed from the cited captures or reported by the cited review's
directory-scoped probes. Historical capture details are not claims of a fresh execution.

## 1. Historical 1.79 capture: exactly what it establishes

`phase5-results/c12-raw-versions.txt:1–28` is an older tool-version capture. It records:

| Probe in that capture | Recorded output | Supported conclusion |
|---|---|---|
| `rustc --version` / `cargo --version` | 1.79.0 / 1.79.0 (both exit 0) | Those commands resolved to Rust 1.79.0 in that capture. |
| `cargo fmt --version` | rustfmt 1.7.0-stable (exit 0) | rustfmt 1.7.0 was available for that 1.79 invocation. |
| `cargo clippy --version` | “cargo-clippy” not installed for toolchain `1.79.0-x86_64-unknown-linux-gnu` (exit 1) | Clippy was unavailable to that captured 1.79 toolchain invocation. This does not establish host-wide or current unavailability. |
| `cargo machete --version` | no such Cargo command (exit 101) | Machete was unavailable to that captured command environment. This does not establish host-wide or current unavailability. |
| `cargo deny --version` | no such Cargo command (exit 101) | Deny was unavailable to that captured command environment. This does not establish host-wide or current unavailability. |

Do **not** rewrite or normalize this historical record: its failures belong to the specific
captured 1.79 environment. In particular, replace the original report's phrase “not installed on
the host” with “unavailable to the captured 1.79 invocation” wherever referring to these failures.

## 2. Keep root/default probes separate from the project pin

The host's default stable selection and the project's Rust toolchain are different observations.
At the repository root, outside `memdio-rs/`, the review reports live probes of rustc 1.100.1,
cargo 1.100.1, and rustfmt 1.11.0-stable at its reviewed snapshot (HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`). Those are **root/default stable** values; they are
not the project's current pinned toolchain and must not be described as such.

`memdio-rs/rust-toolchain.toml:8–20` sets an exact `1.85.0` channel, including rustfmt, cargo, and
clippy components. The review's probes run from `memdio-rs/` report rustc 1.85.0, cargo 1.85.0,
rustfmt 1.8.0-stable, and clippy 0.1.85. The active project pin and its approved MSRV exception
are also documented in `phase5-results/c12-rust-verification-loop.txt:6–17` and `:39–45`.

| Probe location / evidence | Rust tools | Additional C12 tools | Interpretation |
|---|---|---|---|
| Repository root, outside nested project pin (live probes as recorded by `plans/review-work-p5-c12-versions-s25.md:4–5,17–19`) | rustc/cargo 1.100.1; rustfmt 1.11.0-stable | root probes find cargo-machete 0.10.1 and cargo-deny 0.22.3 | Host-default stable environment; useful context, not the C12 project pin. |
| `memdio-rs/` (live probes as recorded by the review, `:4–5,17–19`) | rustc/cargo 1.85.0; rustfmt 1.8.0-stable; clippy 0.1.85 | The project pin supplies clippy; machete and deny are available in the successful C12 capture | Project's active pinned toolchain. |
| Canonical C12 run, from `memdio-rs/` (`phase5-results/c12-rust-verification-loop.txt:4,39–45,53–67,99–107`) | rustc/cargo 1.85.0; rustfmt 1.8.0; clippy 0.1.85 | cargo-machete 0.10.1; cargo-deny 0.22.3 | Recorded five required C12 steps all exited 0; the artifact records `C12-VERDICT=PASS`. This is historical evidence, not a new run in this audit. |

The recorded C12 loop notes three non-fatal license-not-encountered warnings for the 0BSD,
Unlicense, and Zlib allowances (`c12-rust-verification-loop.txt:83`); “PASS” does not mean
warning-free.

## 3. Reconciled C12 version-capture inventory

The old root-level `phase5-results/c12-raw-versions.txt` is not the complete C12 version history.
The review identifies four later `versions.txt` captures. Their contents distinguish one
root/default stable capture from three captures reporting the project pin:

| Capture | Recorded toolchain facts | Scope and interpretation |
|---|---|---|
| `phase5-results/c12-raw-final-s24/versions.txt:6–12` | rustc/cargo 1.100.1; rustfmt 1.11.0; clippy 0.1.100; machete 0.10.1; deny 0.22.3 | Later root/default stable capture; it is not evidence that the nested project pin is 1.100.1. |
| `phase5-results/c12-raw-final-s24-fix/versions.txt:1–7` | rustc/cargo 1.85.0; rustfmt 1.8.0; clippy 0.1.85; machete 0.10.1; deny 0.22.3 | Later capture using the pinned project toolchain. |
| `phase5-results/c12-raw-final-s24-fix2/versions.txt:1–7` | rustc/cargo 1.85.0; rustfmt 1.8.0; clippy 0.1.85; machete 0.10.1; deny 0.22.3 | Later capture using the pinned project toolchain. |
| `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt:1–16` | rustc/cargo 1.85.0; rustfmt 1.8.0; clippy 0.1.85; machete 0.10.1; deny 0.22.3; records `pwd=/home/node/work/memdio` and the nested 1.85.0 override | Later version probe records root invocation directory while Rust resolves the nested pin for the C12 project; its exact path and override are explicit in the capture. The canonical loop separately records cargo steps running from `memdio-rs/`. |

Thus the four later captures are **not all legacy** and are not all root-default probes: one records
the host-default 1.100.1 toolchain, while three record the project's 1.85.0 pin. The old 1.79
capture preserves a separate, historical tool-availability gap. Later canonical evidence shows the
required C12 tooling available and the five-step gate recorded successful on 1.85.0. Preserve the
captures as distinct observations; do not infer that the old 1.79 failures describe the current
host, the pinned project environment, or every C12 version capture.

## 4. Corrected conclusion

The original conclusion that the C12 `versions.txt` captures “reflect a legacy environment” is
overbroad and is withdrawn. The Dec 16 `c12-raw-versions.txt` is a historical 1.79 record with
clippy, machete, and deny unavailable to those specific commands. The later inventory contains a
root/default stable 1.100.1 capture and three pinned 1.85.0 captures. The project's configured pin
is 1.85.0, and the canonical local C12 evidence records all five required steps exiting zero on
that toolchain. Root-level 1.100.1 is not a mismatch with the project's pin; it is a separate
directory/toolchain observation. This reconciliation documents evidence only and performs no fresh
version probe or C12 replay.

## 5. Review corrections applied

1. Explicitly separated repository-root/default stable observations from the nested `memdio-rs/`
   project pin and stated the working directory for each.
2. Scoped the legacy tool gaps to the captured 1.79 invocation; removed claims of host-wide
   absence and included the later availability and successful canonical C12 result.
3. Reconciled all four later `versions.txt` captures, distinguishing the one 1.100.1 root/default
   capture from the three 1.85.0 pinned captures, and withdrew the claim that all captures are
   legacy.

**Sources:** `plans/review-work-p5-c12-versions-s25.md:3–16`; the source file and four later
captures listed above; `memdio-rs/rust-toolchain.toml:8–20`; `phase5-results/c12-rust-verification-loop.txt:4,39–45,53–67,83,99–107`.
