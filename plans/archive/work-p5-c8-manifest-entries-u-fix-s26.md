# WORK — C8 evidence entries in final-s24 manifest vs live, verified (s26-U)

**Task:** verify both C8 evidence entries in the final-s24 manifest match the live SHA-256 and size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `sha256sum`,
`git status/ls-files/hash-object/log`, Python `hashlib` and JSON manifest parsing. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T15:53:07Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Manifest source

`phase5-results/source-snapshot-final-s24/manifest.json` — 1,542 file entries total. The two C8
**evidence** entries (the `phase5-results/c8-*` files; other `c8-*` matches in the manifest are plan
documents, not evidence) are checked below. Each is also present as a byte-identical copy inside the
snapshot trees.

## Verification — both entries MATCH live exactly

### 1. `phase5-results/c8-native-green-run.txt`

| Source | Size | SHA-256 |
|---|---:|---|
| Manifest entry | 1,212 B | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| Live file | 1,212 B (`stat` = `wc -c`) | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` (`hashlib` = `sha256sum`) |
| **Result** | **MATCH** | **MATCH** |

Live supporting facts: 11 lines, newline-terminated, tracked and clean (`git ls-files` exit 0,
porcelain empty), commit `dfdef82`, mtime 2026-12-17T03:35:21Z, blob `441bd6c8…`.

### 2. `phase5-results/c8-red-leg-scratch-venv.txt`

| Source | Size | SHA-256 |
|---|---:|---|
| Manifest entry | 35,134 B | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Live file | 35,134 B (`stat` = `wc -c`) | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` (`hashlib` = `sha256sum`) |
| **Result** | **MATCH** | **MATCH** |

Live supporting facts: 634 lines, newline-terminated, tracked and clean, commit `dfdef82`, mtime
2026-12-17T03:45:28Z, blob `5e45c44f…`.

## Snapshot copies — all byte-identical

Each evidence file exists at three additional snapshot paths, and all carry the same size and SHA-256
as the primary/manifest entry:

| Snapshot path (suffix `…/c8-<file>.txt`) | green-run | red-leg |
|---|---|---|
| `phase5-results/source-snapshot-s24/tree/phase5-results/` | 1,212 B / `49e12730…057f` | 35,134 B / `c2c29cfb…9a46` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/` | 1,212 B / `49e12730…057f` | 35,134 B / `c2c29cfb…9a46` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/` | 1,212 B / `49e12730…057f` | 35,134 B / `c2c29cfb…9a46` |

The final-s24 manifest records two paths per evidence file: the canonical `phase5-results/c8-<file>.txt`
and the `phase5-results/source-snapshot-s24/tree/phase5-results/c8-<file>.txt` copy (green-run and red-leg
both 1,212 / `49e12730…` and 35,134 / `c2c29cfb…`), all consistent with the live measurements. It does not
record the direct `source-snapshot-final-s24/tree` copy.

## Consistency with existing reports

- Size/SHA for both files match `review-work-p5-c8-files-s26.md:9,10`,
  `work-p5-c8-evidence-lines-f-s26.md:11,12`, `work-p5-c8-evidence-ls-fix-s26.md:30,31` (which also
  enumerates the snapshot copies at `:59–63`), and `work-p5-c8-approval-status-s26.md:29,30` /
  `work-p5-c8-approval-status-check-s26.md:31,32` (which also record 11 / 634 lines and the mtimes).
- Red-leg header order/size in `work-p5-c8-header-order-s26.md:9` (634 lines / 35,134 B /
  `c2c29cfb…`) matches.
- This is the same manifest-verification pattern as the C6 analog
  (`plans/work-p5-c6-manifest-entries-u-s26.md`), which found its single entry matched exactly.
- No discrepancy found.

## Verdict

Both C8 evidence entries in the final-s24 manifest match the live files exactly on both size and
SHA-256: `c8-native-green-run.txt` = **1,212 B / `49e12730…d057f`**, `c8-red-leg-scratch-venv.txt` =
**35,134 B / `c2c29cfb…69a46`**. All six snapshot-tree copies are byte-identical to their primaries.
This was a read-only verification — no test, regeneration, acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-manifest-entries-u-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
