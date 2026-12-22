# P5-C12-SNAPSHOT-COPIES-S-S26 — all snapshot copies of c12-rust-verification-loop.txt

**Task:** Locate all snapshot copies of `phase5-results/c12-rust-verification-loop.txt` and record
their sizes and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. All matches and
re-hashes are static reads.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. All copies (exact name `c12-rust-verification-loop.txt`), re-measured live

A live `find` (excluding `.venv`) returns **4 copies** in **two distinct byte-versions**:

| # | Path | Size | Lines | SHA-256 | Git |
|---:|---|---:|---:|---|---|
| 1 (live canonical) | `phase5-results/c12-rust-verification-loop.txt` | **6,875 B** | **107** | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | tracked |
| 2 (final-s24 tree) | `…/source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt` | **6,875 B** | **107** | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` | tracked |
| 3 (final-s24 tree, nested s24) | `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | **10,917 B** | **247** | `656002ca1a00ef21b3f1552791bbbf23ac63033c8a2f6592f65c71a31af76dc2` | tracked |
| 4 (s24 tree) | `…/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` | **10,917 B** | **247** | `656002ca1a00ef21b3f1552791bbbf23ac63033c8a2f6592f65c71a31af76dc2` | tracked |

All 4 are git-tracked and clean.

## 2. The two versions are **not** identical — this is the "final vs pre-toolchain" rewrite

| Version | Size | Lines | SHA-256 | Copies | Role |
|---|---:|---:|---|---:|---|
| **Canonical / "final"** (FINAL) | 6,875 B | 107 | `743c2444edc7f215…79` | 2 (#1, #2) | matches the final-s24 canonical path + its tree copy |
| **Pre-toolchain** (earlier / s24 original) | 10,917 B | 247 | `656002ca1a00ef21…c2` | 2 (#3, #4) | the s24-snapshot original and its re-embedding |

- The live canonical file (#1) and its final-s24 tree copy (#2) are the **same** 6,875 B / 107 L
  bytes (sha `743c2444…`) — the **final** record.
- The s24-tree copy (#4) and the final-s24 tree's nested s24 re-embedding (#3) are the **same**
  10,917 B / 247 L bytes (sha `656002ca…`) — the **pre-toolchain** record (the longer, earlier
  capture).
- This is the dual-manifest nuance documented in this session: the 04:34Z `source-snapshot-s24`
  recorded the c12 file at **10,917 B**, and the FINAL freeze `source-snapshot-final-s24`
  re-recorded it at **6,875 B** (the toolchain-fix rewrite). The live worktree now matches the
  **FINAL** bytes.

## 3. Manifest membership (final-s24 manifest)

`source-snapshot-final-s24/manifest.json` lists **2 entries** for this exact name — one per version:

1. `phase5-results/c12-rust-verification-loop.txt` → **6,875 / sha `743c2444…`** (FINAL)
2. `phase5-results/source-snapshot-s24/tree/phase5-results/c12-rust-verification-loop.txt` →
   **10,917 / sha `656002ca…`** (the nested s24 original, FINAL)

The manifest therefore explicitly keeps **both** versions: the live final bytes and the s24 pre-task
bytes. This is the documented dual-record layout (a captured snapshot inside the final snapshot).

## 4. Conclusion

`c12-rust-verification-loop.txt` has **4 on-disk copies** forming **2 distinct byte-versions**:
a **6,875 B / 107 L / sha `743c2444…` FINAL** blob (live + final-s24 tree) and a **10,917 B / 247 L
/ sha `656002ca…` pre-toolchain** blob (s24 tree + final-s24 tree's nested s24 copy). All 4 are
git-tracked and clean. The final-s24 manifest lists both entries. **This is the expected dual
FINAL/pre-task split of the C12 toolchain-fix rewrite — not an unexpected copy, and not a
divergence defect.** **No unexpected copies; 2 versions as designed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*