# WORK — C13 entries in both snapshot manifests, counted and listed live (s26-U)

**Task:** count and list any `c13*` entries in both snapshot manifests live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`,
Python `hashlib`, JSON manifest parsing, `find`, `git status`, and in-memory Python. No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T15:55:56Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## What "c13* entry" means here — important finding

No manifest entry has a path *component* literally beginning with `c13`, and there is **no
`phase5-results/c13*` evidence entry** in either manifest. The only entries containing the `c13`
token are **`plans/*.md` work/review documents** whose filenames embed `c13` with a `p5-` prefix
(`work-p5-c13-*.md`, `review-p5-c13-*.md`) — i.e. plan documents, **not C13 evidence records**. Two
independent matchers (substring `c13` anywhere in the lower-cased path, and a `c13`-with-separators
regex) return the same sets; a path-component-start matcher returns 0.

## Manifests

| Manifest | Size | SHA-256 | Total file entries | c13 entries |
|---|---:|---|---:|---:|
| `phase5-results/source-snapshot-s24/manifest.json` | 211,935 B | `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` | 691 | **7** |
| `phase5-results/source-snapshot-final-s24/manifest.json` | 523,936 B | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` | 1,542 | **17** |

## s24 manifest — 7 c13 entries (all `plans/`)

| # | Path | Size | SHA-256 |
|---:|---|---:|---|
| 1 | `plans/review-p5-c13-script-draft-fix-s23.md` | 2,486 | `693d6fa96774595a44f76949ba89701897b9bbeb5bd8e9c98e55165e9ec5b09f` |
| 2 | `plans/review-p5-c13-script-draft-s23.md` | 4,522 | `9c0d32a631e00916d06faf74a21af0d1fc8fb7af0ed0c42b9533fd816e208447` |
| 3 | `plans/work-p5-c13-access-s23.md` | 24,093 | `82f5ec37453e19751cc7a956e0dcba902cb4b5f8cb923e524a583a3b7f2f6062` |
| 4 | `plans/work-p5-c13-prep-s23.md` | 11,463 | `59b1be1d855e9c910ebe5e403708ad839461b8952de026bae7560829309ca7b2` |
| 5 | `plans/work-p5-c13-script-draft-fix-s23.md` | 3,884 | `df10cf341f7072dfda986f7948e2f0c248f0a3bc937d48581dd20e6760c700ea` |
| 6 | `plans/work-p5-c13-script-draft-s23.md` | 22,196 | `76d13c83349666a808554687bc1ace9e6910d19c8a7fc93dae922c86343ede1d` |
| 7 | `plans/work-p5-c13-script-ready-check-s23.md` | 2,196 | `e1a1c1053eab07cc14f8eb91402667dab9dbe6fca2a690f60712bcb89d518e02` |

## final-s24 manifest — 17 c13 entries

**Top-level `plans/` (10):** the same 7 s23 documents above plus 3 status documents added for s24:

| # | Path | Size | SHA-256 |
|---:|---|---:|---|
| 1 | `plans/review-p5-c13-script-draft-fix-s23.md` | 2,486 | `693d6fa96774595a44f76949ba89701897b9bbeb5bd8e9c98e55165e9ec5b09f` |
| 2 | `plans/review-p5-c13-script-draft-s23.md` | 4,522 | `9c0d32a631e00916d06faf74a21af0d1fc8fb7af0ed0c42b9533fd816e208447` |
| 3 | `plans/review-p5-c13-status-s24.md` *(new in final)* | 2,391 | `48586c2b0a20ca2ba080c9c4ad933751d69b95e9b4d1bf786b7661cbbc5533ef` |
| 4 | `plans/work-p5-c13-access-s23.md` | 24,093 | `82f5ec37453e19751cc7a956e0dcba902cb4b5f8cb923e524a583a3b7f2f6062` |
| 5 | `plans/work-p5-c13-prep-s23.md` | 11,463 | `59b1be1d855e9c910ebe5e403708ad839461b8952de026bae7560829309ca7b2` |
| 6 | `plans/work-p5-c13-script-draft-fix-s23.md` | 3,884 | `df10cf341f7072dfda986f7948e2f0c248f0a3bc937d48581dd20e6760c700ea` |
| 7 | `plans/work-p5-c13-script-draft-s23.md` | 22,196 | `76d13c83349666a808554687bc1ace9e6910d19c8a7fc93dae922c86343ede1d` |
| 8 | `plans/work-p5-c13-script-ready-check-s23.md` | 2,196 | `e1a1c1053eab07cc14f8eb91402667dab9dbe6fca2a690f60712bcb89d518e02` |
| 9 | `plans/work-p5-c13-status-fix-s24.md` *(new in final)* | 11,672 | `b0d9716e7deaae132e7b61d9e3543f38f60df8ecba7a9203f9b252bd4ea5110c` |
| 10 | `plans/work-p5-c13-status-s24.md` *(new in final)* | 8,289 | `81fc1d44b9ba4ad88b89ec2be65e0550a7212e253f09e0bed1f9e6a7624e3fba` |

**Nested snapshot copies (7):** the same 7 s23 documents again, under the stable-snapshot tree
stored inside the final snapshot, i.e. path prefix
`phase5-results/source-snapshot-s24/tree/` + each of the 7 paths in the s24 table above. Each has
the identical size and SHA-256 as its s24 counterpart (e.g.
`phase5-results/source-snapshot-s24/tree/plans/work-p5-c13-access-s23.md` = 24,093 B /
`82f5ec37…`).

Thus final-s24's 17 = 10 top-level + 7 nested copies.

## Live cross-check of manifest values

All 10 unique top-level `plans/*c13*.md` paths from the final manifest exist on disk and match their
manifest size and SHA-256 exactly (Python `hashlib` vs manifest) — every entry **MATCH** for both
size and sha. No manifest/drift discrepancy found. A whole-worktree `find` for a path component
beginning with `c13` returns **0**, and `find phase5-results -name 'c13*'` returns **0** — confirming
there are no C13 evidence files (e.g. `c13-parity-ci-run.*`) to be manifested in either snapshot.

## Consistency with existing reports

- `plans/work-p5-c13-ci-evidence-fix-s26.md:123` and `work-p5-c13-ci-evidence-s26.md:110`: the only
  `*c13*` paths under the snapshots are copies of plan documents (`plans/work-p5-c13-*.md`,
  `plans/review-p5-c13-*.md`), not evidence records — exactly the 7/17 entries listed here.
- `plans/work-p5-c13-evidence-absent-s26.md:107,108,111`: 0 hits for C13 evidence names; only
  snapshot copies of `plans/**/*c13*.md` under `source-snapshot-final-s24/tree/plans/` — matches the
  nested-copy set above.
- `plans/review-p5-c13-evidence-presence-audit-s24.md:16`, `work-p5-c13-final-presence-audit-s24.md:23,24`,
  `work-p5-c13-latest-state-s26.md:39`, `work-p5-c13-latest-facts-s26.md:49`: no `c13*` evidence and
  no `ci/` in either snapshot — consistent with the absence of any C13 evidence manifest entry.
- Criterion 13 remains unclosed (no green Parity run, no C13 evidence record at `e1b9066`) per
  `work-p5-c13-approval-status-s26.md:18` and the gate-list/late-state notes.

No discrepancy found.

## Verdict

The s24 manifest contains **7** `c13`-token entries and the final-s24 manifest contains **17**
(all `plans/*c13*.md` work/review documents — 10 top-level + 7 nested snapshot copies in final-s24);
every listed entry's live size and SHA-256 matches its manifest value. There are **no
`phase5-results/c13*` evidence entries** and **no C13 evidence files** in either snapshot, consistent
with Criterion 13's unclosed status. This was a read-only count/list/identity check — no test,
regeneration, acceptance or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-manifest-entries-u-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
