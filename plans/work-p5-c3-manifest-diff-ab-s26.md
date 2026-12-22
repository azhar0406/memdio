# WORK — C3 manifest entries: s24 vs final-s24 diff (s26-AB)

**Task:** compare s24 and final-s24 manifest entries for `c3-native-python-byte-parity*` and list
the differences.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `find`, `stat`,
`sha256sum`, Python `hashlib`, JSON manifest parsing, `git ls-files/status`, and in-memory Python. No
source, test, evidence, plan, decision or review file was edited; no Git-mutating command; no test or
benchmark run.

**Capture:** 2026-12-17T16:24:17Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Manifests compared

| Label | Manifest | SHA-256 | Total entries | c3-native-python-byte-parity* entries |
|---|---|---|---:|---:|
| s24 | `phase5-results/source-snapshot-s24/manifest.json` | `dbaf5a1d4f64…` (211,935 B) | 691 | **1** |
| final-s24 | `phase5-results/source-snapshot-final-s24/manifest.json` | `b3944c7e104e…` (523,936 B) | 1,542 | **3** |

## Entries in the s24 manifest (1)

| Path | Size | SHA-256 | origin | mode |
|---|---:|---|---|---|
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | untracked | `0o644` |

(`snapshot_path` = `tree/phase5-results/c3-native-python-byte-parity.txt`.)

## Entries in the final-s24 manifest (3)

| Path | Size | SHA-256 | origin | mode |
|---|---:|---|---|---|
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | untracked | `0o644` |
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | untracked | `0o644` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | untracked | `0o644` |

## Differences

1. **Entry count:** s24 has **1** entry; final-s24 has **3** (a net addition of 2).
2. **Common path — no divergence:** `phase5-results/c3-native-python-byte-parity.txt` is present in
   **both** manifests with **identical** size (4,562 B), SHA-256 (`e4b223e6…5711`), origin
   (`untracked`) and mode (`0o644`). There is **no size/hash divergence** for a shared path.
3. **final-s24-only entry (new filename):** `phase5-results/c3-native-python-byte-parity-s24.txt`
   (2,919 B / `30b24587…5da8`) appears **only** in final-s24. This is the distinct interim s24
   variant (30 lines), absent from the s24 manifest.
4. **final-s24-only entry (new path, same content):** the nested copy
   `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt`
   (4,562 B / `e4b223e6…5711`) appears only in final-s24 — the s24 snapshot tree stored inside the
   final-s24 tree. Its content is the same as the common 4,562 B file; only the path is new.
5. **Nested s24 manifest inside final-s24:** `source-snapshot-final-s24/tree/phase5-results/
   source-snapshot-s24/manifest.json` has 691 files and exactly **1** c3 hit — byte-identical to the
   s24 manifest entry (4,562 B / `e4b223e6…5711`). So final-s24 embeds an unchanged copy of the
   s24 manifest.
6. **Not in either manifest:** `phase5-results/c3-native-python-byte-parity-final-s24.txt`
   (5,516 B / `7dbc44e7…ce75`, 73 lines) exists in the worktree but is in **neither** manifest — it
   was written after the 07:51/07:52 snapshot freeze (post-snapshot evidence).

## Live verification

All six `c3-native-python-byte-parity*` paths measured live reproduce their recorded content: the
4,562 B files all hash to `e4b223e6…5711`, the 2,919 B `-s24.txt` files to `30b24587…5da8`, and all
are tracked-clean. (Manifest `origin: untracked` records snapshot-time state; the files were
committed later, so live `git ls-files` succeeds — the same nuance as the C6 manifest-diff analog.)
No manifest entry disagrees with the live file.

## Consistency with existing reports

- `work-p5-c3-distinct-variants-v-s26.md:31` states exactly this: stable-s24 manifest has only
  `c3-native-python-byte-parity.txt` (4,562 B / `e4b223e6…5711`); final-s24 has that same file plus
  `c3-native-python-byte-parity-s24.txt` (2,919 B / `30b24587…5da8`) and the snapshot-tree copy of
  the 4,562 B file; the `-final-s24` variant (5,516 B) was written after the snapshot and is not in
  any manifest. Exact match.
- Sizes/hashes corroborated by `work-p5-c3-approval-status-s26.md:64,65`,
  `work-p5-c3-distinct-variants-v-s26.md:14,15,22,23`, `work-p5-c3-evidence-copies-u-s26.md:18,19`,
  `review-work-p5-c3-hash-s26.md:7`, and `work-p5-c123-recheck-s26.md:36` (the 5,516 B file as
  "post-snapshot evidence, not a manifest entry").
- This is the same manifest-diff pattern as `work-p5-c6-manifest-diff-ab-s26.md` (which found the c6
  evidence entry present only in final-s24), but here the shared path is identical and two entries
  are final-s24-only.

No discrepancy found.

**Memory-tool note:** `memdio decode 0197d96d-…` (the C3 manifest-entries note) failed with a
`CRC mismatch` error this run; that note was not used as evidence. All facts above come from live
manifest parsing and on-disk measurement.

## Verdict

Comparing `c3-native-python-byte-parity*` entries: s24 has **1**, final-s24 has **3**. The shared
`phase5-results/c3-native-python-byte-parity.txt` (4,562 B / `e4b223e6…5711`) is **identical** in both
(no divergence). final-s24 **adds** the distinct `c3-native-python-byte-parity-s24.txt` (2,919 B /
`30b24587…5da8`) and a nested snapshot-tree copy of the 4,562 B file; the nested s24 manifest inside
final-s24 reproduces the s24 entry unchanged. The `-final-s24.txt` (5,516 B / `7dbc44e7…ce75`) is
in neither manifest. All entries match live files. This was a read-only comparison — no test, build,
benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-manifest-diff-ab-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
