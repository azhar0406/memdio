# WORK — Snapshot copies of c15-parity-doc-set-equality.txt, live (s26-S)

**Task:** locate all snapshot copies of `c15-parity-doc-set-equality.txt` and record their sizes and
SHA-256 values.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `find`, `stat`,
`wc`, `sha256sum`, Python `hashlib`, `git ls-files/status/cat-file/show`, and JSON manifest parsing. No
source, test, evidence, plan, decision or review file was edited; no Git-mutating command; no test or
benchmark run.

**Capture:** 2026-12-17T15:47:38Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Discovery — 4 copies (1 primary + 3 snapshot copies)

Two independent `find` searches (one excluding only `.git`, one including everything) return the same
four paths — there are no other copies anywhere in the worktree:

| # | Path | Role |
|---:|---|---|
| 1 | `phase5-results/c15-parity-doc-set-equality.txt` | primary evidence file |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | copy inside the **s24** snapshot tree |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | copy inside the **final-s24** snapshot tree |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | **nested** copy (the s24 snapshot tree stored inside the final-s24 snapshot tree) |

## Live measurements — all four byte-identical

| # | Size | SHA-256 | Lines |
|---:|---:|---|---:|
| 1 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | 41 |
| 2 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | 41 |
| 3 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | 41 |
| 4 | 2,342 B | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` | 41 |

All four: size by `stat`; SHA-256 by Python `hashlib` (and `sha256sum` on the primary, identical);
41 newline-terminated lines ending with `\n`; mode `0o644`; mtime 2026-12-16T18:45:20Z; all
git-tracked and clean (`git ls-files --error-unmatch` exit 0, `git status --porcelain` empty). The
immutable HEAD blob (`git cat-file -s HEAD:…`) is 2,342 B and `git show HEAD:… | sha256sum` gives the
same `5d62a968…d0f3df`, confirming the primary matches the committed version.

## Cross-checks

- **Identity claims** — 2,342 B / SHA-256 `5d62a968…d0f3df` for the primary file match
  `review-work-p5-c10-c15-verify-s26.md:20`, `review-work-p5-c15-doc-set-s26.md:10`,
  `review-work-p5-c15-lastline-s26.md:7` (also 41 newline-terminated lines),
  `work-p5-c15-final-approval-s26.md:28`, `work-p5-c15-set-facts-s26.md:43`,
  `work-p5-ev-c15-identity-s26.md:32`, `work-p5-c15-header-lines-q-s26.md:70`,
  `work-p5-commit-staging-plan-fix-s24.md:138,367`.
- **Manifest entries** — `phase5-results/source-snapshot-s24/manifest.json` has **1** entry for this
  path (size 2,342 / sha `5d62a968…`); `phase5-results/source-snapshot-final-s24/manifest.json` has
  **2** entries (the `phase5-results/…` path and the nested `source-snapshot-s24/tree/…` path), both
  size 2,342 / sha `5d62a968…`. All manifest values match the live measurements.
- **Snapshot-copy paths** — `work-p5-evidence-header-check-s25.md:644,1131,1663` lists the copy at
  `source-snapshot-final-s24/tree/…`, the nested copy at
  `source-snapshot-final-s24/tree/source-snapshot-s24/tree/…`, and the copy at
  `source-snapshot-s24/tree/…` — exactly the three snapshot copies found here (all flagged there as
  header-incomplete copies, consistent with being preserved content copies of the evidence file).
- The s24 manifest covers 691 files and the final-s24 manifest 1,542 files; this file appears in both
  with identical content — no drift between primary and any snapshot copy.

**Memory-tool note:** `memdio decode 0820d59f-…` (the s26 Q note touching C15's header) failed with a
`CRC mismatch` error this run; that note was not used as evidence. All facts above come from live
on-disk measurement and manifest parsing.

## Verdict

**4 copies** of `c15-parity-doc-set-equality.txt` exist in the worktree: the primary evidence file plus
**3 snapshot copies** (s24 tree, final-s24 tree, and the s24 tree nested inside final-s24). All four
are byte-identical: **2,342 bytes**, **41 lines**, SHA-256
**`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`**, tracked-clean, matching the
HEAD blob and both snapshot manifests. This was a read-only discovery and identity check — no test,
regeneration, acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-snapshot-copies-s-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
