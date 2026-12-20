# Review — P5 tool-versions audit fix (s24)

**Verdict: APPROVED.** The revised audit addresses all three required changes of
`plans/review-p5-tool-versions-audit-s24.md` plus both non-blocking wording notes, and every
live claim was re-verified.

## Required change 1 — toolchain story corrected (§1)

- `rust-toolchain.toml`: `channel = "1.85.0"` (exact), profile minimal, components
  rustfmt/cargo/clippy, header recording the approved MSRV exception (vote v1797491336, option A)
  — verified verbatim.
- `Cargo.toml`: `rust-version = "1.85"` with the pyo3-0.29/1.83 comment — verified (L7–8).
- Workflows: `toolchain: "1.85.0"` at rust.yml:42, rust.yml:103, parity.yml:50 — all three
  confirmed; the fix's "parity.yml DOES hardcode the toolchain" correction of the original audit's
  "relies on setup-python" claim is right.
- `decisions.md` v1797491336 (L190–203): Decision A, "Vote 7 A vs 2 C (one deleted voter
  abstains)" — matches the fix's citation exactly.
- pyo3 0.29.3 `rust_version = 1.83` — confirmed via `cargo metadata` (not just the Cargo.toml
  comment), so "pyo3 0.29 cannot build under 1.79.0" is sound.
- **The 1.85.0-pin vs 1.100.1-execution tension is surfaced, not hidden:** canonical
  `c12-rust-verification-loop.txt` records rustc/cargo 1.85.0 (L40–41); the preserved
  pre-fix snapshot records 1.100.1 (L36–37); `c2-byte-parity-s24.txt` records 1.100.1 (L7–8).
  Mtimes 07:46 / 07:44 / 06:51 match the fix's table; the c12 file's own "generated 04:36Z on
  stable=1.100.1; preserved" note (L102) is quoted correctly. The fix's characterization —
  canonical c12 is 1.85.0, only the pre-fix snapshot and the separate c2 file are 1.100.1 — is
  accurate and corrects the original review's looser "c12 evidence records 1.100.1" framing.

## Required change 2 — blank-line finding withdrawn (§2)

- `yaml.safe_load(parity.yml)` → parses cleanly, `jobs: ['parity']` — reproduced.
- The git diff confirms the fix's description: a blank line is **removed** after the
  interpreter-guard step and the real changes are the toolchain bump, `shell: bash` +
  `set -euo pipefail` hardening, and new steps — not a stray empty step. The remaining blank line
  (L60) sits between steps, legal YAML. The original §6.1 "git checkout" fix is correctly
  rejected on both counts.

## Required change 3 — missing pins re-attributed (§3)

- `Cargo.lock`: pyo3 **0.29.3**, flate2 **1.1.11**, pyo3-build-config **0.29.3** — all confirmed;
  `grep -c 'name = "maturin"' Cargo.lock` = 0.
- maturin installed via pip in the workflows: parity.yml:57 (`pip install maturin pytest`) and
  rust.yml:106 (`pip install --upgrade pip maturin`) — both confirmed at the cited lines.
- `uv.lock` grep for the four names = **0** — confirmed; "expected absent from the PyPI lock" is
  the right verdict for all four.

## Wording notes (§4) and retained sections (§5)

- The pip/setuptools/wheel and python-interpreter rows are restated as "not applicable to uv.lock"
  rather than "assumed resolved" — matches the review's note.
- Retained numpy/scipy marker pairs verified in `uv.lock` (numpy 2.4.6 <3.12 / 2.5.5 ≥3.12;
  scipy 1.17.1 <3.12 / 1.18.1 ≥3.12) and the 16-cell parity matrix (os × 3.11–3.14 × rust 0/1,
  L35–37) — accurate.

## Notes (non-blocking)

- The fix's open item (re-stamp c2 byte-parity under 1.85.0 or record the 1.100.1 run as
  explicitly pre-pin) is a genuine, well-scoped follow-up — consistent with the C1/C2 rerun
  review's disposition that the 06:51Z file is historical/unattributed.
- The fix cites "crates.io registry metadata" for pyo3's rust_version; the local `cargo metadata`
  confirms the same value, so the claim holds without network.

*Read-only review; no source/workflow edits, no Git mutations, no benchmarks.*
