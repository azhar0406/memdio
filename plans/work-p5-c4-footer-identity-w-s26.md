# P5-C4-FOOTER-IDENTITY-W-S26 — First 3 and last 3 lines of both C4 evidence files, with size + sha256

**Task:** Record the exact first 3 and last 3 lines of both C4 (criterion-4 codec-matrix) evidence files,
with byte sizes and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `head`, `tail`, `nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both C4 evidence files were measured live. Each is **34 lines**; the header (lines 1–3) and the
skip-policy verdict footer (lines 32–34) are recorded verbatim below, with the file's exact byte size and
SHA-256. Both are **tracked and clean**.

## Evidence files

### 1. `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`

| Property | Value |
|---|---|
| Size (bytes) | **2,818** |
| Lines | 34 |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` |
| Tracked / clean | yes / 0 changes |

**First 3 lines:**
```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
```

**Last 3 lines** (lines 32–34):
```
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

### 2. `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`

| Property | Value |
|---|---|
| Size (bytes) | **2,817** |
| Lines | 34 |
| SHA-256 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Tracked / clean | yes / 0 changes |

**First 3 lines:**
```
# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
```

**Last 3 lines** (lines 32–34):
```
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## Notes

- The two files differ only in the `USE_RUST` value recorded on line 1 (`USE_RUST=0` vs `USE_RUST=1`) and
  in size/sha256 (2,818 B vs 2,817 B); their header structure (lines 1–3) and skip-policy footer
  (lines 32–34) are otherwise identical in wording.
- The footer's `PASS` verdict (line 34) is consistent with the criterion-4 requirement that the codec-matrix
  test suite pass with 0 skips.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

Both C4 evidence files are 34 lines and tracked/clean. Their first 3 lines are the criterion-4 header
block (differing only by the `USE_RUST=0`/`USE_RUST=1` marker) and their last 3 lines are the shared
skip-policy `PASS` verdict. Sizes and SHA-256: `USE_RUST0` = 2,818 B (`8787971e…748b`); `USE_RUST1` =
2,817 B (`8d94c63b…f246`).
