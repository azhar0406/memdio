# P6-ARCHIVE-PREP-CANDIDATES-AU-S26 — Live archive-prep related files under `plans/` with size, lines, SHA-256

**Task:** List all live "archive-prep related" files under `plans/` with their byte size, line count, and
SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `find`, `wc`, `sha256sum`, and `git ls-files/--error-unmatch/status`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Scope definition

"archive-prep related" is scoped to files under `plans/` whose names contain **both** `archive` and `prep`
(case-insensitive) — i.e. files about preparing the Phase 6 archive summary. This matches 4 files.

Files that are **excluded** by this scope (noted for transparency):

- The `c3-archive-pairing-*` family (`work-p6-c3-archive-pairing-*`, `review-work-p6-c3-archive-pairing-*`):
  these concern a distinct Phase 6 C3 *pairing* task and contain no `prep` token.
- `plans/archive/CONSOLIDATION-SUMMARY.md`: under the `archive/` subdirectory but contains no `prep` token.

## Archive-prep related files (matches)

| File | Bytes | Lines | SHA-256 | Tracked |
|---|---:|---:|---|:---:|
| `plans/phase6-archive-summary-prep-s23.md` | 2,285 | 40 | `152012a3…9ee` | yes |
| `plans/review-phase6-archive-summary-prep-s23.md` | 5,709 | 29 | `fffbd029…353` | yes |
| `plans/work-p6-archive-prep-check-f-s26.md` | 11,259 | 98 | `ed754b8d…046` | no (untracked) |
| `plans/work-p6-archive-prep-lines-ar-s26.md` | 1,252 | 27 | `eac9e527…c59` | no (untracked) |

Full SHA-256 values:

| File | SHA-256 |
|---|---|
| `phase6-archive-summary-prep-s23.md` | `152012a325f6510ba3f447933eca6dd9cb0807c1943ee593265742bfea2c99ee` |
| `review-phase6-archive-summary-prep-s23.md` | `fffbd0293dfdaf9ecd9bb113a942f125393d50330ffc2ca37a5b086a30839353` |
| `work-p6-archive-prep-check-f-s26.md` | `ed754b8d73fd5c7017276fde1349b1ee1d7af07fb4afe7f464e62eadb684f046` |
| `work-p6-archive-prep-lines-ar-s26.md` | `eac9e527a0d5c329bca195e5ba9ff9c48f3701cc82b4f339f242061909cacd59` |

## Notes on the results

- `phase6-archive-summary-prep-s23.md` is the Phase 6 archive-summary preparation document (the archive-prep
  source file), and `review-phase6-archive-summary-prep-s23.md` is its review — both tracked in Git and
  clean.
- The two `work-p6-archive-prep-*.md` files are agent task reports about the archive-prep work; they are
  untracked (Git `??`), so a per-file `git status --porcelain` count of `1` reflects that `?? <file>` line.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Four live files under `plans/` match the archive-prep scope (names containing both `archive` and `prep`),
listed above with byte size, line count, and SHA-256. Two are tracked and clean
(`phase6-archive-summary-prep-s23.md`, `review-phase6-archive-summary-prep-s23.md`); two are untracked agent
reports (`work-p6-archive-prep-check-f-s26.md`, `work-p6-archive-prep-lines-ar-s26.md`). The distinct
`c3-archive-pairing-*` family and `plans/archive/CONSOLIDATION-SUMMARY.md` fall outside this scope because
they contain no `prep` token.
