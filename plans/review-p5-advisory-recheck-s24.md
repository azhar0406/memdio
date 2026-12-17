# Review - P5 C12 advisory recheck (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p5-advisory-recheck-s24.md` against `work-p5-c12-advisory-disposition-s23.md`, `work-p5-c12-toolchain-fix-s24.md`, decision `v1797491336`, `memdio-rs/Cargo.lock` and `deny.toml`. Read-only; no Cargo command run.

## Verified live

- **Cargo.lock sha256** `d424815f...cea95` matches the report exactly.
- **Locked versions:** pyo3 stack all `0.29.3`; `serde_json 1.0.157`; `serde`/`serde_core`/`serde_derive` all `1.0.230`. Match the report.
- **Five historical IDs** (`RUSTSEC-2026-0176/0177/0649/0650/0659`) are exactly those in the s23 disposition; its fixed-version notes (pyo3 >= 0.29.0; serde_json >= 1.0.157, 0659 >= 1.0.156/157) match the current lock.
- **deny.toml:** `[advisories] version = 2`, no `ignore` entries, no RUSTSEC IDs. `unknown-registry`/`unknown-git` denied, crates.io allowed. License allowlist includes 0BSD/Unlicense/Zlib.
- **Both final deny logs:** zero `RUSTSEC-` lines, each ends `advisories ok, bans ok, licenses ok, sources ok`; `results.tsv` deny exit `0` (fix2 07:46:08-09Z; toolchain-fix 07:47:45-46Z). The 3 `license-not-encountered` warnings are correctly characterized as unused-allowance warnings, not advisory exceptions or failure.
- **Toolchain/MSRV:** `rust-toolchain.toml` channel `1.85.0`; crate `rust-version = "1.85"`. `decisions.md` records v1797491336 Decision A (7 A vs 2 C) and the MSRV exception - correctly distinguished as an MSRV exception, not a RUSTSEC exception.

## Notes

- The report is honest about limits: it reconciles historical artifacts and lock/config evidence, makes no fresh-database claim, and correctly states the s23 failure table is superseded. Option B (revert to pyo3 0.26.x + advisory exceptions) was rejected and is not the current state.
- No required changes.
