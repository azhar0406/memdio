# P5-C7-MANIFEST-ENTRIES-AG-S26 — Verify `c7-optout-leg-s24.txt` entries in final-s24 manifest against live sha256 and size

**Task:** Verify the `c7-optout-leg-s24.txt` entries in the final-s24 snapshot manifest
(`phase5-results/source-snapshot-final-s24/manifest.json`) match the live file's SHA-256 and size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `python3` (JSON parse of `manifest.json` + SHA-256 recompute), `wc`,
`sha256sum`, and `git ls-files/--error-unmatch/status`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The final-s24 manifest records **one** `c7-optout-leg-s24.txt` entry. It reproduces on disk **byte-for-byte**
in both the snapshot-tree copy (`source-snapshot-final-s24/tree/…`) and the top-level
`phase5-results/` copy: size **1,256 bytes**, SHA-256 `7cf06505…ca58`, 16 lines, tracked and clean. The
manifest entry is accurate.

## Manifest entry (final-s24)

Parsed from `phase5-results/source-snapshot-final-s24/manifest.json`:

```json
{"path": "phase5-results/c7-optout-leg-s24.txt", "snapshot_path": "tree/phase5-results/c7-optout-leg-s24.txt", "origin": "untracked", "size": 1256, "sha256": "7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58", "mode": "0o644"}
```

## Manifest vs live (all reproduce exactly)

| Copy | Size (bytes) | Lines | SHA-256 | vs manifest |
|---|---:|---:|---|:---:|
| `manifest.json` entry (recorded) | 1,256 | — | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | — |
| `source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` | 1,256 | 16 | `7cf06505…ca58` | ✓ match |
| `phase5-results/c7-optout-leg-s24.txt` (top level) | 1,256 | 16 | `7cf06505…ca58` | ✓ match |

SHA-256 was recomputed on disk and compared to the manifest's recorded value; both copies match.

## Git tracking

| Path | Tracked | Clean |
|---|:---:|:---:|
| `phase5-results/c7-optout-leg-s24.txt` | yes | 0 changes |
| `source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` | yes | 0 changes |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file under `phase5-results` was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only
new artifact is this report.

## Conclusion

The `c7-optout-leg-s24.txt` entry in the final-s24 manifest is accurate: its recorded size (1,256 B) and
SHA-256 (`7cf06505…ca58`) reproduce byte-for-byte on disk in both the snapshot-tree copy and the top-level
`phase5-results/` copy (16 lines, tracked and clean). The manifest entry is confirmed live.
