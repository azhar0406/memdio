# P5-C5-MANIFEST-DIFF-AD-S26 — Compare s24 vs final-s24 manifest entries for `c5-codec-determinism-s24.txt`

**Task:** Compare the `c5-codec-determinism-s24.txt` entry in the `source-snapshot-s24` manifest with the
same entry in the `source-snapshot-final-s24` manifest and list the differences.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `python3` (JSON parse of both `manifest.json` files), `grep`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

There is exactly **one** `c5-codec-determinism-s24.txt` entry across the two manifests, and it exists
**only in final-s24** — it is **absent from s24**. There are no entries common to both, so there is no
size/sha256 divergence to report for a shared file; the sole difference is presence/absence of the
entry.

## c5-codec-determinism-s24.txt entry per manifest

| Manifest | Entry present? | Size | SHA-256 | origin | mode |
|---|:---:|---:|---|---|---|
| `source-snapshot-s24/manifest.json` | **No** (0 matches for `c5-codec`) | — | — | — | — |
| `source-snapshot-final-s24/manifest.json` | **Yes** | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | untracked | `0o644` |

> The `source-snapshot-final-s24` manifest embeds its own copy of the `source-snapshot-s24` tree
> (`source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/`), whose `manifest.json` was also
> checked and confirms **0** `c5-codec` occurrences — consistent with the top-level s24 manifest.

## The final-s24 entry

```json
{"path": "phase5-results/c5-codec-determinism-s24.txt", "snapshot_path": "tree/phase5-results/c5-codec-determinism-s24.txt", "origin": "untracked", "size": 858, "sha256": "9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41", "mode": "0o644"}
```

## Live cross-check (final-s24 entry reproduced on disk)

| Property | final-s24 manifest | Live file | Match |
|---|---|---|:---:|
| Size (bytes) | 858 | 858 | ✓ |
| Lines | — | 19 | — |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | ✓ |
| Git blob | — | `45398588c2b640dcca17b6580545776a5cc0b0b8` (tracked, clean) | — |

The final-s24 recorded size and SHA-256 reproduce byte-for-byte on the live file
(`phase5-results/c5-codec-determinism-s24.txt`), confirming the entry is accurate.

## The difference (summary)

| Item | s24 | final-s24 |
|---|---|---|
| `c5-codec-determinism-s24.txt` entry present | **no** | **yes** |
| Recorded size (when present) | — | 858 B |
| Recorded sha256 (when present) | — | `9e2b1353…17a41` |
| origin / mode (when present) | — | `untracked` / `0o644` |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Comparing the two manifests for `c5-codec-determinism-s24.txt` yields **one** difference: the entry is
recorded **only in final-s24** (size 858 B, SHA-256 `9e2b1353…17a41`, `origin: untracked`, `mode: 0o644`)
and is **absent from s24** (0 `c5-codec` occurrences in the s24 manifest, and likewise 0 in the nested s24
manifest inside final-s24). The final-s24 entry reproduces exactly on the live file.
