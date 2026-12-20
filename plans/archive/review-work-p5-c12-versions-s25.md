# Review — P5-C12 Versions Audit (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c12-versions-s25.md` against the live evidence and toolchain at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The values and exit codes transcribed from `phase5-results/c12-raw-versions.txt` are accurate: rustc/cargo 1.79.0, rustfmt 1.7.0-stable, clippy unavailable (exit 1), machete unavailable (exit 101), and deny unavailable (exit 101). Root-level probes currently report rustc/cargo 1.100.1 and rustfmt 1.11.0-stable. However, the project's active pinned toolchain is 1.85.0, and later canonical C12 evidence records a successful verification on that pin.

## Required changes

1. **Distinguish the host's default stable toolchain from the project's current pinned toolchain** (plan §§2–4, especially lines 14–17, 20, 24). `memdio-rs/rust-toolchain.toml` pins `1.85.0`; from `memdio-rs/`, live `rustc --version`, `cargo --version`, `rustfmt --version`, and `cargo clippy --version` report 1.85.0, 1.85.0, 1.8.0-stable, and clippy 0.1.85. The plan's 1.100.1/1.11.0 values are accurate only for probes run at the repository root, outside the nested pin. State the working directory for each probe and do not call 1.100.1 the current HEAD's project toolchain or say the evidence fails to match it without this qualification.

2. **Correct and scope the verdict about missing tools** (plan §§1, 3–4). The cited raw capture records failures for the old 1.79 toolchain; it does not establish that these tools are currently absent from the host or that all C12 version captures reflect that legacy environment. The raw capture gives clippy exit 1, machete exit 101, and deny exit 101. Current root probes find `cargo machete` 0.10.1 and `cargo deny` 0.22.3, while clippy is available with the pinned 1.85 toolchain in `memdio-rs/`. Replace “Not installed”/“not installed on the host” with what that specific capture proves: unavailable to the captured 1.79 invocation. Also note later canonical evidence `phase5-results/c12-raw-final-s24-toolchain-fix/versions.txt` and `phase5-results/c12-rust-verification-loop.txt`, which record the pinned toolchain and successful C12 verification (`C12-VERDICT=PASS`).

3. **Reconcile the cited file with the actual version-capture inventory** (plan §§1 and 4). `phase5-results/c12-raw-versions.txt` is an older Dec 16 log; it is not the only C12 version evidence. The live tree has four later `versions.txt` captures: one at `c12-raw-final-s24/` with 1.100.1 (root/default stable), and three at `c12-raw-final-s24-fix/`, `-fix2/`, and `-toolchain-fix/` with the pinned 1.85.0. Distinguish the historical 1.79 record from the later captures, and revise the conclusion that the C12 captures as a whole “reflect a legacy environment.”

## Verified command/evidence details

- `rust-toolchain.toml` pin and its approved MSRV exception are present in `memdio-rs/rust-toolchain.toml`, `rust-ai-tooling.md`, and `decisions.md` (vote `v1797491336`, Decision A). The project pin is 1.85.0, not 1.100.1.
- Current root probes confirm 1.100.1/1.100.1/1.11.0-stable; probes from `memdio-rs/` confirm 1.85.0/1.85.0/1.8.0-stable and clippy 0.1.85. Root-level machete and deny probes succeed with 0.10.1 and 0.22.3.
- The C12 reconciliation citation supports that four later captures exist and identifies their toolchains. The relevant commands are version probes; no build or benchmark was run for this review.
