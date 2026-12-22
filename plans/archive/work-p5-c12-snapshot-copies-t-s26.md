# P5-C12-SNAPSHOT-COPIES-T-S26 — Snapshot copies of `c12-rust-verification-loop.txt` (sizes + sha256)

**Task:** Locate all snapshot copies of `c12-rust-verification-loop.txt` and record sizes and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `find`, `wc`, `sha256sum`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

There are exactly **4 copies** of `c12-rust-verification-loop.txt` in the repo, but they are **not all
identical** — they fall into **two distinct versions** (a PASS refresh and an earlier FAIL capture).

| # | Path | Size | Lines | SHA-256 | Git blob | Version |
|---|---|---:|---:|---|---|---|
| 1 | `phase5-results/c12-rust-verification-loop.txt` | 6,875 | 107 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | `4bc8a784…` | current PASS |
| 2 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 6,875 | 107 | `743c2444…fe79` | `4bc8a784…` | current PASS |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 | 247 | `656002ca1a00ef21b3f1552791bbbf23ac63033c8a2f6592f65c71a31af76dc2` | `4c4fee2b…` | older FAIL |
| 4 | `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | 10,917 | 247 | `656002ca…6dc2` | `4c4fee2b…` | older FAIL |

- **Current version (PASS):** copies **#1** and **#2** — 6,875 B / 107 L, SHA-256 `743c2444…fe79`, HEAD
  blob `4bc8a784…`. Generated 2026-12-17T07:46:29Z (session 24, toolchain fix, `1.85.0`);
  `C12-VERDICT=PASS`. Present in the top-level `phase5-results/` and in `source-snapshot-final-s24`
  (captured 2026-12-17T07:51:12Z).
- **Older version (FAIL):** copies **#3** and **#4** — 10,917 B / 247 L, SHA-256 `656002ca…6dc2`, HEAD
  blob `4c4fee2b…`. Generated earlier with `C12-VERDICT=FAIL` ("clippy and cargo deny check failed").
  Preserved inside `source-snapshot-s24` (captured 2026-12-17T04:34:00Z), and — because `source-snapshot-final-s24`
  embeds the entire `source-snapshot-s24` tree — also nested under
  `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/` (copy #3).

Why the split: `source-snapshot-final-s24` was taken after the toolchain fix regenerated the loop
evidence (PASS, 107 L), so its direct copy (#2) is the current file. However, it embeds the earlier
`source-snapshot-s24` (taken 04:34Z, before the fix), which still holds the earlier FAIL capture (247 L)
as copies #3 and #4. The two snapshots therefore legitimately preserve two different states of the same
file.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file was created, moved, deleted, or modified; no
Git-mutating command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

`c12-rust-verification-loop.txt` appears in exactly **4** locations, representing **two distinct
versions**. The **current PASS** version (6,875 B / 107 L, SHA-256 `743c2444…fe79`, blob
`4bc8a784…`) is at the top-level `phase5-results/` (#1) and inside `source-snapshot-final-s24` (#2). The
**older FAIL** version (10,917 B / 247 L, SHA-256 `656002ca…6dc2`, blob `4c4fee2b…`) is inside
`source-snapshot-s24` (#4) and nested inside `source-snapshot-final-s24`'s embedded `source-snapshot-s24`
(#3). All four are tracked and clean.
