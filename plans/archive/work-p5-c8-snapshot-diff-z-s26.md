# P5-C8-SNAPSHOT-DIFF-Z-S26 — All 8 `c8*.txt` files repo-wide (sizes + sha256)

**Task:** List all 8 `c8*.txt` files in the repository repo-wide with their sizes and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `wc`, `sha256sum`, and `git rev-parse/--error-unmatch/status`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

There are exactly **8** files matching `c8*.txt` repo-wide (excluding `.git`). They reduce to **two
distinct contents**, each appearing in all **4** snapshot locations (the top-level `phase5-results/`, both
snapshot trees `source-snapshot-final-s24` and `source-snapshot-s24`, and the nested
`source-snapshot-final-s24/.../source-snapshot-s24`). Within each filename the copies are byte-identical
(same size, line count, and SHA-256); all 8 are tracked and clean with a single consistent HEAD blob per
content.

| # | File (path) | Lines | Size | SHA-256 (first 16) | Git blob |
|---:|---|---:|---:|---|---|
| 1 | `phase5-results/c8-native-green-run.txt` | 11 | 1,212 B | `49e12730d1c8706a…` | `441bd6c8…41b47` |
| 2 | `phase5-results/c8-red-leg-scratch-venv.txt` | 634 | 35,134 B | `c2c29cfbe7b89724…` | `5e45c44f…a8a16` |
| 3 | `source-snapshot-final-s24/tree/phase5-results/c8-native-green-run.txt` | 11 | 1,212 B | `49e12730d1c8706a…` | `441bd6c8…41b47` |
| 4 | `source-snapshot-final-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | 634 | 35,134 B | `c2c29cfbe7b89724…` | `5e45c44f…a8a16` |
| 5 | `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-native-green-run.txt` | 11 | 1,212 B | `49e12730d1c8706a…` | `441bd6c8…41b47` |
| 6 | `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | 634 | 35,134 B | `c2c29cfbe7b89724…` | `5e45c44f…a8a16` |
| 7 | `source-snapshot-s24/tree/phase5-results/c8-native-green-run.txt` | 11 | 1,212 B | `49e12730d1c8706a…` | `441bd6c8…41b47` |
| 8 | `source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | 634 | 35,134 B | `c2c29cfbe7b89724…` | `5e45c44f…a8a16` |

## The two distinct contents

- **`c8-native-green-run.txt`** — 1,212 B / 11 lines, SHA-256 `49e12730d1c8706a…` (full:
  `49e12730d1c8706a…`), blob `441bd6c8e1c0a8465263fd37996988de96f41b47`. Present as copies #1, #3, #5, #8.
- **`c8-red-leg-scratch-venv.txt`** — 35,134 B / 634 lines, SHA-256
  `c2c29cfbe7b89724…` (full: `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`), blob
  `5e45c44f2c664b5afca1fd8f844e19792a9e8a16`. Present as copies #2, #4, #6, #8.

The snapshot trees preserve the two distinct c8 artifacts verbatim — no divergence between the top-level
evidence and its snapshot copies. (The full SHA-256 of `c8-red-leg-scratch-venv.txt` was recorded earlier in
task P5-C8-RED-CONTENT-W-S26.)

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file under `phase5-results` was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only
new artifact is this report.

## Conclusion

The repository contains exactly **8** `c8*.txt` files, all tracked and clean, reducing to two distinct
contents each preserved in all four snapshot locations (top-level, `source-snapshot-final-s24`,
`source-snapshot-final-s24`'s embedded `source-snapshot-s24`, and `source-snapshot-s24`):

- `c8-native-green-run.txt` — 1,212 B / 11 lines, SHA-256 `49e12730…`, blob `441bd6c8…` (copies 1, 3, 5, 7)
- `c8-red-leg-scratch-venv.txt` — 35,134 B / 634 lines, SHA-256 `c2c29cfb…`, blob `5e45c44f…` (copies 2, 4, 6, 8)

All copies of a given name are byte-identical; the snapshot trees introduce no divergence from the
top-level evidence.
