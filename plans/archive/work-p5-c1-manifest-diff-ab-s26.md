# P5-C1-MANIFEST-DIFF-AB-S26 — s24 vs final-s24 manifest entries for c1-goldens-check*

**Task:** Compare the `c1-goldens-check*` entries in the two snapshot manifests (`source-snapshot-s24`
04:34Z and `source-snapshot-final-s24`) and list every difference.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. Both manifests were
parsed in-memory; all on-disk copies were re-hashed live.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Entry sets per manifest

| Manifest | c1-goldens-check* entries |
|---|---:|
| `source-snapshot-s24/manifest.json` (04:34Z) | **1** |
| `source-snapshot-final-s24/manifest.json` (07:51:12Z) | **3** |

### s24 (1 entry)

| Path | Size | SHA-256 | origin |
|---|---:|---|---|
| `phase5-results/c1-goldens-check.txt` | 3,003 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | untracked |

### final-s24 (3 entries)

| Path | Size | SHA-256 | origin |
|---|---:|---|---|
| `phase5-results/c1-goldens-check.txt` | 3,003 | `68f5344e…c5b739` | untracked |
| `phase5-results/c1-goldens-check-s24.txt` | 1,264 | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` | untracked |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c1-goldens-check.txt` | 3,003 | `68f5344e…c5b739` | untracked |

## 2. The differences (s24 → final-s24)

| # | Entry | s24 | final-s24 | Reason |
|---:|---|---|---|---|
| 1 | `phase5-results/c1-goldens-check-s24.txt` | **absent** | **present** (1,264 B) | Recorded **2026-12-17 07:45:18Z** — after the 04:34Z s24 freeze, before the 07:51:12Z FINAL freeze → FINAL-only. |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c1-goldens-check.txt` | (n/a — s24 lists only its own live paths) | **present** (3,003 B, byte-identical to #3) | The FINAL tree embeds the *whole* s24 tree, so s24's own tree copy becomes a nested path in the FINAL manifest. Structural re-embedding, not a new artifact. |
| 3 | `phase5-results/c1-goldens-check.txt` | present | present | **Identical** in both: same size (3,003) and sha (`68f5344e…`). No difference. |

## 3. Not in *either* manifest (post-freeze)

| On-disk file | Size | SHA-256 | mtime | Manifest status |
|---|---:|---|---|---|
| `phase5-results/c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | 2026-12-17 07:52:11Z | **0 entries in both manifests** — recorded ≈59 s **after** the 07:51:12Z FINAL freeze (and ~3 h after the 04:34Z freeze). Live, tracked, clean; provenance by git, not by manifest (matches the earlier C1 snapshot-copies task). |

## 4. On-disk copies (live re-measure, 7 total, all tracked)

| File | Copies | Size | SHA-256 |
|---|---:|---:|---|
| `c1-goldens-check.txt` | 4 (live + final-s24 tree + final-s24/nested-s24 tree + s24 tree) | 3,003 | `68f5344e…` (all identical) |
| `c1-goldens-check-s24.txt` | 2 (live + final-s24 tree) | 1,264 | `17d6f824…` (all identical) |
| `c1-goldens-check-final-s24.txt` | 1 (live only) | 5,093 | `0b8f76d4…` |

Every on-disk copy of a manifest-listed path matches its manifest entry on size and SHA-256.

## 5. Conclusion

For `c1-goldens-check*`, the two manifests differ in **exactly 2 entries**:
(1) `c1-goldens-check-s24.txt` (1,264 B / `17d6f824…`) is **final-s24-only** — recorded 07:45:18Z,
after the raw 04:34Z freeze and before the FINAL 07:51:12Z freeze; and
(2) the nested `source-snapshot-s24/tree/…/c1-goldens-check.txt` re-embedding (3,003 B,
byte-identical to the live `c1-goldens-check.txt`), present only in final-s24 because the FINAL tree
contains the whole s24 tree.
The shared entry `phase5-results/c1-goldens-check.txt` (3,003 B / `68f5344e…`) is **identical** in
both. `c1-goldens-check-final-s24.txt` (5,093 B / `0b8f76d4…`) is in **neither** — a post-final-freeze
artifact (07:52:11Z > 07:51:12Z). All 7 on-disk copies are byte-identical per file and match their
manifest entries. **2 differing entries, both explained by freeze timing + tree embedding; 0
unexplained.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*