# P5-C6-MANIFEST-ENTRIES-U-S26 — Verify the final-s24 manifest entry for `c6-loader-pipeline-parity-s24.txt` against live sha256 and size

**Task:** Verify the `c6-loader-pipeline-parity-s24.txt` entry in the final-s24 snapshot manifest
(`phase5-results/source-snapshot-final-s24/manifest.json`) matches the live file's SHA-256 and size.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation;
no benchmark. Reads used `find`, `wc`, `sha256sum`, `git ls-files/--error-unmatch/status/rev-parse`, and
a JSON parse of `manifest.json` via the repo venv Python (read-only).
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The manifest entry for `c6-loader-pipeline-parity-s24.txt` matches the live file **exactly**: recorded
size **1,895 bytes** and SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`
both reproduce on disk. The file is tracked and clean (HEAD blob `cbcc1814…`).

## Manifest entry (final-s24)

From `phase5-results/source-snapshot-final-s24/manifest.json` (parsed as JSON, `files` array):

```json
{
  "path": "phase5-results/c6-loader-pipeline-parity-s24.txt",
  "snapshot_path": "tree/phase5-results/c6-loader-pipeline-parity-s24.txt",
  "origin": "untracked",
  "size": 1895,
  "sha256": "f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0",
  "mode": "0o644"
}
```

## Live identity (re-measured)

| Property | Manifest | Live | Match |
|---|---|---|:---:|
| Size (bytes) | 1,895 | 1,895 | ✓ |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | ✓ |

Live file: `phase5-results/c6-loader-pipeline-parity-s24.txt` — 1,895 B / 24 lines, tracked, `git status
--porcelain` empty, HEAD blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`. The identical copy inside the
snapshot tree
(`phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt`)
reproduces the same size and SHA-256.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file was created, moved, deleted, or modified; no
Git-mutating command was run; no benchmark was executed. The only new artifact is this report.

## Conclusion

The `c6-loader-pipeline-parity-s24.txt` entry in the final-s24 manifest is accurate: its recorded size
(1,895 B) and SHA-256 (`f157e654…0c08c0`) match the live file exactly. The file is tracked and clean
(blob `cbcc1814…`), and its snapshot-tree copy is byte-identical.
