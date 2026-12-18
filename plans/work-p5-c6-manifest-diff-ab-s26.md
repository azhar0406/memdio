# P5-C6-MANIFEST-DIFF-AB-S26 — Compare s24 vs final-s24 manifest entries for c6 evidence files

**Task:** Compare the `c6` evidence-file entries in the `source-snapshot-s24` manifest with those in the
`source-snapshot-final-s24` manifest and list the differences.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `python3` (JSON parse of both `manifest.json` files), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

There is exactly **one** `c6` evidence-file entry across the two manifests, and it exists **only in
final-s24** — it is **absent from s24**. There are no entries common to both, so there is no
size/sha256 divergence to report for a shared file; the sole difference is presence/absence of the
c6-loader-pipeline-parity-s24.txt entry.

## c6 evidence entries per manifest

Evidence entries are the `phase5-results/*.txt` files whose path contains `c6` (i.e. the criterion-6
evidence). Plan/analysis files containing `c6` in their name (e.g. `phase5-c6-slow-path.md`,
`phase6-c6-checker-fix-prep-s23.md`) are **not** evidence files and are excluded.

| Manifest | c6 evidence `.txt` entries | c6-loader evidence entry |
|---|---:|---|
| `source-snapshot-s24/manifest.json` | **0** | **ABSENT** |
| `source-snapshot-final-s24/manifest.json` | **1** | **PRESENT** |

> The `source-snapshot-final-s24` manifest embeds its own copy of the `source-snapshot-s24` tree
> (`source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/`), whose `manifest.json` was also
> checked and confirms **0** c6-loader entries — consistent with the top-level s24 manifest.

## The c6-loader-pipeline-parity-s24.txt entry (final-s24 only)

```json
{"path": "phase5-results/c6-loader-pipeline-parity-s24.txt", "snapshot_path": "tree/phase5-results/c6-loader-pipeline-parity-s24.txt", "origin": "untracked", "size": 1895, "sha256": "f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0", "mode": "0o644"}
```

## Live cross-check (final-s24 entry reproduced on disk)

| Property | final-s24 manifest | Live file | Match |
|---|---|---|:---:|
| Size (bytes) | 1,895 | 1,895 | ✓ |
| Lines | — | 24 | — |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | ✓ |
| Git blob | — | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` (tracked, clean) | — |

The final-s24 recorded size and SHA-256 reproduce byte-for-byte on the live file
(`phase5-results/c6-loader-pipeline-parity-s24.txt`), confirming the entry is accurate. (This matches the
finding in P5-C6-MANIFEST-ENTRIES-U-S26.)

## The difference (summary)

| Item | s24 | final-s24 |
|---|---|---|
| `c6-loader-pipeline-parity-s24.txt` entry present | **no** | **yes** |
| Recorded size (when present) | — | 1,895 B |
| Recorded sha256 (when present) | — | `f157e654…0c08c0` |
| origin / mode (when present) | — | `untracked` / `0o644` |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Comparing the two manifests for `c6` evidence files yields **one** difference: `c6-loader-pipeline-parity-s24.txt`
is recorded **only in final-s24** (size 1,895 B, SHA-256 `f157e654…0c08c0`, `origin: untracked`, `mode:
0o644`) and is **absent from s24** (0 c6 evidence entries). The embedded s24 manifest inside
final-s24 agrees (0 c6-loader entries). The final-s24 entry reproduces exactly on the live file.
