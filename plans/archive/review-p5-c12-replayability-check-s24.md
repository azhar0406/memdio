# Review — P5 C12 replayability check (s24)

**Verdict: CHANGES_REQUESTED.** The evidence inventory, command/version cross-checks, and recorded replay risks are largely accurate, but the replay procedure offers an insufficient restoration target.

## Required change

1. **Correct §6's “git at `64fae9b` or …” alternative** (`plans/work-p5-c12-replayability-check-s24.md:59,65–75`). The canonical evidence explicitly describes a **dirty worktree** at HEAD `64fae9b` (`phase5-results/c12-rust-verification-loop.txt:2–3`), so a bare checkout of that commit does not reproduce the measured inputs. I compared the commit with the recorded/live hashes: `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `src/lib.rs`, both Rust test files, and both workflow files all differ; root `deny.toml` is not even present in that commit. Require **HEAD `64fae9b` plus the complete recorded dirty input state**, or another tree proven to match all 12 entries in `c12-raw-final-s24-fix2/input-hashes.txt` (including untracked/root `deny.toml`). Do not present the commit alone as a replayable alternative. The “yes, with conditions” verdict can remain once this restoration condition is stated correctly.

## Verified

- Canonical SHA-256 is `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`; the 13 named fix2 raw files exist and its seven `results.tsv` rows all record exit 0 with the cited UTC windows.
- The five Rust command lines match the canonical COMMANDS block. The pytest `tests/` versus `../tests/` mismatch, root-only active `deny.toml`, unlabelled machete version, missing kache PATH/configuration, warm-cache timing caveat, and HEAD-drift caveat are real and usefully disclosed.
- The recorded 1.85.0 toolchain and native hash/size/Build ID agree with the live files. No cargo, build, test, benchmark, source edit, or Git mutation was performed for this review.
