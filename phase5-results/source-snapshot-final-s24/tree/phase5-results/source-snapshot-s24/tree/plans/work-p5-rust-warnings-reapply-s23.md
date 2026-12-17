# P5-RUST-WARNINGS-REAPPLY — report (session 23, 2026-12-17)

## Task
Reapply the source warning fixes from `plans/work-p5-c12-source-s23.md` that
were reported reverted: dsp.rs unused import, lib.rs `mut ang` / unused `n` in
decode_segment, byte_parity.rs dead_code + non_snake_case allowances, and
verify root `deny.toml` against the report. Read `rust-ai-tooling.md` first.
No git-mutating commands. Run `cd memdio-rs && cargo fmt --check && cargo test --locked`.

## Findings — all four fixes are PRESENT in the current working tree
(inspection 2026-12-17: the fix content is verified present in the working
tree; at session end the three files show as ` M` against HEAD 64fae9b —
the fixes are uncommitted working-tree changes, staged via
plans/work-p5-commit-plan-s23.md. The shared worktree churned under
concurrent agents, so content was verified directly rather than via git
state):

1. `memdio-rs/src/dsp.rs` — zero occurrences of `MC3M_CHANNELS`; only
   `use crate::multichannel::mc3m_bytes_to_slots;` remains in that import
   region. The unused import is gone.
2. `memdio-rs/src/lib.rs` — twiddle factors use immutable bindings
   (`let ang = ...` at L451 and L811; no `let mut ang`); no unused `let n`
   inside `decode_segment` (L483); the `let n` bindings at L407/L430/L806 are
   each consumed. A forced full recompile emits no unused-variable warnings.
3. `memdio-rs/tests/byte_parity.rs` — file-level `#![allow(non_snake_case)]`
   (L19) and targeted `#[allow(dead_code)]` on the golden `description`
   metadata field (L37-38) present; test names unchanged.
4. Root `deny.toml` matches the report: advisories v2; bans
   multiple-versions=warn, wildcards=deny, highlight=all; licenses v2 with an
   explicit allow-list (0BSD, Apache-2.0, Apache-2.0 WITH LLVM-exception,
   MIT, MIT/Apache-2.0, Unicode-3.0, Unlicense, Zlib), confidence 0.93;
   sources: unknown-registry=deny, unknown-git=deny, crates.io canonical
   registry only, `allow-git = []`. No blanket exceptions.

## Verification (exact commands, only those required)
- `cd memdio-rs && cargo fmt --check` — exit 0 (PASS).
- `cd memdio-rs && cargo test --locked` after `touch src/dsp.rs src/lib.rs
  tests/byte_parity.rs` (forced recompile so warnings could not be hidden by
  the cache): **zero** `warning:` lines, `Compiling memdio-rs v0.1.0`
  observed, results: 29 + 72 + 5 + 8 + 1 = 115 passed, 0 failed, 0 ignored.
- `cargo clippy --all-targets -- -D warnings` remains BLOCKED on this host
  (clippy not installed for the pinned 1.79.0 toolchain) — same limitation the
  original report recorded; toolchain was not switched.

## Edits made by this task
None needed: the reapply was already in effect. Only this report was written
besides the other s23 task reports. No git checkout/reset/restore/stash/clean
/switch/commit commands were run.

## Follow-up finding (from the concurrent phase5_verify.sh run, 03:3x UTC)
The now-live `cargo deny check` rejects `"MIT/Apache-2.0"` in the deny.toml
license allow-list (`error[custom]: invalid character(s)`, cargo-deny
0.22.3 — `/` is not valid in an SPDX identifier; the file matches the
original report's quoted list, but that list itself is invalid for 0.22.x).
Verified fix: deleting that single entry makes
`cargo deny check licenses bans sources` exit 0 (only
`license-not-encountered` warnings; `MIT` and `Apache-2.0` are already
allowed separately). The clippy leg failure in the same run was a transient
compiler-daemon Broken-pipe (no findings); a plain rerun is required to
close criterion-12.

