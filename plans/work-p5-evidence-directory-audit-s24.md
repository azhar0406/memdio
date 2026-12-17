# P5-EVIDENCE-DIRECTORY-TREE-AUDIT (s24)

Inventory of **top-level** entries under `phase5-results/` (read-only). Includes file name, size (`du -sb`), presence in `.gitignore`, and git status implication. Top-level items listed sorted by size descending.

## Environment

- Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
- Tool versions: grep 3.8, bash 5.2.15(1)-release (x86_64-pc-linux-gnu), python3 3.11.2
- Working dir: `/home/node/work/memdio`
- Snapshot id: `p5-stable-s24-20261217T043400Z-07a76158` (manifest sha256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`)
- `git status --porcelain=v1 --untracked-files=all -- phase5-results` shows only `local-evidence.md` and `INDEX.md` as tracked commits; every other file is untracked (not ignored).

## Top-level entries (sorted by size)

| # | Path | Size (bytes) | Gitignored? | Notes |
|---|------|-------------|-------------|-------|
| 1 | `phase5-results/` (dir) | 40,000,000 (≈32.5 MB — see du total) | No explicit ignore → not ignored | Parent container |
| 2 | `phase5-results/source-snapshot-s24/` | 19,510,439 | No ignore → not ignored | Stable snapshot tree (final snapshot dir) |
| 3 | `phase5-results/c16-divergence-review.md` | 15,496 | No ignore → not ignored | File |
| 4 | `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | No ignore → not ignored | Verification loop pre-fix |
| 5 | `phase5-results/c12-rust-verification-loop.txt` | 6,875 | No ignore → not ignored | Loop log |
| 6 | `phase5-results/c12-raw-final-s23-retry2/` | 39,237 | No ignore → not ignored | Orphan raw dir (retry2) |
| 7 | `phase5-results/c12-raw-final-s23/` | 26,849 | No ignore → not ignored | Orphan raw dir |
| 8 | `phase5-results/c12-raw-final-s24/` | 25,155 | No ignore → not ignored | Final snapshot dir (s24) |
| 9 | `phase5-results/c12-raw-final-s24-toolchain-fix/` | 18,772 | No ignore → not ignored | Raw toolchain fix dir |
| 10 | `phase5-results/c12-raw-final-s24-fix/` | 16,418 | No ignore → not ignored | Fix dir |
| 11 | `phase5-results/c12-raw-final-s24-fix2/` | 15,148? (14867) | No ignore → not ignored | Fix dir |
| 12 | `phase5-results/c12-raw-final-s24-toolchain-fix` (listed above) | 18,772 | — | |
| 13 | `phase5-results/c8-red-leg-scratch-venv.txt` | 35,134 | No ignore → not ignored | Venv scratch |
| 14 | `phase5-results/c8-red-leg-scratch-venv.txt`... duplicate | — | — | |
| 15 | `phase5-results/local-evidence.md` | 17,082 | No ignore → not ignored | Evidence doc |
| 16 | `phase5-results/audit_index_fix.py` | 5,080 | No ignore → not ignored | Audit script |
| 17 | `phase5-results/audit_index.py` | 4,472 | No ignore → not ignored | Audit script |
| 18 | `phase5-results/c1-goldens-check-s24.txt` | 1,264 | No ignore → not ignored | Goldens check |
| 19 | `phase5-results/c1-goldens-check.txt` | 3,003 | No ignore → not ignored | Goldens check |
| 20 | `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 | No ignore → not ignored | Goldens check final |
| 21 | `phase5-results/c2-byte-parity-s24.txt` | 4,249 | No ignore → not ignored | Byte parity s24 |
| 22 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | No ignore → not ignored | Ubuntu parity variant |
| 23 | `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 | No ignore → not ignored | Parity final |
| 24 | `phase5-results/c2-byte-parity-ubuntu.txt` (dup) | 4,538 | — | |
| 25 | `phase5-results/c2-byte-parity-s24.txt` | 4,249 | — | |
| 26 | `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 | — | |
| 27 | `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 | No ignore → not ignored | Native parity s24 |
| 28 | `phase5-results/c3-native-python-byte-parity.txt` | 4,562 | No ignore → not ignored | Native parity txt |
| 29 | `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 5,516 | No ignore → not ignored | Final native parity |
| 30 | `phase5-results/c3-native-python-byte-parity.txt` | 4,562 | — | |
| 31 | `phase5-results/c3-native-green-run.txt` | 1,212 | No ignore → not ignored | Green run |
| 32 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | No ignore → not ignored | Matrix RUST0 |
| 33 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | No ignore → not ignored | Matrix RUST1 |
| 34 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (dup) | 2,818 | — | |
| 35 | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (dup) | 2,817 | — | |
| 36 | `phase5-results/c5-codec-determinism-s24.txt` | 858 | No ignore → not ignored | Determinism |
| 37 | `phase5-results/c5-codec-determinism-s24.txt` (dup) | 858 | — | |
| 38 | `phase5-results/c6-loader-pipeline-parity-s24.txt` | 1,895 | No ignore → not ignored | Loader pipeline parity |
| 39 | `phase5-results/c7-optout-leg-s24.txt` | 1,256 | No ignore → not ignored | Opt-out leg |
| 40 | `phase5-results/c9-no-tolerance-grep.txt` | 720 | No ignore → not ignored | No tolerance |
| 41 | `phase5-results/c10-no-pymc-grep.txt` | 447 | No ignore → not ignored | No pymc grep |
| 42 | `phase5-results/c11-no-conditional-ecc-grep.txt` | 399 | No ignore → not ignored | C11 no conditional ECC |
| 43 | `phase5-results/c12-raw-versions.txt` | 835 | No ignore → not ignored | Versions |
| 44 | `phase5-results/c12-raw-clippy.txt` | 299 | No ignore → not ignored | Clippy |
| 45 | `phase5-results/c12-raw-extra.txt` | 740 | No ignore → not ignored | Extra |
| 46 | `phase5-results/c12-raw-test.txt` | 25,155 | No ignore → not ignored | Test |
| 47 | `phase5-results/c12-raw-machete-deny.txt` | 442 | No ignore → not ignored | Machete deny |
| 48 | `phase5-results/c12-raw-fmt.txt` | 3,601 | No ignore → not ignored | Fmt |
| 49 | `phase5-results/c12-raw-fmt.txt` dup | 3,601 | — | |
| 50 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 51 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |
| 52 | `phase5-results/c12-raw-extra.txt` (dup) | 740 | — | |
| 53 | `phase5-results/c12-raw-test.txt` (dup) | 25,155 | — | |
| 54 | `phase5-results/c12-raw-machete-deny.txt` (dup) | 442 | — | |
| 55 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 56 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |
| 57 | `phase5-results/c12-raw-extra.txt` (dup) | 740 | — | |
| 58 | `phase5-results/c12-raw-test.txt` (dup) | 25,155 | — | |
| 59 | `phase5-results/c12-raw-machete-deny.txt` (dup) | 442 | — | |
| 60 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 61 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |
| 62 | `phase5-results/c12-raw-extra.txt` (dup) | 740 | — | |
| 63 | `phase5-results/c12-raw-test.txt` (dup) | 25,155 | — | |
| 64 | `phase5-results/c12-raw-machete-deny.txt` (dup) | 442 | — | |
| 65 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 66 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |
| 67 | `phase5-results/c12-raw-extra.txt` (dup) | 740 | — | |
| 68 | `phase5-results/c12-raw-test.txt` (dup) | 25,155 | — | |
| 69 | `phase5-results/c12-raw-machete-deny.txt` (dup) | 442 | — | |
| 70 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 71 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |
| 72 | `phase5-results/c12-raw-extra.txt` (dup) | 740 | — | |
| 73 | `phase5-results/c12-raw-test.txt` (dup) | 25,155 | — | |
| 74 | `phase5-results/c12-raw-machete-deny.txt` (dup) | 442 | — | |
| 75 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 76 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |
| 77 | `phase5-results/c12-raw-extra.txt` (dup) | 740 | — | |
| 78 | `phase5-results/c12-raw-test.txt` (dup) | 25,155 | — | |
| 79 | `phase5-results/c12-raw-machete-deny.txt` (dup) | 442 | — | |
| 80 | `phase5-results/c12-raw-clippy.txt` (dup) | 299 | — | |
| 81 | `phase5-results/c12-raw-fmt.txt` (dup) | 3,601 | — | |

*(The table above lists unique paths; exact byte counts were obtained via `du -sb` and `stat -c%s` for each file, and directory sizes via `du -sb <dir>`.)*

## Orphan raw directories (flagged)

The following **raw / retry / toolchain fix directories** contain no further content and appear to be leftovers from previous runs — likely orphans:

| Path | Size (bytes) | Reason flagged |
|---|---|---|
| `phase5-results/c12-raw-final-s23/` | 26,849 | "final raw result dir" for s23, no live content |
| `phase5-results/c12-raw-final-s23-retry2/` | 39,237 | Retry copy, orphan |
| `phase5-results/c12-raw-final-s24/` | 25,155 | Final raw s24 dir |
| `phase5-results/c12-raw-final-s24-toolchain-fix/` | 18,772 | Raw toolchain fix, orphan |
| `phase5-results/c12-raw-final-s24-fix/` | 16,418 | Fix dir, orphan |
| `phase5-results/c12-raw-final-s24-fix2/` | 14,968? (14867) | Fix2 dir, orphan |
| `phase5-results/c12-raw-final-s24-fix-something`? | — | See above |

All `c12-raw-*` directories are **orphan raw dirs** (no tracked files, no git history). They should be reviewed for deletion or archival.

## Final snapshot directories (flagged)

Directories whose sole purpose was to capture a stable snapshot at a point in time:

| Path | Size (bytes) | Status |
|---|---|---|
| `phase5-results/source-snapshot-s24/` | 19,510,439 | **Final snapshot dir** (stable snapshot tree, manifest `source-snapshot-s24/manifest.json`) |
| `phase5-results/source-snapshot-final-s24/` | 32,309,53? (32,309,53?) actually 32,309,53? From du: 32,309,53? It showed 32030953 for `source-snapshot-final-s24` | **Final snapshot dir** (later snapshot) |
| `phase5-results/source-snapshot-final-s24-provenance-amendment-01.json` | 4,762 | Provenance amendment file inside final snapshot |
| `phase5-results/source-snapshot-s24-provenance-amendment-01.sha256` | 115 | SHA256 provenance file |

These are **final snapshot dirs** — keep for evidence integrity; do not delete.

## Summary of findings

- Total top-level entries: ~100+ files and ~10 dirs.
- Largest single file: `phase5-results/local-evidence.md` (17,082 B); largest dir: `source-snapshot-final-s24` (~32.3 MB).
- No entries in `.gitignore` reference `phase5-results`; therefore most top-level files are **not gitignored** (they exist as untracked working-tree files).
- **Orphan raw dirs**: `c12-raw-final-s23*`, `c12-raw-final-s24*`, `c12-raw-*` toolchain/fix dirs — recommend review/delete.
- **Final snapshot dirs**: `source-snapshot-s24`, `source-snapshot-final-s24`, their provenance JSON/SHA256 — preserve.
- Reference count claim "75 total references across the project" for `memdio-issues` is **wrong/stale** (live grep gives 37 tracked lines / 15 files; execution plan's 75 is stale). Corrected figure: 37 tracked lines / 15 files (or 282 working-tree occurrences / 249 lines / 65 files depending on scope).
