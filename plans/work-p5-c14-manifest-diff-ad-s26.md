# P5-C14-MANIFEST-DIFF-AD-S26 — Compare s24 vs final-s24 manifest entries for `c14-phase4-schema-fixture.json`

**Task:** Compare the `c14-phase4-schema-fixture.json` entry in the `source-snapshot-s24` manifest with the
same entry in the `source-snapshot-final-s24` manifest and list the differences.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `python3` (JSON parse of both `manifest.json` files), `wc`, `sha256sum`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The `c14-phase4-schema-fixture.json` entry is present in **both** manifests and is **identical** in every
recorded field — size (9,403 B), SHA-256 (`8828a0f0…defcb`), `origin` (`untracked`), and `mode` (`0o644`).
There is **no content difference** between the two manifest entries. The only structural note is that
final-s24 also records a second entry for the file's copy nested inside the embedded `source-snapshot-s24`
tree (path `tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json`);
that nested entry carries the same size and SHA-256 as the top-level entry.

## c14-phase4-schema-fixture.json entry per manifest

| Manifest | Entry present? | Size | SHA-256 | origin | mode |
|---|:---:|---:|---|---|---|
| `source-snapshot-s24/manifest.json` | Yes | 9,403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | untracked | `0o644` |
| `source-snapshot-final-s24/manifest.json` (top-level path) | Yes | 9,403 | `8828a0f0…defcb` | untracked | `0o644` |
| `source-snapshot-final-s24/manifest.json` (nested `source-snapshot-s24` path) | Yes | 9,403 | `8828a0f0…defcb` | untracked | `0o644` |

Both the s24 entry and the final-s24 top-level entry are **byte-identical**. The final-s24 manifest also
includes an additional entry under the embedded s24 path, reflecting the snapshot-of-a-snapshot structure.

## The s24 entry

```json
{"path": "phase5-results/c14-phase4-schema-fixture.json", "snapshot_path": "tree/phase5-results/c14-phase4-schema-fixture.json", "origin": "untracked", "size": 9403, "sha256": "8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb", "mode": "0o644"}
```

## The final-s24 entries (top-level + nested)

```json
{"path": "phase5-results/c14-phase4-schema-fixture.json", "snapshot_path": "tree/phase5-results/c14-phase4-schema-fixture.json", "origin": "untracked", "size": 9403, "sha256": "8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb", "mode": "0o644"}
{"path": "phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json", "snapshot_path": "tree/phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json", "origin": "untracked", "size": 9403, "sha256": "8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb", "mode": "0o644"}
```

## Live cross-check

| Property | Manifest | Live | Match |
|---|---|---|:---:|
| Size (bytes) | 9,403 | 9,403 | ✓ |
| Lines | — | 275 | — |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | ✓ |
| Git blob | — | `dd901da2e0b2493b88a89f1dae1aac176a555dd4` (tracked, clean) | — |

The live top-level file
(`phase5-results/c14-phase4-schema-fixture.json`, 9,403 B / 275 lines, sha256 `8828a0f0…defcb`, tracked and
clean, blob `dd901da2…`) reproduces both the s24 and final-s24 entries byte-for-byte. The nested copy inside
the embedded `source-snapshot-s24` tree
(`phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/
c14-phase4-schema-fixture.json`) is also 9,403 B with the identical SHA-256.

## The difference (summary)

| Item | s24 | final-s24 |
|---|---|---|
| `c14-phase4-schema-fixture.json` entry present | yes | yes |
| Size | 9,403 B | 9,403 B |
| SHA-256 | `8828a0f0…defcb` | `8828a0f0…defcb` |
| origin / mode | untracked / `0o644` | untracked / `0o644` |
| Number of entries (top-level + nested copies) | 1 | 2 (top-level + nested under embedded s24) |

**Conclusion:** no size/sha256/origin/mode difference between the two manifest entries — both record the
same 9,403 B file with SHA-256 `8828a0f0…defcb`. The only structural distinction is that final-s24 also
records the nested copy under the embedded `source-snapshot-s24` path (identical hash).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`s24` and `final-s24` both record `c14-phase4-schema-fixture.json` (9,403 B, SHA-256 `8828a0f0…defcb`,
`origin: untracked`, `mode: 0o644`) with **no content difference** between them. The live file reproduces
both entries exactly (tracked, clean, blob `dd901da2…`). The sole structural note is that final-s24 also
lists the nested copy under the embedded `source-snapshot-s24` path, with the same size and hash.
