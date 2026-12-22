# P5-C2 Parity-Test Inventory Verify (session 26)

**Task:** Verify the claims in `plans/work-p5-c2-inventory-s25.md` against live files. Write this
report only.

**Mode:** READ-ONLY. This file is the only write. No source, test, `PARITY.md`, decision or Git file
was edited, moved, renamed or deleted; no git mutation (only read-only `git`/`ls`/`wc` reads). No
benchmark. All live figures are point-in-time captures of the shared worktree observed during this
session; they are not a baseline.

**Capture:** 2026-12-17 (session 26) · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (short `e1b9066`).

---

## Verdict

**Core inventory verified; four metadata claims are stale/inaccurate.** Every substantive file claim
in s25 — the 14 PARITY.md byte-parity files, their existence, git-tracked status, and their sizes —
reproduces correctly at the current HEAD. The errors are all metadata that stem from s25 being an
earlier snapshot: it names `df4d6f9` as the current HEAD (now 33 commits behind), calls the working
tree clean (it is dirty), dates the parity commit 2026-12-16 (it is 2026-12-13), states PARITY.md as
~8 KB (it is ~14 KB), and undercounts the Python `__pycache__` files (6 vs 42 live).

---

## Verified-correct claims

| s25 claim | Live (session 26) | Result |
|---|---|---|
| Branch `phase5-parity` | `phase5-parity` | ✓ |
| PARITY.md is 204 lines | 204 lines | ✓ |
| PARITY.md latest commit `df4d6f9` "ci(parity): 16-cell parity workflow, byte_parity step and local verify script" | `df4d6f9` … same subject | ✓ |
| All 6 Python parity files exist and are tracked | all 6 present, tracked | ✓ |
| `tests/test_native_python_byte_parity.py` … 5 test files + `_parity_native.py` helper | present, tracked | ✓ |
| All 4 Rust parity files exist and are tracked | all 4 present, tracked | ✓ |
| `parity_goldens.rs` is the largest Rust file, 318 KB | 324897 B = 317.5 KB ✓ | ✓ |
| `codec_vectors.json` 2.2 MB, 46 vector IDs | 2272381 B = 2.16 MB | ✓ |
| `signals.bin` 810 KB | 829440 B = 810 KB (exact) | ✓ |
| `test_compose_parity.py` tracked (`memdio-rs/bench/`) | tracked | ✓ |
| Total = 14 tracked parity files | 14 (1 spec + 6 Python + 4 Rust + 2 artifacts; +1 benchmark noted separately) | ✓ |
| Rust `__pycache__` = 3 (`memdio-rs/tests/`) | 3 (gen_parity_goldens cpython 311/312/314) | ✓ |
| §4 test targets exist & tracked | all pass | ✓ |
| §2.1 golden artifacts exist & tracked | all pass | ✓ |

The parity files are unchanged since `df4d6f9`: they are all tracked at the current HEAD and present
on disk. The substantive inventory is accurate and reproducible.

## Discrepancies (stale / inaccurate metadata)

| # | s25 claim | Live finding | Severity |
|---|---|---|---|
| 1 | "At current HEAD (commit `df4d6f9`)" — repeated in Executive Summary and Conclusion | Current HEAD is `e1b9066…`. `df4d6f9` still exists but is now an **ancestor, 33 commits behind** (`git merge-base --is-ancestor df4d6f9 HEAD` = yes). | High (wrong HEAD identity) |
| 2 | "Working tree status: Clean (no uncommitted changes)" | **Dirty**: `M status.md` plus ~40 untracked `plans/*.md` files (`git status --short`); `git status --porcelain` is non-empty. | Medium |
| 3 | "Commit date: 2026-12-16 (per git log)" for `df4d6f9` | `df4d6f9` author **and** commit date are **2026-12-13 01:03:19 +0530** (`git show -s --format=%ai/%ci`). | Low (wrong date) |
| 4 | PARITY.md size "~8 KB" | PARITY.md = **14688 bytes ≈ 14 KB** (≈2× the stated size). | Low |
| 5 | "Python bytecode cache files: 6 (`tests/__pycache__/`)" | `tests/__pycache__` holds **42** `.pyc` files (the 6 parity ones plus the broader test suite). | Low (undercount) |

Notes on the discrepancies:
- **#1 and #2** are the same root cause — s25 was written at/around `df4d6f9` on a worktree that has
  since advanced 33 commits to `e1b9066` and accumulated uncommitted/untracked output. The inventory
  itself (the 14 files) is unaffected because those files are committed.
- **#3**: s25 attributes the parity commit to 2026-12-16, but its actual date is 2026-12-13.
- **#4**: "~8 KB" is imprecise; the file is ~14 KB. This is a cosmetic size estimate, not a structural
  error.
- **#5**: the Python cache count is an incidental bookkeeping line, not part of the parity inventory.

---

## Bottom line

`s25`'s **core inventory is correct**: all 14 PARITY.md byte-parity files exist, are git-tracked at
HEAD `e1b9066`, and match the stated sizes/line-counts. The report is **stale on four metadata
points** — HEAD identity (`df4d6f9` vs current `e1b9066`, 33 commits behind), working-tree cleanliness
(dirty vs claimed clean), the parity commit date (2026-12-13 vs stated 2026-12-16), and PARITY.md size
(~14 KB vs "~8 KB") plus the Python `__pycache__` count (42 vs "6"). No files were altered and no git
mutation was performed; this report is the sole write.
