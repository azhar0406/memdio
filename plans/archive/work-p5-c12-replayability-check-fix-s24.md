# WORK (fix) — P5 C12 replayability check (session 24)

**Task:** correct §6 of `plans/work-p5-c12-replayability-check-s24.md` per `plans/review-p5-c12-replayability-check-s24.md` (CHANGES_REQUESTED).
**Mode:** READ-ONLY. No cargo, no build, no test, no benchmark, no source edit, no Git mutation.
**Date:** 2026-12-17T09:35:45Z · **Branch:** `phase5-parity` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Verified facts kept from the original report

- Canonical evidence `phase5-results/c12-rust-verification-loop.txt`: 6,875 B, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (re-hashed now, matches).
- The 13 files in `phase5-results/c12-raw-final-s24-fix2/` exist; its 7 `results.tsv` rows all record exit 0 with the cited UTC windows.
- The five command lines match the canonical COMMANDS block:
  `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check` (from `memdio-rs/`).
- Versions agree with the live files: rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0; native `.so` `d70bd1e9…`, 9,188,200 B, Build ID `142fc95a…`.
- Disclosed risks remain valid: pytest `tests/` vs `../tests/` mismatch, root-only active `deny.toml`, unlabelled machete version, missing kache PATH/config record, warm-cache timing, HEAD drift.
- Verdict stays **"replayable: yes, with conditions."**

## 2. RC1 (corrected) — §6 restoration target

**Old §6 wording:** "With the same tree (`git` at `64fae9b` or the working tree whose hashes match), …"

**Why it is wrong:** the canonical evidence header, lines 2-3, describes a **dirty worktree** at HEAD `64fae9b` ("dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag"). A bare checkout of `64fae9b` is a clean tree and does not reproduce the measured inputs.

**Independently rechecked now** (compare each recorded hash with `git show 64fae9b:<path>`):

| Input | Differs from 64fae9b |
|---|---|
| `memdio-rs/Cargo.toml`, `Cargo.lock`, `build.rs`, `rust-toolchain.toml` | yes |
| `memdio-rs/src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs` | yes |
| `memdio-rs/tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs` | yes |
| `.github/workflows/rust.yml`, `parity.yml` | yes |
| `deny.toml` (root) | yes — **absent** at `64fae9b` |

All 12 entries of `c12-raw-final-s24-fix2/input-hashes.txt` differ; 0 are the same.

**Corrected §6:**

> Replay against **HEAD `64fae9b` plus the complete recorded dirty input state** (the 12 files listed in `phase5-results/c12-raw-final-s24-fix2/input-hashes.txt`, including the untracked/root `deny.toml`), or against any other tree proven to match all 12 recorded hashes. A clean checkout of `64fae9b` alone is **not** a replayable alternative. The live worktree hashes matched all 12 entries at check time; note that HEAD has since moved, so the worktree is the reliable holder of the recorded state, not the commit.

With that tree, 1.85.0 installed, the kache shim `PATH` and `.venv` present:

```bash
cd memdio-rs
cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked \
  && cargo machete && cargo deny check
```

Expected: each step exit 0, 115 tests passing, machete clean, deny "advisories ok, bans ok, licenses ok, sources ok" with 3 non-fatal license-not-encountered warnings (0BSD, Unlicense, Zlib).

## 3. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-replayability-check-fix-s24.md` | This correction (new) |
| `plans/work-p5-c12-replayability-check-s24.md`, `plans/review-p5-c12-replayability-check-s24.md`, `phase5-results/c12-rust-verification-loop.txt`, `phase5-results/c12-raw-final-s24-fix2/*` | Read only |

Read-only. No cargo, no edit of checked documents, no Git mutation.
