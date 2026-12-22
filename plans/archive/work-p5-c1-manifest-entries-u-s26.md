# P5-C1-MANIFEST-ENTRIES-U-S26 — Verify c1-goldens-check*.txt entries (all variants) in final-s24 manifest against live sha256 and size

**Task:** Verify every `c1-goldens-check*.txt` entry in the final-s24 snapshot manifest
(`phase5-results/source-snapshot-final-s24/manifest.json`) matches the live file's SHA-256 and size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `find`, `glob`, `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`,
and a JSON parse of `manifest.json` via the repo venv Python (read-only).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

All **3** `c1-goldens-check*.txt` entries recorded in the final-s24 manifest reproduce on disk with the
exact recorded size and SHA-256. The manifest lists two distinct files — `c1-goldens-check-s24.txt`
(1,264 B) and `c1-goldens-check.txt` (3,003 B) — with the latter appearing twice (once at the top-level
path and once nested inside the embedded `source-snapshot-s24`); all three entries match their live
copies byte-for-byte.

**Related observation (not a manifest defect):** a fourth top-level variant,
`phase5-results/c1-goldens-check-final-s24.txt` (5,093 B, sha256 `0b8f76d4…7b5e`), exists and is
git-tracked but is **not** recorded in the final-s24 manifest. It is out of scope for the "entries in the
manifest" verification, but is noted here for completeness.

## Manifest entries vs live (all 3 match)

| # | Manifest path | Size | Live size | SHA-256 (manifest) | Live SHA-256 | Match |
|---|---|---:|---:|---|---|:---:|
| 1 | `phase5-results/c1-goldens-check-s24.txt` | 1,264 | 1,264 | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` | `17d6f824…4ecbe` | ✓ |
| 2 | `phase5-results/c1-goldens-check.txt` | 3,003 | 3,003 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | `68f5344e…b739` | ✓ |
| 3 | `phase5-results/source-snapshot-s24/tree/phase5-results/c1-goldens-check.txt` | 3,003 | 3,003 | `68f5344e…b739` | `68f5344e…b739` | ✓ |

All three entries are `origin: untracked`, `mode: 0o644`.

## Snapshot-tree copies (inside `source-snapshot-final-s24/…`)

The `final-s24` snapshot embeds the full `source-snapshot-s24` tree, so copies also exist at:

| On-disk copy | Size | SHA-256 (first 16) | Matches manifest |
|---|---:|---|:---:|
| `source-snapshot-final-s24/tree/phase5-results/c1-goldens-check.txt` | 3,003 | `68f5344e85b7760d` | ✓ |
| `source-snapshot-final-s24/tree/phase5-results/c1-goldens-check-s24.txt` | 1,264 | `17d6f8244275c4c8` | ✓ |
| `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c1-goldens-check.txt` | 3,003 | `68f5344e85b7760d` | ✓ |

All are byte-identical to their manifest entries.

## Git tracking (top-level variants)

| File | Tracked | HEAD blob |
|---|:---:|---|
| `phase5-results/c1-goldens-check.txt` | yes | `4dea9ae1ac7a` |
| `phase5-results/c1-goldens-check-s24.txt` | yes | `1d18d9dbe1f6` |
| `phase5-results/c1-goldens-check-final-s24.txt` | yes | `2232c07a9d5e` (not in manifest) |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file was created, moved, deleted, or modified; no
Git-mutating command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

Every `c1-goldens-check*.txt` entry in the final-s24 manifest matches its live file exactly on both size
and SHA-256: `c1-goldens-check-s24.txt` (1,264 B, `17d6f824…`) and `c1-goldens-check.txt` (3,003 B,
`68f5344e…`, recorded twice — top-level and nested in the embedded `source-snapshot-s24`). The
snapshot-tree copies are byte-identical. A tracked 4th variant, `c1-goldens-check-final-s24.txt` (5,093
B), is not part of the manifest and is noted separately.
