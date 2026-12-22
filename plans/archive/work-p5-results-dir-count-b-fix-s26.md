# P5-RESULTS-DIR-COUNT-B-S26 — Files and directories directly under `phase5-results`

**Task:** Count the files and directories directly under `phase5-results` and list their names.
**Mode:** READ-ONLY. No source, plan, decision, index, evidence or fixture file was edited; no Git
mutation; no benchmark. Reads used `find`, `git ls-files`, `git rev-parse/status` only.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Directly under `phase5-results` there are **37 files** and **8 directories**. All 37 files are
**tracked and clean** (`git ls-files --error-unmatch` per file, plus
`git ls-files phase5-results | awk depth==1` → 37). No file or directory was added, removed, or
modified by this task.

| Category | Count |
|---|---:|
| Files (depth 1) | **37** |
| Directories (depth 1) | **8** |
| Tracked files among them | 37 (all) |
| Untracked files among them | 0 |

## Files (37)

`INDEX.md`, `audit_index.py`, `audit_index_fix.py`, `local-evidence.md`, `c1-goldens-check.txt`,
`c1-goldens-check-s24.txt`, `c1-goldens-check-final-s24.txt`, `c2-byte-parity-s24.txt`,
`c2-byte-parity-final-s24.txt`, `c2-byte_parity-ubuntu.txt`, `c3-native-python-byte-parity.txt`,
`c3-native-python-byte-parity-s24.txt`, `c3-native-python-byte-parity-final-s24.txt`,
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`, `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`,
`c5-codec-determinism-s24.txt`, `c6-loader-pipeline-parity-s24.txt`, `c7-optout-leg-s24.txt`,
`c8-native-green-run.txt`, `c8-red-leg-scratch-venv.txt`, `c9-no-tolerance-grep.txt`,
`c10-no-pymc-grep.txt`, `c11-no-conditional-ecc-grep.txt`, `c12-raw-test.txt`, `c12-raw-fmt.txt`,
`c12-raw-clippy.txt`, `c12-raw-machete-deny.txt`, `c12-raw-versions.txt`, `c12-raw-extra.txt`,
`c12-rust-verification-loop.txt`, `c12-rust-verification-loop-pre-toolchain-fix-s24.txt`,
`c14-phase4-schema-fixture.json`, `c15-parity-doc-set-equality.txt`, `c16-divergence-review.md`,
`source-snapshot-s24-verify-v2.py`, `source-snapshot-s24-provenance-amendment-01.json`,
`source-snapshot-s24-provenance-amendment-01.sha256`.

## Directories (8)

`c12-raw-final-s23`, `c12-raw-final-s24`, `c12-raw-final-s24-fix`, `c12-raw-final-s24-fix2`,
`c12-raw-final-s23-retry2`, `c12-raw-final-s24-toolchain-fix`, `source-snapshot-s24`,
`source-snapshot-final-s24`.

## Method and reproducibility note

Counts were taken with `find phase5-results -maxdepth 1 -type f` (files) and
`find phase5-results -maxdepth 1 -type d -mindepth 1` (directories). Tracked status used both
`git ls-files phase5-results | awk -F/ '{print NF-1}' | awk '$1==1'` (37 depth-1 paths) and
per-file `git ls-files --error-unmatch <file>` (all 37 succeed; e.g. c11 blob
`004f8a83f6d800016d71de4d8e8e76616075dcbd`). A single earlier `git ls-files phase5-results --max-depth
1` returned 0 due to a `--max-depth`/pathspec interaction; the two authoritative methods above agree
(37 tracked, 0 untracked).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file or directory under `phase5-results` was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Revision note (2026-12-17)

This revised report corrects the directory list only: the entry `c12-raw-final-s24-retry2` in the
original report was wrong and is replaced by `c12-raw-final-s23-retry2` (s2**3**, not s2**4**).
All other verified facts (37 files, 8 directories, all tracked and clean) are unchanged and
reproducible by the methods in the original report.

## Conclusion

There are **37 files** and **8 directories** directly under `phase5-results`; all 37 files are tracked
and clean. No mutations were made.
