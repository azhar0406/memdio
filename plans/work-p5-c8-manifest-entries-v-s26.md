# WORK — C8 entries in final-s24 manifest vs live, verified (s26-V)

**Task:** verify both C8 entries in the final-s24 manifest match the live SHA-256 and size.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, Python `hashlib`, `git status/ls-files/hash-object/log`, JSON manifest parsing, and
in-memory Python. No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T15:58:01Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Manifest source

`phase5-results/source-snapshot-final-s24/manifest.json` — 523,936 B, SHA-256
`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, 1,542 file entries. The two
C8 **evidence** entries (the `phase5-results/c8-*` files; other `c8-*` matches in the manifest are
plan documents, not evidence) are checked below. Each is also present as byte-identical copies
inside the snapshot trees.

## Verification — both entries MATCH live exactly

### 1. `phase5-results/c8-native-green-run.txt`

| Source | Size | SHA-256 |
|---|---:|---|
| Manifest entry | 1,212 B | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` |
| Live file | 1,212 B (`stat` = `wc -c`) | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` (`hashlib` = `sha256sum`) |
| **Result** | **MATCH** | **MATCH** |

Live supporting facts: 11 lines, newline-terminated, git-tracked and clean (`git ls-files` exit 0,
`git status --porcelain` empty), commit `dfdef82`, mtime 2026-12-17T03:35:21Z, blob `441bd6c8…`.

### 2. `phase5-results/c8-red-leg-scratch-venv.txt`

| Source | Size | SHA-256 |
|---|---:|---|
| Manifest entry | 35,134 B | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Live file | 35,134 B (`stat` = `wc -c`) | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` (`hashlib` = `sha256sum`) |
| **Result** | **MATCH** | **MATCH** |

Live supporting facts: 634 lines, newline-terminated, git-tracked and clean, commit `dfdef82`,
mtime 2026-12-17T03:45:28Z, blob `5e45c44f…`.

## Snapshot copies — all byte-identical

Each evidence file exists at three additional snapshot paths with the same size and SHA-256 as the
primary/manifest entry:

| Snapshot path (suffix `…/c8-<file>.txt`) | green-run | red-leg |
|---|---|---|
| `phase5-results/source-snapshot-s24/tree/phase5-results/` | 1,212 B / `49e12730…057f` | 35,134 B / `c2c29cfb…9a46` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/` | 1,212 B / `49e12730…057f` | 35,134 B / `c2c29cfb…9a46` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/` | 1,212 B / `49e12730…057f` | 35,134 B / `c2c29cfb…9a46` |

The final-s24 manifest records the first two of these copy paths too (green-run 1,212 /
`49e12730…`, red-leg 35,134 / `c2c29cfb…`), all consistent with the live measurements.

## Consistency with existing reports

- Size/SHA for both files match `review-work-p5-c8-files-s26.md:9,10` ("Match" verdicts),
  `work-p5-c8-evidence-lines-f-s26.md:11,12` (also 11 / 634 lines, mtimes),
  `work-p5-c8-evidence-ls-fix-s26.md:30,31,59–63` (which enumerates the snapshot copies),
  `work-p5-c8-approval-status-s26.md:29,30` and `work-p5-c8-approval-status-check-s26.md:31,32`,
  `work-p5-c8-approval-status-fix-s26.md:36,37`, and `review-work-p5-c8-header-order-s26.md:9`.
- This is a re-verification of the equivalent s26-U report
  (`plans/work-p5-c8-manifest-entries-u-s26.md`), which found the same exact matches; and the same
  manifest-verification pattern as the C6/C1/C3 analogs.
- No discrepancy found.

**Memory-tool note:** `memdio decode 04206ca0-…` (the s26-U note for this verification) failed with a
`CRC mismatch` error this run; that note was not used as evidence. All facts above come from live
on-disk measurement and manifest parsing.

## Verdict

Both C8 evidence entries in the final-s24 manifest match the live files exactly on both size and
SHA-256: `c8-native-green-run.txt` = **1,212 B / `49e12730…d057f`**, `c8-red-leg-scratch-venv.txt` =
**35,134 B / `c2c29cfb…69a46`**. All six snapshot-tree copies are byte-identical to their primaries.
This was a read-only verification — no test, regeneration, acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-manifest-entries-v-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
