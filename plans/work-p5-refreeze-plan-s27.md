# Phase 5 re-freeze plan after the Python fallback fix — s27 (read-only)

**Task:** plan the Phase 5 evidence re-freeze for the worktree state that now contains the authorized
fallback ECC fix (`memdio_rs/__init__.py`) and the README API-scope correction
(`memdio-rs/README.md`), driven by `plans/work-p5-evidence-staleness-s27.md`,
`plans/work-p5-final-freeze-s24.md`, `plans/review-p5-final-freeze-s24.md`,
`phase5-results/INDEX.md` and `plans/work-p5-c16-completion-plan-s24.md`.
**Mode:** READ-ONLY planning. This file is the only write; no evidence/source/index/decision edit, no
snapshot build, no test, build or benchmark, no Git mutation. Every command below is a **future**
procedure for an authorized execution session.
**Capture:** 2026-12-18 · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · shared, actively written worktree.

## 0. Bottom line

- The worktree differs from `phase5-results/source-snapshot-final-s24` in **8** of its 1,542 entries
  and **0** snapshot entries are missing. Two are the change under test; six are concurrent drift.
- The fix is **authorized**: `decisions.md:223` (v1797581928, 2026-12-18, Option A) directs the
  `memdio_rs/__init__.py` `ecc_decode` alignment with native Rust per PARITY S4/S7/N2, with no
  exception; the README edit implements the D5 documentation correction.
- Rust inputs and the native `.so` are byte-identical to the s24 snapshot, so **no maturin rebuild**
  is needed; the re-freeze is Python-side evidence plus a new snapshot identity.
- **11 criteria** need new evidence (c1, c3–c11, c15), **3 can stay frozen** (c2, c12, c14) on a
  proof of input equality, **c13 is blocked** (CI-only and the fix is uncommitted; a commit/push is
  user-gated under D-003), and **c16 is a manual completion**, not a re-run.
- A new snapshot must be built by a reviewed builder that does not exist yet (`§6`), and must pin the
  two source hashes, the exact 8-entry drift set, the unchanged Rust/`.so` state, the toolchain and
  the evidence-artifact hashes — with the manifest digest anchored out-of-band.

## 1. Live source state to be frozen

Verified by hashing every s24 manifest entry against the live worktree (`sha256` + size):

| Path | Live | s24 snapshot | Delta |
|---|---|---|---|
| `memdio_rs/__init__.py` | 567 L · 24,432 B · `79db5302d717…e6ee4` | `3ba5d3b04489751a…` (12,748 B) | **the fix** (+198/−13; GF division, poly multiply/eval, Berlekamp–Massey RS decode) |
| `memdio-rs/README.md` | 77 L · 3,048 B · `f5c67967dc6e…7dea2` | `fbf6e9ee8eac2390…` (2,760 B) | **D5 doc correction** (+12/−4: `memdio_rs_native`, superset wording) |
| `decisions.md` | changed | — | +26 lines incl. v1797581928 (D3 fix) and v1797565949 (C3 offsets) |
| `memdio-issues.md` | changed | — | concurrent (+2) |
| `plans/phase5-exception-ledger.md` | changed | — | +8/−4: E2 closed; the D3/D5 note at `:19` is **stale** (still says PENDING) |
| `phase5-results/source-snapshot-s24-verify-v2.py` | changed | — | concurrent verifier edit |
| `plans/phase5-ci-capture-recipe-fix-s24.md` | changed | — | concurrent |
| `status.md` | changed | — | concurrent (+2,426) |

Unchanged and therefore not rebuild inputs (0 mismatches across the snapshot's Rust entries):
`memdio-rs/src/{lib,dsp,multichannel,ecc,…}.rs`, `memdio-rs/Cargo.toml`, `Cargo.lock`,
`rust-toolchain.toml`, `deny.toml`. Native extension live hash =
`d70bd1e9…d6a5` = snapshot `native.sha256` (`phase5-results/source-snapshot-final-s24/manifest.json`
`native.sha256`; `work-p5-final-freeze-s24.md:40-49`) → **no rebuild**, keep the existing `.so` for
the paired c3/c8 proof.

Membership drift: live `git ls-files` = **3,550** tracked and `--others --exclude-standard` =
**4,914** untracked, versus 1,542 snapshot entries (527 tracked + 1,014 untracked at s24). Most of the
growth is `plans/**` session artifacts; this is a scope decision for §6, not an error.

One correction to the staleness report: it records "10,917 B / 656002ca" for the nested copy and
"6,875 B / 743c2444" for the live C12 file; both reproduce in the snapshot tree, and the live file is
unchanged since (the C12 pins still match). No C12 action follows from the Python fix.

## 2. Disposition matrix (c1–c16)

| C | Current evidence | Consumed inputs | Disposition | New artifact (non-clobbering) |
|---|---|---|---|---|
| 1 | `c1-goldens-check.txt`, `-s24`, `-final-s24` | `gen_parity_goldens.py` imports `memdio_rs` (`memdio-rs/tests/gen_parity_goldens.py:63-70`); the rewritten GF/poly code runs on the encode side | **REGENERATE** | `c1-goldens-check-refreeze-s27.txt` |
| 2 | `c2-byte-parity-final-s24.txt`, `c2-byte-parity-s24.txt`, `c2-byte_parity-ubuntu.txt` | `cargo test --test byte_parity` (Rust only); Rust inputs identical to s24 | **FROZEN** (keep `-final-s24`) | — |
| 3 | `c3-native-python-byte-parity-final-s24.txt`, `-s24.txt`, `c3-native-python-byte-parity.txt` | test treats `memdio_rs` as fallback authority (`tests/test_native_python_byte_parity.py:5-8,38`) and compares it to native | **REGENERATE** | `c3-native-python-byte-parity-refreeze-s27.txt` |
| 4 | `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt` | imports `memdio_rs` (`tests/test_codec_parity_matrix.py:36`) | **REGENERATE (both legs)** | `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}-refreeze-s27.txt` |
| 5 | `c5-codec-determinism-s24.txt` (one local leg; 16-cell matrix absent) | fallback + native determinism | **REGENERATE (both legs)**; matrix cells stay absent | `c5-codec-determinism-local-debian-py3.11-USE_RUST{0,1}-refreeze-s27.txt` |
| 6 | `c6-loader-pipeline-parity-s24.txt` | loader + fallback | **REGENERATE (both legs)**; matrix cells stay absent | `c6-loader-pipeline-parity-local-debian-py3.11-USE_RUST{0,1}-refreeze-s27.txt` |
| 7 | `c7-optout-leg-s24.txt` | `USE_RUST=0` fallback matrix + determinism | **REGENERATE**; 8-cell matrix stays absent | `c7-optout-leg-local-debian-py3.11-refreeze-s27.txt` |
| 8 | `c8-native-green-run.txt`, `c8-red-leg-scratch-venv.txt` | full native green run + scratch red leg | **REGENERATE the pair** (must pair with the new c3) | `c8-native-green-run-refreeze-s27.txt`, `c8-red-leg-scratch-venv-refreeze-s27.txt` |
| 9 | `c9-no-tolerance-grep.txt` | test files only (unchanged) | **REGENERATE (pin-only)** | `c9-no-tolerance-grep-refreeze-s27.txt` |
| 10 | `c10-no-pymc-grep.txt` | tests + `PARITY.md` (unchanged) | **REGENERATE (pin-only)** | `c10-no-pymc-grep-refreeze-s27.txt` |
| 11 | `c11-no-conditional-ecc-grep.txt` | `memdio/core/encoder.py` (unchanged) | **REGENERATE (pin-only)** | `c11-no-conditional-ecc-grep-refreeze-s27.txt` |
| 12 | `c12-rust-verification-loop.txt` (+ pre-toolchain historical) | Rust inputs; 13 pins match current bytes | **FROZEN** | — |
| 13 | absent (`c13-parity-ci-run.json`) | CI matrix at a committed SHA | **BLOCKED** (uncommitted fix; commit/push user-gated) | `c13-parity-ci-run-<sha>.json` only after authorization |
| 14 | `c14-phase4-schema-fixture.json` | committed Phase 4 fixtures (unchanged) | **FROZEN** (optional cheap re-pin) | — |
| 15 | `c15-parity-doc-set-equality.txt` | `PARITY.md` + `tests/test_*parity*.py` names (unchanged) | **REGENERATE (pin-only)** | `c15-parity-doc-set-equality-refreeze-s27.txt` |
| 16 | `phase5-results/c16-divergence-review.md` (truncated: 243 LF + unterminated L244, 15,496 B, `f8c77bdc…c1da`) | manual code-path review | **MANUAL COMPLETION** | `c16-divergence-review-completion-s27.md` |

Totals: **11 regenerate**, **3 stay frozen**, **1 blocked**, **1 manual**.