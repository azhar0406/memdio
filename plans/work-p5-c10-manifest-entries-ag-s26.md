# P5-C10-MANIFEST-ENTRIES-AG-S26 — c10-no-pymc-grep.txt entries in the final-s24 manifest match live

**Task:** Verify that the `c10-no-pymc-grep.txt` entries in the `source-snapshot-final-s24` manifest
match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark. The manifest was parsed in-memory;
each listed path re-hashed and re-sized live.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. The c10 entries in `source-snapshot-final-s24/manifest.json`

| # | Manifest path | manifest size | live size | size match | manifest SHA-256 | live SHA-256 | SHA match | origin |
|---:|---|---:|---:|:---:|---|---|:---:|---|
| 1 | `phase5-results/c10-no-pymc-grep.txt` | 447 | 447 | ✅ | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` | (identical) | ✅ | `untracked` |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 | 447 | ✅ | `311b2b00…7e07a4c` | (identical) | ✅ | `untracked` |

**Both entries match live on both size and SHA-256 (0 / 2 mismatches).**

## 2. Live on-disk copies (for context)

All 4 on-disk c10 copies — live, final-s24 tree, final-s24 → nested-s24 tree, s24 tree — are
byte-identical (447 B / `311b2b00…`), git-tracked and clean, recorded mtime 2026-12-16 18:45:20Z
(the night of 12-16), pre-dating **both** the 04:34Z raw-s24 freeze and the 07:51:12Z FINAL freeze.
Therefore both manifest entries reproduce the same live bytes. No divergence is expected or present
(matches the tasks `work-p5-c10-manifest-diff-ad-s26.md`, `work-p5-c10-manifest-diff-u-s26.md`,
`work-p5-c10-snapshot-copies-s26.md`-family records).

## 3. Conclusion

The `c10-no-pymc-grep.txt` entries in `source-snapshot-final-s24/manifest.json` — the live path and
the s24-tree re-embedded path — **both match** the live file on size (447 B) and SHA-256
(`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`). **0 mismatches.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*