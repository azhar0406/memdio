# P5-C2-MANIFEST-ENTRIES-U-S26 — all c2* evidence entries in the final-s24 manifest vs. live

**Task:** Verify that all `c2*` evidence entries in the `source-snapshot-final-s24` manifest match
the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The manifest was
parsed in-memory and each listed path re-hashed / re-sized live.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. All c2* manifest entries (final-s24) — live match

`source-snapshot-final-s24/manifest.json` lists **3** `c2*` evidence entries. **All 3 match** the
live file at the recorded path on both size and SHA-256:

| # | Manifest path | size (match) | SHA-256 (match) | origin | Live present |
|---:|---|---|---|---|---|
| 1 | `phase5-results/c2-byte-parity-s24.txt` | 4,249 ✅ | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` ✅ | `untracked` | yes |
| 2 | `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 ✅ | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` ✅ | `untracked` | yes |
| 3 | `phase5-results/source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 ✅ | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` ✅ | `untracked` | yes |

- **#1** `c2-byte-parity-s24.txt` (4,249 B) — the C2 byte-parity capture.
- **#2** `c2-byte_parity-ubuntu.txt` (4,538 B) — the C2 ubuntu byte-parity capture.
- **#3** is the **04:34Z s24 snapshot's** own copy of the ubuntu file, re-embedded inside the FINAL
  snapshot's tree (hence the `…/source-snapshot-s24/tree/…` path). It is byte-identical to #2
  (same size + SHA), which is expected — a snapshot of a file whose bytes did not change.

All three are marked `origin: untracked` at freeze time; live they are now git-tracked and clean
(the usual post-freeze provenance promotion, not a content change).

## 2. All on-disk c2* files (context)

A live `find` (excluding `.venv`) returns **7** `c2*` files. Three are *not* final-s24 manifest
entries because they are post-freeze or belong to a different snapshot tier:

| On-disk path | Size | SHA-256 | In final-s24 manifest? |
|---|---:|---|---|
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 | `4d16dd2f…` | **yes** (#1) |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | **yes** (#2) |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | **yes** (#3) |
| `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050…` | **no** (post-freeze) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c2-byte-parity-s24.txt` | 4,249 | `4d16dd2f…` | (the tree copy of #1) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | (the tree copy of #2) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 | `f9304987…` | (the nested s24 copy of #3) |

### Why `c2-byte-parity-final-s24.txt` is absent from the manifest

- The FINAL snapshot freeze anchor is `2026-12-17T07:51:12Z`.
- `c2-byte-parity-final-s24.txt` (the 7,551 B "final" byte-parity capture) has mtime
  **2026-12-17 07:52:13Z** — ≈61 s **after** the freeze — so it is a **post-final-freeze** artifact,
  never included in the FINAL manifest. It is a live, tracked (git) file, consistent with the earlier
  P5-C2 snapshot-copies task (0 manifest entries for it).

## 3. Conclusion

Every one of the **3** `c2*` evidence entries in the final-s24 manifest matches its live path on both
**size and SHA-256** (c2-byte-parity-s24.txt 4,249 B / `4d16dd2f…`; c2-byte_parity-ubuntu.txt 4,538 B
/ `f9304987…`; and the nested s24 ubuntu copy 4,538 B / `f9304987…`, byte-identical to the live
ubuntu file). The live-only `c2-byte-parity-final-s24.txt` (7,551 B / `b3edf050…`) is correctly
absent from the manifest because it was recorded **after** the 07:51:12Z freeze. **0 size/SHA
mismatches.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*