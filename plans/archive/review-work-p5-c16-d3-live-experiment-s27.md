# Review — C16 D3 live same-input experiment (s27)

**Verdict: CHANGES_REQUESTED**

Reviewed: `plans/work-p5-c16-d3-live-experiment-s27.md` (read-only experiment comparing
`memdio_rs` (HEAD pre-fix, working-tree post-fix) with the installed `memdio_rs_native`).
The experiment, its construction, its tables and its conclusions reproduce. One
citation is wrong.

## Required changes

1. **Wrong line for the c12 provenance hash** (`plans/work-p5-c16-d3-live-experiment-s27.md:14`).
   The report says the `.so` sha256 is "identical to the c12 provenance hash at
   `phase5-results/c12-rust-verification-loop.txt:92`". The hash
   `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` is at
   `phase5-results/c12-rust-verification-loop.txt:87`; line 92 is the
   `# PYTHON/NATIVE PARITY (rebuilt binding)` comment. Correct the line number.

## Verified

- **Live hashes:** HEAD `memdio_rs/__init__.py` = `3ba5d3b0…0fdd`;
  working tree = `79db5302…6ee4`; `memdio-rs/src/lib.rs` = `d6708630…2461` in both HEAD and
  worktree; installed `.so` = `d70bd1e9…d6a5`; `head_memdio_rs.py` in scratch equals the HEAD
  blob sha256. `git diff --numstat memdio_rs/__init__.py` = 198/13.
- **Scratch files:** `/home/node/tmp/opencode/c16-d3-s27/` contains `run_experiment.py`,
  `results-v2.txt`, `results.txt` (v1), `head_memdio_rs.py`. Re-running
  `run_experiment.py` reproduced the recorded tables (no source edits, no build).
- **Construction:** `craft(20)` → 267-char text, zlib-6 length 243, `243 % 223 == 20`,
  RS length 255 + 52 = 307; second payload compressed 466 → 255 + 255 + 52 = 562. The
  `ecc_encode` cross-checks (`fb_vs_nat`, `fb_vs_head`) are true in the raw JSON.
- **Direct `ecc_decode` table (§3):** all six rows match the raw `results-v2.txt`:
  intact/1-flip/12-flip converge (243, sha 47eb…); 20-flip partial converges to the same
  uncorrected-but-stripped output (243, 35c0…) on native and post-fix; the 527-byte
  remainder case is 446 vs HEAD's 463; the full-block 17-flip case raises `ValueError` on
  native and post-fix but returns 498 bytes at HEAD. Message text differs only
  (`too many errors to correct` vs `reed-solomon: too many errors to correct`), which
  `PARITY.md:43` (N2) explicitly excludes from parity.
- **`decode` table (§4):** intact frame returns the identical 267-char text on all three;
  realistic corruption returns `None` on all three; the contrived CRC-recomputed
  repairable cases return text on native/post-fix and `None` at HEAD; unrepairable shapes
  return `None` everywhere.
- **CRC-before-ECC:** Rust checks CRC at `memdio-rs/src/lib.rs:550` and decodes ECC at
  `:553`; Python at `memdio_rs/__init__.py:543` and `:551`. Header CRC is computed over
  the RS payload at encode (`memdio_rs/__init__.py:434-435`, `lib.rs:521-526`). So the
  F4 claim (D3 unreachable through `decode` on real frames; only contrived CRC-recomputed
  frames expose it) is supported.
- **Corrections to the earlier analysis:** `…d3-controlflow-analysis-s27.md:11`, `:49-57`,
  `:92-94` say what the report quotes (no concurrent fix; Python does no correction;
  live run "not feasible"), and each is contradicted by the live state.
