# Review — work-p5-c16-d3-live-experiment-fix-s27 (developer d08f791e)

**Date:** 2026-12-18 · **Reviewer:** session 29 · **HEAD:** `e1b9066` · **Verdict: APPROVED**

Fixes: `plans/review-work-p5-c16-d3-live-experiment-s27.md` (CHANGES_REQUESTED, one item).

## Required change verified

1. **Wrong line for the c12 provenance hash.** The s27 report cited
   `phase5-results/c12-rust-verification-loop.txt:92`; the review required `:87`.

Live check of `phase5-results/c12-rust-verification-loop.txt` (107 lines, sha
`743c2444…`):
- `:87` = `#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/.../memdio_rs_native.cpython-311-x86_64-linux-gnu.so` ✅ (the hash)
- `:92` = `# PYTHON/NATIVE PARITY (rebuilt binding)` ✅ (the comment, not the hash)

`diff work-p5-c16-d3-live-experiment-s27.md work-p5-c16-d3-live-experiment-fix-s27.md`
shows exactly one changed line: `:15` `…txt:92` → `…txt:87`. Nothing else changed. ✅

## Hashes and citations reproduce live

| Claim | Live | Match |
|---|---|---|
| installed `.so` sha256 `d70bd1e9…d6a5` | `sha256sum` of the venv `.so` | ✅ |
| HEAD `memdio_rs/__init__.py` `3ba5d3b0…0fdd` | `git show HEAD:…` | ✅ |
| worktree `memdio_rs/__init__.py` `79db5302…6ee4` | `sha256sum` | ✅ |
| `memdio-rs/src/lib.rs` `d6708630…2461` (HEAD and worktree) | both hashes | ✅ unchanged |
| `git diff --numstat memdio_rs/__init__.py` = 198/13 | `198 13 memdio_rs/__init__.py` | ✅ |

## Non-blocking note

- The fix report carries no addendum stating which RC was fixed; the one-line diff is the whole
  record. Not required, but a one-line "FIX: c12:92 → :87" note would make the change auditable
  without diffing the two files.

## Required changes

None.
