# WORK — C4 manifest entries: s24 vs final-s24 diff (s26-AD)

**Task:** compare s24 and final-s24 manifest entries for `c4-codec-matrix*` files and list the
differences.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `find`, `stat`,
`sha256sum`, Python `hashlib`, JSON manifest parsing, `git ls-files/status`, and in-memory Python. No
source, test, evidence, plan, decision or review file was edited; no Git-mutating command; no test or
benchmark run.

**Capture:** 2026-12-17T16:29:24Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Manifests compared

| Label | Manifest | SHA-256 | Total entries | c4-codec-matrix* entries |
|---|---|---|---:|---:|
| s24 | `phase5-results/source-snapshot-s24/manifest.json` | `dbaf5a1d4f64…` (211,935 B) | 691 | **0** |
| final-s24 | `phase5-results/source-snapshot-final-s24/manifest.json` | `b3944c7e104e…` (523,936 B) | 1,542 | **2** |

## Entries in the s24 manifest (0)

The s24 manifest contains **no** `c4-codec-matrix*` entry (0 JSON hits). Its provenance amendment
`phase5-results/source-snapshot-s24-provenance-amendment-01.json` also has 0 such entries.

## Entries in the final-s24 manifest (2)

| Path | Size | SHA-256 | origin | mode |
|---|---:|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | untracked | `0o644` |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | untracked | `0o644` |

For each, `snapshot_path` = `tree/phase5-results/<same filename>`. (A `grep -c` of the manifest
reports **4 lines** for `c4-codec-matrix`, but that is 2 entries × 2 lines each — `path` and
`snapshot_path` — not 4 entries; JSON parsing gives the correct count of 2.)

## Differences

1. **Entry count:** s24 has **0** entries; final-s24 has **2**. This is a pure addition — unlike the
   C3 manifest-diff analog, there is **no shared path**, so there is no size/hash divergence to
   compare for a common file.
2. **final-s24-only #1:** `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`
   (2,818 B / `8787971e…48b`) — the local Python codec-matrix leg (`USE_RUST=0`), 34 lines.
3. **final-s24-only #2:** `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`
   (2,817 B / `8d94c63b…246`) — the local Rust codec-matrix leg (`USE_RUST=1`), 34 lines.
4. **Nested s24 manifest inside final-s24:** `source-snapshot-final-s24/tree/phase5-results/
   source-snapshot-s24/manifest.json` (691 files) has **0** c4-codec-matrix hits — final-s24 embeds
   an unchanged copy of the s24 manifest, which never held C4 evidence. So the 2 entries exist only
   in the top-level final-s24 manifest.
5. **No nested s24 tree copy:** unlike the C3 case, the worktree has no `c4-codec-matrix*` file under
   any `source-snapshot-s24/tree/` path — only the 2 top-level files and their 2 copies inside the
   final-s24 tree. The 2 manifest entries cover the top-level paths (with `snapshot_path` pointing
   into the final-s24 tree).

## Live verification

All 4 `c4-codec-matrix*` files in the worktree (2 top-level + 2 under
`source-snapshot-final-s24/tree/phase5-results/`) reproduce the recorded content exactly: the two
`USE_RUST0` files are 2,818 B / `8787971e…48b`, the two `USE_RUST1` files are 2,817 B /
`8d94c63b…246`, all 34 lines, all tracked and clean. There is **no divergence** between the top-level
files and their snapshot-tree copies. (Manifest `origin: untracked` records snapshot-time state; the
files were committed later, so live `git ls-files` succeeds — the same nuance as the C3/C6
manifest-diff analogs.)

## Consistency with existing reports

- `work-p5-c4-manifest-entries-v-s26.md` verifies exactly these 2 final-s24 manifest entries with
  identical sizes and SHA-256s, and confirms both match the live files. Exact match.
- `work-p5-c4-snapshot-copies-s-s26.md:33` records 0 `c4-codec-matrix` entries in the s24 manifest —
  matches the 0 found here.
- Sizes/hashes corroborated by `work-p5-c4-evidence-facts-s26.md:16,17`,
  `review-work-p5-c4-files-s26.md:9`, `review-work-p5-c4-header-missing-s26.md:7` (mtimes
  04:35:42Z / 04:35:51Z), `work-p5-c4-approval-status-check-s26.md:12,13` (2,818/2,817 B, 34 lines),
  and `work-p5-c4-evidence-header-b-s26.md:19,20`.
- This is the same manifest-diff method as `work-p5-c3-manifest-diff-ab-s26.md` and
  `work-p5-c6-manifest-diff-ab-s26.md`; here the diff is a pure 0→2 addition with no shared path.

No discrepancy found.

## Verdict

Comparing `c4-codec-matrix*` entries: s24 has **0**, final-s24 has **2** — a pure addition of
`c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (2,818 B / `8787971e…48b`) and
`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (2,817 B / `8d94c63b…246`). There is **no shared
path** and therefore no size/hash divergence; the nested s24 manifest inside final-s24 also has 0
hits. All manifest entries match the live files exactly. This was a read-only comparison — no test,
build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-manifest-diff-ad-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
