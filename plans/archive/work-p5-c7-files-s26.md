# P5-C7 Files Check (s26)

**Task:** Check the C7 evidence files exist and record their sizes and hashes.

**Criterion 7 (Opt-out Leg):** verification that the pure-Python implementation (without Rust
extensions) maintains parity and determinism — i.e. the `MEMDIO_USE_RUST=0` column of the parity
matrix.

**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited, moved or deleted; no git
mutation (only `ls`, `find`, `wc`, `sha256sum`, `git ls-files`, `head`). No benchmark.

**Capture:** 2026-12-17 (UTC), branch `phase5-parity`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

---

## C7 evidence files

| # | File | Size (B) | Lines | SHA-256 | Git tracked |
|---|------|---------:|------:|---------|:-----------:|
| 1 | `phase5-results/c7-optout-leg-s24.txt` | 1256 | 16 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | yes |

Exactly one current (non-snapshot) C7 evidence file exists under `phase5-results/`. (Historical copies
also exist inside the frozen `source-snapshot-*` trees; those are prior-state snapshots, not current
evidence.)

## Content confirmation

The file records the opt-out-leg run:

- **Command:** `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q
  tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- **Versions:** Python 3.11.2, pytest 9.2.0
- **Result:** `16 passed in 14.72s`
- **Exit Code:** `0`
- **HEAD at capture:** `64fae9b`
- **UTC:** Thu Dec 17 06:51:07 UTC 2026

The pure-Python leg is all-green (16/16, exit 0), matching the s25 status verdict for C7. The evidence
is present and intact at the current HEAD.
