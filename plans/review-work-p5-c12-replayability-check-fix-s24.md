# Review — P5 C12 replayability check fix, s24

**Verdict: APPROVED.** The replacement no longer treats a clean `64fae9b` checkout as sufficient: it requires the recorded dirty state, or a tree matching the 12 recorded input hashes, plus the documented environment conditions.

## Verified

- The canonical evidence records a dirty worktree and has SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`.
- All 12 recorded paths match the live hashes; 11 differ from the historical commit and root `deny.toml` is absent there. The worktree match is time-bound; `deny.toml` is now tracked.
- All 13 raw files exist; seven recorded exits are zero and Rust test output totals 115 passes.
- The 12-hash list is the recorded input subset, not proof that every possible tool or transitive input is identical. The fix retains the environment and replay caveats; no new replay was performed.

Read-only: no cargo, tests, build, benchmark, source/evidence edit or Git mutation.
