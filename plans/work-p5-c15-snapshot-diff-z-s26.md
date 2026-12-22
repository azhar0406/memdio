# P5-C15-SNAPSHOT-DIFF-Z-S26 — All `c15*` files repo-wide (sizes + sha256)

**Task:** list all `c15*` files repo-wide with their sizes and SHA-256.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `find`, `stat`,
`wc`, `sha256sum`, Python `hashlib`, `git ls-files/hash-object/status/rev-parse`, and JSON manifest
parsing. No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no test or benchmark run.

**Capture:** 2026-12-17T16:09:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Verdict

`find . -path ./.git -prune -o -name 'c15*' -print` returns exactly **4 files** repo-wide (excluding
`.git`). All four are the same filename, `c15-parity-doc-set-equality.txt`, appearing in the primary
`phase5-results/` location and the three snapshot locations. They reduce to **one distinct content**:
all four are **byte-identical** — 2,342 B, 41 lines, SHA-256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, one git blob
`2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078`, all tracked and clean with mode `0o644` and mtime
2026-12-16T18:45:20Z. Snapshots introduce **no divergence** for this artifact.

(A broader `find -iname '*c15*'` also matches `plans/*c15*.md` documents and unrelated Rust build
cache hashes under `memdio-rs/target/`; those are not `c15*` evidence files and are out of scope —
they do not start with `c15`.)

## All 4 `c15*` files — size and SHA-256

| # | Path | Lines | Size | SHA-256 | Git blob |
|---:|---|---:|---:|---|---|
| 1 | `phase5-results/c15-parity-doc-set-equality.txt` | 41 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | `2adfcc8e…fd2078` |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | 41 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | `2adfcc8e…fd2078` |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | 41 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | 41 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | `2adfcc8e…fd2078` |

Sizes by `stat` = `wc -c`; SHA-256 by Python `hashlib` = `sha256sum` (identical); line count by
`splitlines()` = `wc -l` = 41 (newline-terminated). `git ls-files --error-unmatch` succeeds for all
four and `git status --porcelain` is empty for each. Both snapshot manifests agree: the s24 manifest
has 1 entry and the final-s24 manifest 2 entries for this path, all size 2,342 / sha `5d62a968…`,
matching the live files.

## Sizes/SHAs match existing reports — with one discrepancy found

- The primary file's 2,342 B / SHA-256 `5d62a968…d0f3df` / 41 lines / tracked-clean matches
  `work-p5-ev-c15-identity-s26.md:32`, `work-p5-c15-set-facts-s26.md:43`,
  `work-p5-c15-header-lines-q-s26.md:70`, `review-work-p5-c15-lastline-s26.md:7`,
  `work-p5-c15-final-approval-s26.md:28`, and `review-work-p5-c10-c15-verify-s26.md:20`.
- The 4-copy set with identical size/hash matches `work-p5-c15-snapshot-copies-s-s26.md:68` and
  `work-p5-c15-snapshot-copies-t-s26.md:12,13,15`.
- **Discrepancy (read-only, not fixed):** `plans/work-p5-c15-snapshot-copies-t-s26.md:14` records a
  corrupted SHA-256 for copy #2 (`source-snapshot-s24/tree/…`) as
  `5d62a9689d4789f4419a10622edC6C6C6C6C6D` — a 39-char mixed-case string with a repeated `C6D`
  tail — alongside a duplicate of the same path at `:15` with the correct digest. The live digest
  for *all* copies is `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`; the `:14`
  value is wrong. This task does not edit that report (read-only); flagged here only. (The `:14`
  path also appears with the correct hash at `:15`, so that report is internally inconsistent.)
- Same pattern as the C8 analog (`work-p5-c8-snapshot-diff-z-s26.md`), which found 2 distinct
  contents across the same 4 snapshot locations; here there is only 1 distinct content.

## Verdict (summary)

**4** `c15*` files repo-wide, all byte-identical: **2,342 B / 41 lines / SHA-256
`5d62a968…d0f3df` / blob `2adfcc8e…2078`**, tracked-clean, present in the primary location and all
three snapshot locations — **no snapshot divergence**. Live values match all cited reports except one
corrupted SHA string in `work-p5-c15-snapshot-copies-t-s26.md:14` (flagged above). This was a
read-only listing and identity check — no test, build, benchmark, or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-snapshot-diff-z-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
