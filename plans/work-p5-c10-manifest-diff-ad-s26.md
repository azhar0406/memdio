# P5-C10-MANIFEST-DIFF-AD-S26 — s24 vs final-s24 manifest entries for c10-no-pymc-grep.txt

**Task:** Compare the `c10-no-pymc-grep.txt` entries in `source-snapshot-s24` (04:34Z) and
`source-snapshot-final-s24` (07:51:12Z) and list the differences.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. Both manifests parsed in-memory;
all on-disk copies re-hashed live.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Entry sets

### s24 (04:34Z, 691 total entries) — 1 c10 entry

| Path | Size | SHA-256 | origin |
|---|---:|---|---|
| `phase5-results/c10-no-pymc-grep.txt` | 447 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | untracked |

### final-s24 (07:51:12Z, 1,542 total entries) — 2 c10 entries

| Path | Size | SHA-256 | origin |
|---|---:|---|---|
| `phase5-results/c10-no-pymc-grep.txt` | 447 | `311b2b00…7e07a4c` | untracked |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 | `311b2b00…7e07a4c` | untracked |

## 2. The difference (final-s24 − s24)

| # | Entry | Δ | Reason |
|---:|---|---|---|
| 1 | `phase5-results/c10-no-pymc-grep.txt` | **no diff** — same size (447) and sha (`311b2b00…`) | the live file exists in both; unchanged between freezes |
| 2 | `…/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | **added in final-s24 only** (447 B / `311b2b00…`) | the FINAL tree **embeds the entire s24 tree**, so s24's own tree copy becomes a nested path in the FINAL manifest. Structural re-embedding, not a content change. |

No entries were **removed** from s24 → final-s24 for c10 (the s24 live entry is retained in final-s24,
byte-identical).

## 3. Live on-disk copies (re-measured)

`find` (excluding `.venv`) returns **4 on-disk copies**, all byte-identical and git-tracked/clean:

| # | Path | Size | SHA-256 (prefix) | Git | mtime |
|---:|---|---:|---|---|---|
| 1 (live) | `phase5-results/c10-no-pymc-grep.txt` | 447 | `311b2b00…` | tracked | 2026-12-16 18:45:20Z |
| 2 (final-s24 tree) | `…/source-snapshot-final-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 | (identical) | tracked | same |
| 3 (final-s24 → nested s24) | `…/source-snapshot-final-s24/tree/…/source-snapshot-s24/tree/…/c10-no-pymc-grep.txt` | 447 | (identical) | tracked | same |
| 4 (s24 tree) | `…/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 | (identical) | tracked | same |

All four match the manifest's 447 B / `311b2b00…` entry.

## 4. Why the file's content was unchanged between freezes

- The file's mtime is **2026-12-16 18:45:20Z** — the night of 12-16 — which is **before the 04:34Z
  s24 freeze** and **before the 07:51:12Z FINAL freeze**.
- So it legitimately appears in **both** snapshots at **identical** size and SHA-256 (no rewrite
  occurred, unlike the dual-version C12 pattern). No divergence is expected or present.

## 5. Conclusion

For `c10-no-pymc-grep.txt`, the two manifests differ in **exactly 1 entry**: the final-s24 manifest
adds the nested `source-snapshot-s24/tree/…` re-embedding (447 B, `311b2b00…`, origin `untracked`)
because the FINAL tree contains the whole s24 tree. The live entry is **identical in both** (447 B /
`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e07a4c`). All 4 on-disk copies are
byte-identical, git-tracked, clean, mtime 2026-12-16 18:45:20Z (pre-freeze → byte-stable across both
freezes). **0 content diffs; 1 structural (nested-tree) entry in final-s24 only.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*