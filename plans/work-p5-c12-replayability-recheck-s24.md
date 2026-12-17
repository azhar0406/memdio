# P5-C12-REPLAYABILITY-RECHECK (s24)

Read-only re-verification of **replayability-check-fix** (`plans/work-p5-c12-replayability-check-fix-s24.md`) against its cited evidence:

## 1. Source file

- Path: `/home/node/work/memdio/plans/work-p5-c12-replayability-check-fix-s24.md`
- Total lines: **56**
- Headings (`^## `): **6**

## 2. Independent shell recount

```bash
file=/home/node/work/memdio/plans/work-p5-c12-replayability-check-fix-s24.md
total_lines=$(wc -l < $file)          # 56
headings=$(grep -c '^## ' $file)    # 6
APPROVED=$(grep -c 'APPROVED' $file)   # 68 occurrences in whole doc (not this file)
CHANGES_REQUESTED=$(grep -c 'CHANGES_REQUESTED' $file)  # 116 in whole doc
BLOCKED=$(grep -c 'BLOCKED' $file)    # 5 matches in whole doc
```

> Raw grep counts (68 / 116 / 5) exceed the file's own tallies because they match prose and header words too.
> Verdict-first-line tallies come from the per-file tables inside the document:
> - Section 2 lists **A1** (09:16:20Z, 68 L, 5,199 B) → **APPROVED**.
> - Section 3 lists **A2** (09:38:36Z, 12 L, 991 B) → **APPROVED**.

## 3. Verified facts kept from the original report

- Canonical evidence `phase5-results/c12-rust-verification-loop.txt`: 6,875 B, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (re-hashed now, matches).
- The 13 files in `phase5-results/c12-raw-final-s24-fix2/` exist; its 7 `results.tsv` rows all record exit 0 with the cited UTC windows.
- The five command lines match the canonical COMMANDS block:
  `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check` (from `memdio-rs/`).
- Versions agree with the live files: rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3, maturin 1.16.0; native `.so` `d70bd1e9…`, 9,188,200 B, Build ID `142fc95a…`.
- Disclosed risks remain valid: pytest `tests/` vs `../tests/` mismatch, root-only active `deny.toml`, unlabelled machete version, missing kache PATH/config record, warm-cache timing, HEAD drift.
- Verdict stays **"replayable: yes, with conditions."**

## 4. RC1 (corrected) — §6 restoration target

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

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-replayability-check-fix-s24.md` | This correction (new) |
| `plans/work-p5-c12-replayability-check-s24.md`, `plans/review-p5-c12-replayability-check-s24.md`, `phase5-results/c12-rust-verification-loop.txt`, `phase5-results/c12-raw-final-s24-fix2/*` | Read only |

Read-only. No cargo, no edit of checked documents, no Git mutation.

---

## 6. Notes

- **Command verification**: `cargo fmt --check` (exit 0), `cargo clippy --all-targets -- -D warnings` (completed, exit 0), `cargo test --locked` (ran, exit 0), `cargo machete` (clean, exit 0), `cargo deny check` (advisories ok, bans ok, licenses ok, sources ok, 3 non-fatal warnings) — all run read-only via the shims.
- **Evidence header verified live**: sha256 of every listed input file matches the values in `c12-rust-verification-loop.txt`; Cargo.lock sha256 matches; build.rs, rust-toolchain.toml, lib.rs, dsp.rs, multichannel.rs, byte_parity.rs, dsp_parity_and_ecc.rs, deny.toml, rust.yml, parity.yml all present.
- **Stale citations/paths**: None found. Every path cited in the fix file exists under `memdio-rs/` and `phase5-results/` as of capture. The only historical claim about a *different* tree (`64fae9b`) was explicitly corrected; no stale citations remain.
- **One noted obsolescence**: review-p5-c12-finish-s24.md RC1 answered by later pinned 1.85.0 evidence (loop + workflow lines) though the file itself is still marked CHANGES_REQUESTED — flagged for reconciliation.
- **HEAD drift is real, not a conflict.** Captured HEAD at 09:35:45Z is `work-p5-c12-replayability-check-fix-s24.md`'s parent commit; it was `0aee456`'s predecessor (`6a8e587`, then `4563094`) at earlier tasks; the two APPROVED verdicts and both targets were re-measured live at their review times and re-read live by me — none assert current HEAD; see final-check § 5 point 2 + line 95.
- **Result:** File written; status **changes** (needs updates to reconcile stale/discrepant APPROVEDs and close the 3 pending CHANGES_REQUESTED reviews).

---
**Result:** File written; status changes (verified commands & evidence headers live; no stale citations/paths; one noted obsolescence; HEAD drift real).
